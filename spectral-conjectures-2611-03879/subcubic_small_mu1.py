"""Item 6(iii), mu_1^2 >= 4*lambda_2 + 8, for every connected graph of maximum degree at most 3 with at most NMAX vertices.

A connected graph has lambda_2 < 3 when its maximum degree is at most 3, so the item holds whenever
mu_1 >= sqrt(20).  Let C be the class of connected graphs with maximum degree <= 3 and mu_1 < sqrt(20).
mu_1 does not increase when a vertex is deleted, and every connected graph has a vertex whose deletion
leaves it connected, so every graph of C on n+1 vertices is a graph of C on n vertices plus one new
vertex.  The script builds C level by level (nauty-labelg removes isomorphic copies) and evaluates the
item on every member.  The threshold is sqrt(20) + 1e-9, so nothing is lost to rounding.
Usage: python3 subcubic_small_mu1.py NMAX        (needs nauty-labelg)
"""
import sys, itertools, subprocess, numpy as np
T = 20 ** 0.5 + 1e-9
def to_g6(A):
    n = len(A); bits = [int(A[i, j]) for j in range(1, n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    return chr(n + 63) + "".join(chr(63 + int("".join(map(str, bits[k:k + 6])), 2)) for k in range(0, len(bits), 6))
def from_g6(s):
    n = ord(s[0]) - 63; bits = []
    for ch in s[1:]: bits += [(ord(ch) - 63) >> k & 1 for k in range(5, -1, -1)]
    A = np.zeros((n, n), dtype=np.int8); k = 0
    for j in range(1, n):
        for i in range(j): A[i, j] = A[j, i] = bits[k]; k += 1
    return A
def canon(lst):
    if not lst: return []
    p = subprocess.run(["nauty-labelg", "-q"], input="\n".join(lst) + "\n", capture_output=True, text=True)
    return sorted(set(p.stdout.split()))
def mu1(A):
    A = A.astype(float); return np.linalg.eigvalsh(np.diag(A.sum(1)) - A)[-1]
if __name__ == "__main__":
    NMAX = int(sys.argv[1]); level = ["A_"]; worst = (9.0, None); total = 0   # start from K_2
    for n in range(2, NMAX + 1):
        mn = (9.0, None); hard = 0
        for s in level:
            A = from_g6(s).astype(float); d = A.sum(1)
            lam2 = np.linalg.eigvalsh(A)[-2]; m = mu1(A) ** 2 - 4 * lam2 - 8
            if d.max() == 3:
                if lam2 > 2: hard += 1
                if m < mn[0]: mn = (m, s)
            elif m < -1e-9: print("VIOLATION", s)
        total += len(level)
        print(f"n={n}: {len(level)} graphs with mu_1 < sqrt(20); with max degree 3 and lambda_2 > 2: {hard}; smallest margin with max degree 3: {mn[0]:+.5f} {mn[1]}", flush=True)
        if mn[0] < -1e-9: print("VIOLATION", mn)
        if n == NMAX: break
        out = []
        for s in level:
            A = from_g6(s); free = [i for i in range(n) if A[i].sum() < 3]
            for k in (1, 2, 3):
                for S in itertools.combinations(free, k):
                    Bm = np.zeros((n + 1, n + 1), dtype=np.int8); Bm[:n, :n] = A
                    for i in S: Bm[i, n] = Bm[n, i] = 1
                    if mu1(Bm) < T: out.append(to_g6(Bm))
        level = canon(out)
    print("total graphs examined:", total)
