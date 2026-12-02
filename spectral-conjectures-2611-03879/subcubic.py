"""Item 6(iii) (mu_1^2 >= 4*lambda_2 + 8) on connected graphs with maximum degree <= 3 (the only class where it can fail)."""
import subprocess, sys, numpy as np
from multiprocessing import Pool
from exhaustive_check import decode_batch
def work(args):
    n, res, mod = args
    p = subprocess.Popen(["nauty-geng", "-q", "-c", "-D3", str(n), f"{res}/{mod}"], stdout=subprocess.PIPE, text=True)
    best = (np.inf, None, 0, 0); best2 = (np.inf, None, 0, 0); cnt = 0; buf = []
    def flush():
        nonlocal buf, best, best2, cnt
        if not buf: return
        A = decode_batch(buf, n); d = A.sum(axis=2)
        l2 = np.linalg.eigvalsh(A)[:, -2]
        Lap = -A.copy(); Lap[:, np.arange(n), np.arange(n)] = d; mu1 = np.linalg.eigvalsh(Lap)[:, -1]
        marg = mu1 ** 2 - 4 * l2 - 8; cnt += len(buf)
        i = int(marg.argmin())
        if marg[i] < best[0]: best = (float(marg[i]), buf[i], float(l2[i]), float(mu1[i]))
        sel = np.nonzero(l2 > 2 + 1e-9)[0]
        if len(sel):
            j = sel[marg[sel].argmin()]
            if marg[j] < best2[0]: best2 = (float(marg[j]), buf[j], float(l2[j]), float(mu1[j]))
        buf = []
    for line in p.stdout:
        buf.append(line.strip())
        if len(buf) >= 20000: flush()
    flush(); p.wait(); return cnt, best, best2
if __name__ == "__main__":
    N = int(sys.argv[1]); procs = int(sys.argv[2])
    for n in range(4, N + 1):
        mod = 1 if n < 13 else 32
        with Pool(procs) as pool: out = pool.map(work, [(n, r, mod) for r in range(mod)], chunksize=1)
        cnt = sum(o[0] for o in out); b = min((o[1] for o in out), key=lambda x: x[0]); b2 = min((o[2] for o in out), key=lambda x: x[0])
        print(f"n={n:2d} graphs={cnt:9d}  min margin {b[0]:+.4f} at {b[1]} | among lambda_2 > 2: margin {b2[0]:+.4f} at {b2[1]} (lambda_2={b2[2]:.4f}, mu_1={b2[3]:.4f})", flush=True)
