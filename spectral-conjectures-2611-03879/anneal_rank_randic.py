"""Search for a violation of item 6(iv), second half:  R >= 1.5*sqrt(rk) + 1 - 1.5*sqrt(2).

Prints the smallest margin R - 1.5*sqrt(rk) - 1 + 1.5*sqrt(2) found
 (a) in the family K_s joined to a perfect matching on N vertices, and
 (b) by simulated annealing over connected graphs of the orders given on the command line.
A negative margin would be a counterexample.  This is a heuristic search, not a proof.
Usage: python3 anneal_rank_randic.py 11 12 14 16 20 26
"""
import sys, math, random, numpy as np
C0 = 1 - 1.5 * math.sqrt(2)
def margin(A):
    A = A.astype(float); d = A.sum(axis=1)
    if (d == 0).any(): return 1e9
    isd = 1 / np.sqrt(d); R = 0.5 * isd @ A @ isd
    rk = int((np.abs(np.linalg.eigvalsh(A)) > 1e-8).sum())
    return R - 1.5 * math.sqrt(rk) - C0
def is_connected(A):
    n = len(A); seen = {0}; stack = [0]
    while stack:
        u = stack.pop()
        for v in np.nonzero(A[u])[0]:
            if int(v) not in seen: seen.add(int(v)); stack.append(int(v))
    return len(seen) == n
def to_g6(A):
    n = len(A); bits = [int(A[i, j]) for j in range(1, n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    return chr(n + 63) + "".join(chr(63 + int("".join(map(str, bits[k:k + 6])), 2)) for k in range(0, len(bits), 6))
def random_connected(n, p, rng):
    A = np.zeros((n, n), dtype=np.int8); perm = list(range(n)); rng.shuffle(perm)
    for k in range(1, n):
        u = perm[k]; v = perm[rng.randrange(k)]; A[u, v] = A[v, u] = 1
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p: A[i, j] = A[j, i] = 1
    return A
def anneal(n, iters=12000, T0=0.3, T1=0.005, p=0.25, seed=0):
    rng = random.Random(seed); A = random_connected(n, p, rng)
    s = margin(A); best = s; bestA = A.copy()
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters); i, j = rng.sample(range(n), 2); B = A.copy()
        if rng.random() < 0.6:
            B[i, j] ^= 1; B[j, i] ^= 1
        else:
            nb = np.nonzero(B[i])[0]
            if len(nb) == 0: continue
            k = int(nb[rng.randrange(len(nb))])
            if k == j or B[i, j]: continue
            B[i, k] = B[k, i] = 0; B[i, j] = B[j, i] = 1
        if not is_connected(B): continue
        t = margin(B)
        if t <= s or rng.random() < math.exp((s - t) / T):
            A, s = B, t
            if s < best: best, bestA = s, A.copy()
    return best, bestA
if __name__ == "__main__":
    best = (9.0, None)
    for s in range(1, 9):
        for N in range(2, 81, 2):
            n = s + N; A = np.zeros((n, n)); A[:s, :] = 1; A[:, :s] = 1; np.fill_diagonal(A, 0)
            for i in range(0, N, 2): A[s + i, s + i + 1] = A[s + i + 1, s + i] = 1
            mg = margin(A)
            if mg < best[0]: best = (mg, (s, N))
    print(f"K_s joined to a perfect matching on N vertices, s=1..8, N=2..80: smallest margin {best[0]:+.4f} at (s,N)={best[1]}")
    for n in map(int, sys.argv[1:]):
        res = sorted((anneal(n, seed=seed) for seed in range(3)), key=lambda x: x[0])
        print(f"n={n}: smallest margin found by annealing {res[0][0]:+.4f} at {to_g6(res[0][1])}", flush=True)
