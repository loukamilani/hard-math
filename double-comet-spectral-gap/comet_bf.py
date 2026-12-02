"""Double-comet conjecture (Jovovic-Koledin-Stanic): min lambda1-lambda2 over trees of order n is attained
by a balanced double comet C(k,l) (k leaves at each end of a path P_l, n=2k+l).
Exhaustive over gentreeg output. Reports the smallest gaps found among non-double-comet trees."""
import sys, subprocess, numpy as np, time, networkx as nx
n = int(sys.argv[1]); mod = int(sys.argv[2]) if len(sys.argv) > 2 else 1; res = int(sys.argv[3]) if len(sys.argv) > 3 else 0
def dc(k, l):
    G = nx.path_graph(l); m = l
    for end in (0, l - 1):
        for _ in range(k): G.add_edge(end, m); m += 1
    return G
def gap_of(G):
    e = np.linalg.eigvalsh(nx.to_numpy_array(G)); return e[-1] - e[-2]
DCs = [(gap_of(dc(k, n - 2 * k)), k) for k in range(0, (n - 2) // 2 + 1)]
DCs.sort(); gbest = DCs[0][0]
dcg6 = set()
for _, k in DCs:
    dcg6.add(nx.to_graph6_bytes(dc(k, n - 2 * k), header=False).strip())
def decode_batch(lines):
    nb = n * (n - 1) // 2; L = len(lines)
    raw = np.frombuffer("".join(lines).encode(), dtype=np.uint8).reshape(L, -1)[:, 1:] - 63
    bits = ((raw[:, :, None] >> np.arange(5, -1, -1)) & 1).reshape(L, -1)[:, :nb]
    A = np.zeros((L, n, n)); ii, jj = [], []
    for j in range(1, n):
        for i in range(j): ii.append(i); jj.append(j)
    A[:, ii, jj] = bits; A[:, jj, ii] = bits
    return A
t = time.time()
cmd = f"nauty-gentreeg -q {n} " + (f"{res}/{mod}" if mod > 1 else "") + " | nauty-copyg -q -g"
p = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, text=True)
top = []  # (gap, g6) smallest 30
cnt = 0; buf = []
def flush():
    global buf, cnt, top
    if not buf: return
    A = decode_batch(buf); e = np.linalg.eigvalsh(A); g = e[:, -1] - e[:, -2]
    idx = np.argsort(g)[:30]
    top = sorted(top + [(float(g[i]), buf[i]) for i in idx])[:30]
    cnt += len(buf); buf = []
for line in p.stdout:
    buf.append(line.strip())
    if len(buf) >= 20000: flush()
flush(); p.wait()
print(f"n={n} part {res}/{mod} trees={cnt} time={time.time()-t:.0f}s best DC gap={gbest:.12e} (k={DCs[0][1]})")
# identify which of the top are double comets (canonical comparison via networkx isomorphism)
dcgraphs = [dc(k, n - 2 * k) for _, k in DCs]
firstnon = None
for g, s in top:
    G = nx.from_graph6_bytes(s.encode())
    isdc = any(nx.is_isomorphic(G, H) for H in dcgraphs)
    if not isdc and firstnon is None: firstnon = (g, s)
    print(f"  gap={g:.12e} ratio={g/gbest:.9f} {'DC' if isdc else 'non-DC'} {s}")
print("smallest non-DC gap ratio:", None if firstnon is None else (firstnon[0] / gbest, firstnon[1]))
