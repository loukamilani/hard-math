# Independent check of Conjecture 3.7 of arXiv:2612.00554 (Booth-Vraciu).
# A^(eps)(t) is the 2L x 2L matrix of eqs. (10)-(11); binomial(alpha, beta) is the
# polynomial alpha(alpha-1)...(alpha-beta+1)/beta! in alpha (0 if beta < 0).
# The degree of det A^(eps)(t) is found exactly: evaluate the determinant at
# t = 0..D (D an a-priori degree bound) with exact integer arithmetic, then
# take finite differences.  Conjecture 3.7: degree = L^2 - a3*delta + max(0, delta-K+2a3-3).
import sys
from flint import fmpz_mat, fmpz

def binom(alpha, beta):          # generalized binomial, alpha any integer
    if beta < 0: return 0
    num = 1
    for k in range(beta): num *= (alpha - k)
    den = 1
    for k in range(1, beta + 1): den *= k
    assert num % den == 0
    return num // den

def matrix(K, L, a3, eps, t):
    n = 2 * L
    M = [[0] * n for _ in range(n)]
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if j <= 2 * L - a3:
                M[i-1][j-1] = binom(t, i - j + K) if i <= L else binom(t, j - i + L - K)
            else:
                l = j - (2 * L - a3 + 1)
                if i <= L:
                    M[i-1][j-1] = (-1) ** ((L - K + i - l) % 2) * binom(t + L - i + l, a3 - 1)
                else:
                    M[i-1][j-1] = (-1) ** ((i - K - l + eps) % 2) * binom(2 * L - i + l, a3 - 1)
    return M

def det(M):
    return int(fmpz_mat(M).det())

def degree_bound(K, L, a3):
    D = 0
    for i in range(1, 2 * L + 1):
        if i <= L: D += max(i - 1 + K, a3 - 1)
        else: D += max(3 * L - a3 - i - K, 0)
    return D

def degree(K, L, a3, eps):
    D = degree_bound(K, L, a3)
    vals = [det(matrix(K, L, a3, eps, t)) for t in range(D + 2)]
    # finite differences: degree = largest k with Delta^k vals[0..] not all zero
    diffs = vals[:]
    last_nonzero = -1
    for k in range(D + 2):
        if any(diffs): last_nonzero = k
        diffs = [diffs[i + 1] - diffs[i] for i in range(len(diffs) - 1)]
        if not diffs: break
    # check Delta^(D+1) == 0 is implied by the bound; last_nonzero is the degree (-1 if det == 0)
    return last_nonzero, vals

def predicted(K, L, a3):
    d = L - K
    return L * L - a3 * d + max(0, d - K + 2 * a3 - 3)

if __name__ == '__main__':
    # sanity checks against the paper
    dg, _ = degree(4, 7, 2, 0); print('Example 2.5, (K,L,a3) = (4,7,2): degree', dg, '(paper: 43)')
    for (K, L, a3) in [(5, 10, 5), (8, 15, 6)]:
        for eps in (0, 1):
            dg, _ = degree(K, L, a3, eps)
            dmK = det(matrix(K, L, a3, eps, -K))
            d = L - K
            from math import factorial
            prod = 1
            from fractions import Fraction
            prod = Fraction(1)
            for q in range(d - a3):
                prod *= Fraction(factorial(q) * factorial(K + q), factorial(d + q) * factorial(K - d + q))
            sign = (-1) ** ((L*K + L*(a3 + 1) + K + a3*eps) % 2)
            print(f'(K,L,a3)=({K},{L},{a3}) eps={eps}: degree {dg}, conjectured {predicted(K, L, a3)};'
                  f' det at t=-K: {dmK}, Theorem 3.1 gives {sign * prod}')
    if len(sys.argv) > 1:
        Lmax = int(sys.argv[1])
        fails = 0; total = 0
        for L in range(2, Lmax + 1):
            for K in range(1, L + 1):
                for a3 in range(1, L + 1):
                    if not (K + a3 <= L <= 2 * K): continue
                    total += 1
                    dg, _ = degree(K, L, a3, 0)
                    if dg != predicted(K, L, a3):
                        fails += 1
                        print(f'  FAIL (K,L,a3)=({K},{L},{a3}): degree {dg}, conjectured {predicted(K, L, a3)}', flush=True)
        print(f'scan L <= {Lmax} (eps = 0): {total} triples, {fails} failures')

def corrected(K, L, a3):
    d = L - K; u = d - K + 2 * a3 - 3
    return L * L - a3 * d + sum(max(0, u - 6 * j) for j in range(0, max(1, u // 6 + 2)))
