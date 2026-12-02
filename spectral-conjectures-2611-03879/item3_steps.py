"""Check each step of the proof of item 3 on every connected graph with at most N vertices:
   rk(A) >= 2*sum_{uv in E} 1/(d_u d_v) >= 2 R^2/m >= 2 R/lambda_1.
Usage: python3 item3_steps.py N      (needs numpy and nauty-geng)"""
import subprocess, sys
import numpy as np
from exhaustive_check import decode_batch

def run(n):
    p = subprocess.Popen(["nauty-geng", "-q", "-c", str(n)], stdout=subprocess.PIPE, text=True)
    worst = np.full(3, np.inf); count = 0; buf = []
    def flush():
        nonlocal buf, worst, count
        if not buf: return
        A = decode_batch(buf, n); d = A.sum(axis=2); m = d.sum(axis=1) / 2
        inv = 1 / d; isd = np.sqrt(inv)
        R = 0.5 * np.einsum("bi,bij,bj->b", isd, A, isd)
        Rm1 = 0.5 * np.einsum("bi,bij,bj->b", inv, A, inv)
        lam = np.linalg.eigvalsh(A); rk = (np.abs(lam) > 1e-7).sum(axis=1)
        steps = np.stack([rk - 2 * Rm1, 2 * Rm1 - 2 * R * R / m, 2 * R * R / m - 2 * R / lam[:, -1]])
        worst = np.minimum(worst, steps.min(axis=1)); count += len(buf); buf = []
    for line in p.stdout:
        buf.append(line.strip())
        if len(buf) >= 20000: flush()
    flush(); p.wait()
    return count, worst

if __name__ == "__main__":
    N = int(sys.argv[1])
    for n in range(2, N + 1):
        count, worst = run(n)
        print(f"n={n:2d} graphs={count:9d}  smallest slack in each step: " + "  ".join(f"{w:+.2e}" for w in worst), flush=True)
