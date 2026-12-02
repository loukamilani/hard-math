"""For each rank r: minimum Randic index R over connected graphs with n <= N and rk(A) = r, versus the bound 1.5*sqrt(r) + 1 - 1.5*sqrt(2)."""
import sys, subprocess, math, numpy as np
from multiprocessing import Pool
from exhaustive_check import decode_batch
def work(args):
    n, res, mod = args
    p = subprocess.Popen(["nauty-geng", "-q", "-c", str(n), f"{res}/{mod}"], stdout=subprocess.PIPE, text=True)
    best = {}; buf = []
    def flush():
        nonlocal buf
        if not buf: return
        A = decode_batch(buf, n); d = A.sum(axis=2); isd = 1 / np.sqrt(d)
        R = 0.5 * np.einsum("bi,bij,bj->b", isd, A, isd)
        rk = (np.abs(np.linalg.eigvalsh(A)) > 1e-7).sum(axis=1)
        for r in np.unique(rk):
            idx = np.nonzero(rk == r)[0]; i = idx[R[idx].argmin()]
            if int(r) not in best or R[i] < best[int(r)][0]: best[int(r)] = (float(R[i]), buf[i])
        buf = []
    for line in p.stdout:
        buf.append(line.strip())
        if len(buf) >= 20000: flush()
    flush(); p.wait(); return best
if __name__ == "__main__":
    N = int(sys.argv[1]); procs = int(sys.argv[2]); best = {}
    for n in range(2, N + 1):
        mod = 1 if n < 9 else (8 if n == 9 else 64)
        with Pool(procs) as pool: out = pool.map(work, [(n, r, mod) for r in range(mod)], chunksize=1)
        for o in out:
            for r, v in o.items():
                if r not in best or v[0] < best[r][0] - 1e-12: best[r] = (v[0], v[1], n)
    for r in sorted(best):
        b = 1.5 * math.sqrt(r) + 1 - 1.5 * math.sqrt(2)
        print(f"rank {r:2d}: min R = {best[r][0]:.6f} at {best[r][1]} (n={best[r][2]})   bound = {b:.6f}   margin = {best[r][0]-b:+.6f}")
