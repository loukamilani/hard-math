"""Arithmetic behind the proof of item 6(iv), second half:  R >= b(r) := 1.5*sqrt(r) + 1 - 1.5*sqrt(2),  r = rank.

For a connected graph with n >= 3 vertices, rank r and N = n - 1, the proof in the README gives

    R >= a*phi(N) + (r - 2a)*c(N) + (n - r)/(2*sqrt(N)),

where a is the number of single edges in a spanning set of disjoint edges and cycles of a nonsingular
induced subgraph on r vertices (so r - 2a is 0 or at least 3), and

    phi(N) = min over integers 1 <= x <= y <= N, (x,y) != (1,1), of
             1/sqrt(xy) + (x-1)/(2 sqrt(xN)) + (y-1)/(2 sqrt(yN)),
    c(N)   = min over real 2 <= t <= N of 1/t + (t-2)/(2 sqrt(tN)).

This script checks, for every rank 9 <= r <= RMAX and every n >= max(r, 11) with sqrt(n-1) < b(r),
that the right-hand side is at least b(r) for every admissible a.  (Graphs with at most 10 vertices are
covered by the exhaustive run, graphs with sqrt(n-1) >= b(r) by the Bollobas-Erdos bound, and ranks
above RMAX = 295 by the closed-form estimate in the README.)
Usage: python3 rank_bound_scan.py [RMAX]
"""
import sys, math, numpy as np
C0 = 1.5 * math.sqrt(2) - 1
def b(r): return 1.5 * math.sqrt(r) - C0
def phi(N):
    x = np.arange(1, N + 1, dtype=float)
    X, Y = np.meshgrid(x, x, indexing="ij")
    F = 1 / np.sqrt(X * Y) + (X - 1) / (2 * np.sqrt(X * N)) + (Y - 1) / (2 * np.sqrt(Y * N))
    F[0, 0] = np.inf
    return float(F.min())
def c(N):
    g = lambda t: 1 / t + (t - 2) / (2 * math.sqrt(t * N))
    # g is decreasing then increasing on [2, N] (its derivative has the sign of t^2 + 2t - 4 sqrt(tN))
    lo, hi = 2.0, float(N)
    for _ in range(200):
        u = lo + (hi - lo) / 3; v = hi - (hi - lo) / 3
        if g(u) < g(v): hi = v
        else: lo = u
    return min(g(lo), g(2.0), g(float(N))) - 1e-12
if __name__ == "__main__":
    RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 295
    cache = {}
    worst = (9.0, None); pairs = 0; fails = []
    for r in range(9, RMAX + 1):
        n = max(r, 11)
        while math.sqrt(n - 1) < b(r):
            N = n - 1
            if N not in cache: cache[N] = (phi(N), c(N))
            ph, cy = cache[N]
            tail = (n - r) / (2 * math.sqrt(N))
            # admissible a: r - 2a = 0 (r even) or r - 2a >= 3; the bound is linear in a, so check the extreme values
            a_vals = [0, r // 2 if r % 2 == 0 else (r - 3) // 2]
            if r % 2 == 0 and r >= 4: a_vals.append((r - 4) // 2)
            lb = min(a * ph + (r - 2 * a) * cy + tail for a in a_vals)
            pairs += 1
            if lb < b(r): fails.append((r, n, lb, b(r)))
            if lb - b(r) < worst[0]: worst = (lb - b(r), (r, n))
            n += 1
    print(f"ranks 9..{RMAX}: {pairs} pairs (r, n) checked, {len(fails)} failures")
    for f in fails: print("   FAIL r=%d n=%d bound=%.4f needed=%.4f" % f)
    print(f"smallest slack {worst[0]:+.4f} at (r, n) = {worst[1]}")
    for N in (10, 11, 12): print(f"   phi({N}) = {phi(N):.4f}   c({N}) = {c(N):.4f}")
