"""Check the ingredients of the derivation of items 1, 1a, 1b on every connected graph with at most N vertices:
   s_minus >= n - 1                      (square-energy theorem, arXiv:2607.18031)
   lambda_2 <= n/2 - 1                   (classical)
   2m - lambda_1^2 - (lambda_2 + 1)^2 >= 0   (item 1a)
Usage: python3 item1_steps.py N      (needs numpy and nauty-geng)"""
import subprocess, sys
import numpy as np
from exhaustive_check import decode_batch

def run(n):
    p = subprocess.Popen(["nauty-geng", "-q", "-c", str(n)], stdout=subprocess.PIPE, text=True)
    worst = np.full(3, np.inf); count = 0; buf = []
    def flush():
        nonlocal buf, worst, count
        if not buf: return
        A = decode_batch(buf, n); m = A.sum(axis=(1, 2)) / 2
        lam = np.linalg.eigvalsh(A)
        sminus = (np.where(lam < 0, lam, 0) ** 2).sum(axis=1)
        l1, l2 = lam[:, -1], lam[:, -2]
        steps = np.stack([sminus - (n - 1), n / 2 - 1 - l2, 2 * m - l1 ** 2 - (l2 + 1) ** 2])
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
        print(f"n={n:2d} graphs={count:9d}  smallest slack: s_minus-(n-1) {worst[0]:+.2e}   n/2-1-lambda_2 {worst[1]:+.2e}   item 1a {worst[2]:+.2e}", flush=True)
