"""Exhaustive check of Cazenave Sec.7 conjectures on all connected graphs of order n (batched)."""
import sys, subprocess, numpy as np, time
from multiprocessing import Pool
NAMES = ["C1", "S1", "S2", "C2", "C3", "C4", "C5", "C6ii", "C6iii"]
def decode_batch(lines, n):
    nb = n * (n - 1) // 2
    L = len(lines)
    raw = np.frombuffer("".join(lines).encode(), dtype=np.uint8).reshape(L, -1)[:, 1:] - 63
    bits = ((raw[:, :, None] >> np.arange(5, -1, -1)) & 1).reshape(L, -1)[:, :nb]
    A = np.zeros((L, n, n), dtype=np.float64)
    jj, ii = [], []
    for j in range(1, n):
        for i in range(j):
            ii.append(i); jj.append(j)
    A[:, ii, jj] = bits; A[:, jj, ii] = bits
    return A
def margins_batch(A):
    L, n, _ = A.shape
    d = A.sum(axis=2); m = d.sum(axis=1) / 2
    lam = np.linalg.eigvalsh(A)[:, ::-1]
    Lap = -A.copy(); idx = np.arange(n); Lap[:, idx, idx] = d
    mu = np.linalg.eigvalsh(Lap)[:, ::-1]
    isd = 1 / np.sqrt(d)
    R = 0.5 * np.einsum("bi,bij,bj->b", isd, A, isd)
    rk = (np.abs(lam) > 1e-7).sum(axis=1)
    l1, l2, mu1, mu2 = lam[:, 0], lam[:, 1], mu[:, 0], mu[:, 1]
    return np.stack([R - l2 - 1, 2 * m - l1 ** 2 - (l2 + 1) ** 2, m - l1 * (l2 + 1), mu1 - 2 - l2,
                     rk * l1 - 2 * R, R + mu2 - l1, 2 * m - mu2 - rk, mu2 ** 2 - 4 * l2 - 1,
                     mu1 ** 2 - 4 * l2 - 8], axis=1)
def work(args):
    n, res, mod, flags = args
    cmd = ["nauty-geng", "-q"] + flags.split() + [str(n), f"{res}/{mod}"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True)
    best = [(np.inf, None)] * len(NAMES); viol = {k: [] for k in NAMES}; cnt = 0
    buf = []
    def flush():
        nonlocal buf, cnt, best
        if not buf: return
        A = decode_batch(buf, n); M = margins_batch(A); cnt += len(buf)
        for k, name in enumerate(NAMES):
            i = int(M[:, k].argmin())
            if M[i, k] < best[k][0]: best[k] = (float(M[i, k]), buf[i])
            bad = np.nonzero(M[:, k] < -1e-9)[0]
            for b in bad[:50]: viol[name].append((float(M[b, k]), buf[b]))
        buf = []
    for line in p.stdout:
        buf.append(line.strip())
        if len(buf) >= 20000: flush()
    flush(); p.wait()
    return cnt, best, viol
if __name__ == "__main__":
    n = int(sys.argv[1]); mod = int(sys.argv[2]); procs = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    flags = sys.argv[4] if len(sys.argv) > 4 else "-c"
    t = time.time()
    with Pool(procs) as pool:
        out = pool.map(work, [(n, r, mod, flags) for r in range(mod)], chunksize=1)
    tot = sum(o[0] for o in out)
    print(f"n={n} flags={flags} graphs={tot} time={time.time()-t:.0f}s")
    for k, name in enumerate(NAMES):
        b = min((o[1][k] for o in out), key=lambda x: x[0])
        v = sorted(sum((o[2][name] for o in out), []))
        print(f"  {name:6s} min margin {b[0]:+.6f} at {b[1]}   violations: {len(v)} {v[:4]}")
