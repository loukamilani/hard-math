"""Check each step of the proof of item 4 (lambda_1 <= R + mu_2) on every connected graph with 3..N vertices:
   lambda_1(G) <= sqrt(Delta) + lambda_1(G - u)   (u a vertex of maximum degree)
   lambda_1(G - u) <= d_2 <= mu_2(G)              (d_2 the second largest degree)
   sqrt(Delta) <= sqrt(n - 1) <= R.
Usage: python3 item4_steps.py N      (needs numpy and nauty-geng)"""
import subprocess, sys
import numpy as np
from exhaustive_check import decode_batch

def run(n):
    p = subprocess.Popen(["nauty-geng", "-q", "-c", str(n)], stdout=subprocess.PIPE, text=True)
    worst = np.full(5, np.inf); count = 0; buf = []
    def flush():
        nonlocal buf, worst, count
        if not buf: return
        A = decode_batch(buf, n); d = A.sum(axis=2); B = len(buf); idx = np.arange(B)
        u = d.argmax(axis=1); Delta = d.max(axis=1); d2 = np.sort(d, axis=1)[:, -2]
        isd = 1 / np.sqrt(d); R = 0.5 * np.einsum("bi,bij,bj->b", isd, A, isd)
        lam1 = np.linalg.eigvalsh(A)[:, -1]
        Lap = -A.copy(); Lap[:, np.arange(n), np.arange(n)] = d; mu2 = np.linalg.eigvalsh(Lap)[:, -2]
        Au = A.copy(); Au[idx, u, :] = 0; Au[idx, :, u] = 0; lam1u = np.linalg.eigvalsh(Au)[:, -1]
        steps = np.stack([np.sqrt(Delta) + lam1u - lam1, d2 - lam1u, mu2 - d2, np.sqrt(n - 1) - np.sqrt(Delta), R - np.sqrt(n - 1)])
        worst = np.minimum(worst, steps.min(axis=1)); count += B; buf = []
    for line in p.stdout:
        buf.append(line.strip())
        if len(buf) >= 20000: flush()
    flush(); p.wait()
    return count, worst

if __name__ == "__main__":
    N = int(sys.argv[1])
    for n in range(3, N + 1):
        count, worst = run(n)
        print(f"n={n:2d} graphs={count:9d}  smallest slack in each of the five inequalities: " + "  ".join(f"{w:+.2e}" for w in worst), flush=True)
