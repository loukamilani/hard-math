# Independent check for A232434 (Meeussen's conjecture, Apr 2014).
# Rows of A232433: c_n(q) = n! [x^n] G with G' = G^2 G(qx), G(0) = 1.  A232434 = limit of reversed rows.
# Conjecture (with the index shift): a(D+1) = sum_{lambda |- D} f(lambda), with f defined recursively
# through a box (i,j) maximising i+j; we also check that f does not depend on which maximising box is used.
import sys
from math import comb
from functools import lru_cache
import sympy as sp
q = sp.symbols('q')
N = int(sys.argv[1]) if len(sys.argv) > 1 else 22
# c_n(q) = n! g_n; from G' = G^2 G(qx): (n+1) g_{n+1} = sum_{i+j+k=n} g_i g_j g_k q^k
g = [sp.Integer(1)]
for n in range(N):
    s = 0
    for i in range(n + 1):
        for j in range(n + 1 - i):
            k = n - i - j
            s += g[i] * g[j] * g[k] * q**k
    g.append(sp.expand(s / (n + 1)))
rows = [sp.Poly(sp.expand(g[n] * sp.factorial(n)), q).all_coeffs() for n in range(N + 1)]   # highest degree first = reversed row
lim = [rows[N][D] for D in range(N)]          # reversed row of the largest n; stable for D <= N-1
assert all(rows[N - 1][D] == lim[D] for D in range(N - 1)), 'reversed rows not yet stable'
def partitions(n, maxpart=None):
    if maxpart is None: maxpart = n
    if n == 0: yield (); return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p): yield (p,) + rest
def boxes(lam):
    return [(i + 1, j + 1) for i, r in enumerate(lam) for j in range(r)]
def remove_rows(lam, i): return tuple(lam[i:])
def remove_cols(lam, j): return tuple(r - j for r in lam if r - j > 0)
@lru_cache(None)
def f_all(lam):
    # set of values obtained from all choices of maximising boxes (recursively)
    if not lam: return frozenset([1])
    bs = boxes(lam); s = max(i + j for i, j in bs)
    vals = set()
    for (i, j) in bs:
        if i + j != s: continue
        for a in f_all(remove_rows(lam, i)):
            for b in f_all(remove_cols(lam, j)):
                vals.add(comb(i + j, j) * a * b)
    return frozenset(vals)
ok_indep = True; sums = []
for D in range(N):
    tot = 0
    for lam in partitions(D):
        v = f_all(lam)
        if len(v) != 1: ok_indep = False
        tot += min(v)
    sums.append(tot)
data = [1, 2, 6, 14, 32, 68, 142, 276, 542, 1022, 1876, 3394, 6066, 10628, 18412, 31344]
print('limit of reversed rows of A232433 (first terms):', [int(x) for x in lim[:16]])
print('OEIS DATA prefix agrees with the limit row:', [int(x) for x in lim[:16]] == data)
print('f independent of the choice of maximising box for all partitions of D <', N, ':', ok_indep)
print('sum_{lambda |- D} f(lambda) for D = 0..', N - 1, ':', sums)
print('a(D+1) = sum_{lambda |- D} f(lambda) for D = 0..', N - 1, ':', sums == [int(x) for x in lim])
print('(the conjecture read literally, a(D) = sum over lambda |- D, with a(1) = 1 first term:', sums[1:] == [int(x) for x in lim[:N-1]], ')')
