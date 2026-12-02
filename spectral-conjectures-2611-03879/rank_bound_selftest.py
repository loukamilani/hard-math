"""Sanity checks for the proof of item 6(iv), second half, on every connected graph with 3 <= n <= NMAX vertices.

 (1) The structural bound used in the proof,
         R >= min over admissible a of  a*phi(N) + (r - 2a)*c(N) + (n - r)/(2 sqrt(N)),   N = n - 1, r = rank,
     holds (it must, if the proof is right).
 (2) The floating-point rank is unambiguous: reports the largest |eigenvalue| treated as zero and the
     smallest treated as nonzero.
Usage: python3 rank_bound_selftest.py NMAX      (run from this folder)
"""
import sys, subprocess, math, numpy as np
from exhaustive_check import decode_batch
from rank_bound_scan import phi, c
def run(n):
    N = n - 1; ph, cy = phi(N), c(N)
    p = subprocess.Popen(["nauty-geng", "-q", "-c", str(n)], stdout=subprocess.PIPE, text=True)
    worst = 9.0; big0 = 0.0; small1 = 9.0; cnt = 0; buf = []
    def flush():
        nonlocal buf, worst, big0, small1, cnt
        if not buf: return
        A = decode_batch(buf, n); d = A.sum(axis=2); isd = 1 / np.sqrt(d)
        R = 0.5 * np.einsum("bi,bij,bj->b", isd, A, isd)
        ev = np.abs(np.linalg.eigvalsh(A)); nz = ev > 1e-7
        r = nz.sum(axis=1)
        if (~nz).any(): big0 = max(big0, float(ev[~nz].max()))
        small1 = min(small1, float(ev[nz].min()))
        tail = (n - r) / (2 * math.sqrt(N))
        a_max = np.where(r % 2 == 0, r // 2, (r - 3) // 2)          # r >= 2 always; odd r >= 3
        a_alt = np.where((r % 2 == 0) & (r >= 4), (r - 4) // 2, a_max)
        lb = np.minimum.reduce([a * ph + (r - 2 * a) * cy + tail for a in (np.zeros_like(r), a_max, a_alt)])
        worst = min(worst, float((R - lb).min())); cnt += len(buf); buf = []
    for line in p.stdout:
        buf.append(line.strip())
        if len(buf) >= 20000: flush()
    flush(); p.wait()
    return cnt, worst, big0, small1
if __name__ == "__main__":
    for n in range(3, int(sys.argv[1]) + 1):
        cnt, worst, big0, small1 = run(n)
        print(f"n={n}: {cnt} graphs, smallest R - bound = {worst:+.4f}, largest |eig| counted as zero = {big0:.1e}, smallest counted as nonzero = {small1:.4f}", flush=True)
