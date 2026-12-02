"""Referee's independent brute force: minimum lambda1 - lambda2 over ALL trees of order n.

Trees come from `nauty-gentreeg -q -p n` (parent arrays), eigenvalues from LAPACK (numpy
eigvalsh, double precision).  Keeps the 60 smallest gaps; reports the minimiser(s), whether each
is a balanced double comet C(k, n-2k) (networkx isomorphism test), and the ratio of the smallest
non-double-comet gap to the minimum.  Floating point, not interval-certified.
Usage: python3 bf_indep.py n
"""
import sys, subprocess, time, heapq
import numpy as np
import networkx as nx

n = int(sys.argv[1])
BATCH = 50000

def comet(k, l):
    G = nx.path_graph(l); m = l
    for end in (0, l - 1):
        for _ in range(k):
            G.add_edge(end, m); m += 1
    return G

def from_parent(par):
    G = nx.Graph(); G.add_nodes_from(range(n))
    for i in range(1, n):
        G.add_edge(i, int(par[i]) - 1)
    return G

t0 = time.time()
proc = subprocess.Popen(['nauty-gentreeg', '-q', '-p', str(n)], stdout=subprocess.PIPE, text=True)
best = []   # max-heap via negative gap: (-gap, counter, parent tuple)
count = 0; cnt_id = 0
rows = np.arange(1, n)

def process(lines):
    global count, cnt_id, best
    P = np.array(' '.join(lines).split(), dtype=np.int64).reshape(len(lines), n)
    B = len(lines)
    A = np.zeros((B, n, n))
    b_idx = np.repeat(np.arange(B), n - 1)
    i_idx = np.tile(rows, B)
    j_idx = (P[:, 1:] - 1).reshape(-1)
    A[b_idx, i_idx, j_idx] = 1.0
    A[b_idx, j_idx, i_idx] = 1.0
    ev = np.linalg.eigvalsh(A)
    g = ev[:, -1] - ev[:, -2]
    # sanity: each matrix is a tree adjacency (n-1 edges)
    assert np.all(A.sum(axis=(1, 2)) == 2 * (n - 1))
    sel = np.argsort(g)[:60]
    for s in sel:
        item = (-float(g[s]), cnt_id, tuple(P[s])); cnt_id += 1
        if len(best) < 60:
            heapq.heappush(best, item)
        elif item[0] > best[0][0]:
            heapq.heapreplace(best, item)
    count += B

buf = []
for line in proc.stdout:
    buf.append(line)
    if len(buf) >= BATCH:
        process(buf); buf = []
if buf:
    process(buf)
proc.wait()

comets = [(k, comet(k, n - 2 * k)) for k in range(0, (n - 2) // 2 + 1)]
res = sorted([(-a, par) for a, _, par in best])
gmin = res[0][0]
print(f'n={n} trees={count} time={time.time() - t0:.0f}s min_gap={gmin:.15e}')
first_non = None
for gap, par in res[:60]:
    G = from_parent(par)
    ks = [k for k, H in comets if nx.is_isomorphic(G, H)]
    tag = f'C({ks[0]},{n - 2 * ks[0]})' if ks else 'non-comet'
    if not ks and first_non is None:
        first_non = gap
    if gap <= gmin * (1 + 1e-6) or res.index((gap, par)) < 5:
        print(f'  gap={gap:.15e} ratio={gap / gmin:.9f} {tag}')
print('minimisers within 1e-6 relative:', sum(1 for gp, _ in res if gp <= gmin * (1 + 1e-6)))
print('smallest non-comet gap / min gap =', None if first_non is None else f'{first_non / gmin:.6f}')
