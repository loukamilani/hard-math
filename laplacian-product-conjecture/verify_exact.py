#!/usr/bin/env python3
"""Exact / certified verification for the note on Conjecture 20 of Chen, Guo, Li and Wang
(Electron. J. Combin. 32(4) (2025) P4.37):  mu_k(G) mu_k(Gbar) <= n(n-k) for k <= 3n/4.

Requirements: python-flint (>= 0.6) and sympy (>= 1.12).  Run:  python3 verify_exact.py

Method.  Every Laplacian characteristic polynomial is computed exactly over the integers
(fmpz_mat.charpoly).  Its roots are enclosed in certified Arb balls
(fmpz_poly.complex_roots: squarefree factorisation, then rigorous root isolation), the
balls of distinct roots are checked to be disjoint, and every comparison is made on balls
(an undecided comparison raises).  Closed forms are checked exactly: the minimal polynomial
of the closed form divides the characteristic polynomial, and a rigorous enclosure of the
closed form meets only the isolating ball of the k-th largest root.  Threshold and complete
multipartite graphs have integer spectra; there the characteristic polynomial is compared
with the predicted product of linear factors and everything else is integer arithmetic.
No floating-point eigenvalue routine is used anywhere.
"""
import itertools
import random
import sys
import time

import sympy as sp
from flint import arb, ctx, fmpz_mat, fmpz_poly

ctx.prec = 256
X = fmpz_poly([0, 1])
T0 = time.time()


# ---------------------------------------------------------------- basic tools
def laplacian(adj):
    n = len(adj)
    L = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and adj[i][j]:
                L[i][j] = -1
                L[i][i] += 1
    return L


def complement(adj):
    n = len(adj)
    return [[0 if i == j else 1 - adj[i][j] for j in range(n)] for i in range(n)]


def charpoly(M):
    return fmpz_mat(M).charpoly()


def root_balls(p):
    """distinct roots of p (all real) as disjoint arb balls, decreasing, with multiplicities"""
    rts = []
    for c, m in p.complex_roots():
        assert c.imag.contains(0), "non-real root"
        rts.append((c.real, m))
    rts.sort(key=lambda t: -float(t[0].mid()))
    for (a, _), (b, _) in zip(rts, rts[1:]):
        assert a > b, "root balls not separated"
    return rts


def mu(p, k):
    """k-th largest root of p (1-based, with multiplicity), as a certified ball"""
    out = []
    for a, m in root_balls(p):
        out += [a] * m
    return out[k - 1]


def circulant(v, S):
    S = {a % v for a in S}
    return [[1 if (j - i) % v in S else 0 for j in range(v)] for i in range(v)]


def graph_GvBt(B, t):
    """G(v,B,t): C (v vertices) and T (t vertices) together form a clique, I (v vertices) is
    independent, c_i ~ i_j iff B[i][j] = 1, no edges between I and T.  Order: C, I, T."""
    v = len(B)
    n = 2 * v + t
    A = [[0] * n for _ in range(n)]
    CT = list(range(v)) + list(range(2 * v, n))
    for a in CT:
        for b in CT:
            if a != b:
                A[a][b] = 1
    for i in range(v):
        for j in range(v):
            if B[i][j]:
                A[i][v + j] = A[v + j][i] = 1
    return A


def certified_product(A, k):
    pG = charpoly(laplacian(A))
    pH = charpoly(laplacian(complement(A)))
    a, b = mu(pG, k), mu(pH, k)
    return a, b, a * b, pG, pH


def s2_of(B):
    """smallest squared singular value of a regular 0/1 matrix B on the complement of the
    all-ones vector: smallest root of charpoly(B^T B)/(x - r^2).  Returns (ball, quotient)."""
    v = len(B)
    r = sum(B[0])
    M = fmpz_mat(B)
    p = (M.transpose() * M).charpoly()
    q, rem = divmod(p, X - r * r)
    assert rem == 0
    if q(0) == 0:
        return arb(0), q
    return root_balls(q)[-1][0], q


def theorem1(v, r, s2, n):
    """Theorem 1: mu_{v-1}(G), mu_{v-1}(Gbar) and their product for G(v,B,n-2v)"""
    h = n - v
    D = (arb(h * h) + 4 * s2).sqrt()
    a_plus = (h + 2 * r + D) / 2
    a_minus = (h + 2 * r - D) / 2
    return a_plus, n - a_minus, a_plus * (n - a_minus)


def check_closed_form(p, k, expr, enclosure):
    """exact: the minimal polynomial of expr divides p, and the rigorous enclosure of expr
    meets only the isolating ball of the k-th largest root of p.  Hence expr = mu_k."""
    Y = sp.Symbol('Y')
    mp = sp.Poly(sp.minimal_polynomial(expr, Y), Y)
    f = fmpz_poly([int(c) for c in reversed(mp.all_coeffs())])
    assert divmod(p, f)[1] == 0, "minimal polynomial does not divide the charpoly"
    target = mu(p, k)
    others = [a for a, _ in root_balls(p) if not a.overlaps(target)]
    assert enclosure.overlaps(target)
    assert all(enclosure < a or enclosure > a for a in others)
    return f


def section(title):
    print("=" * 78)
    print(title)
    sys.stdout.flush()


# ---------------------------------------------------------------- A. Fano graph
section("A. The 14-vertex Fano graph of the anonymous preprint (n = 14, k = 6), as a tool check")
A = graph_GvBt(circulant(7, [0, 1, 3]), 0)
a, b, P, pG, pH = certified_product(A, 6)
print("   charpoly L(G)    =", pG.factor())
print("   charpoly L(Gbar) =", pH.factor())
print("   mu_6(G) =", a.str(15), " mu_6(Gbar) =", b.str(15), " product =", P.str(15))
assert P > 112
print("   product > 112 = n(n-k): certified")

# ---------------------------------------------------------------- B. table
section("B. The family G(v,B,t) with circulant B, k = v-1: every n from 2v until the first n\n"
        "   where the inequality holds (certified products; agreement with Theorem 1 checked)")
TABLE = [(7, [0, 1, 3]), (8, [0, 1, 2, 4]), (9, [0, 1, 2, 3, 6]),
         (11, [0, 1, 2, 3, 5, 9]), (12, [0, 1, 2, 3, 6, 10]), (13, [0, 1, 2, 3, 5, 9])]
FAILING = {}
for k, S in TABLE:
    v = k + 1
    r = len(S)
    B = circulant(v, S)
    s2, q = s2_of(B)
    print("-- k=%d, v=%d, S=%s mod %d, r=%d, s^2=%s" % (k, v, S, v, r, s2.str(12)))
    print("   charpoly of B^T B restricted to the complement of 1:", q.factor())
    n = 2 * v
    fails = []
    while True:
        A = graph_GvBt(B, n - 2 * v)
        a, b, P, pG, pH = certified_product(A, k)
        fa, fb, fP = theorem1(v, r, s2, n)
        assert a.overlaps(fa) and b.overlaps(fb) and P.overlaps(fP), "Theorem 1 mismatch"
        bound = n * (n - k)
        if P > bound:
            fails.append(n)
            verdict = "FAILS"
        else:
            assert P < bound
            verdict = "holds"
        print("   n=%2d  mu_k(G)=%s  mu_k(Gbar)=%s  product-n(n-k)=%s  %s"
              % (n, a.str(10), b.str(10), (P - bound).str(8), verdict))
        if k == 7 and n in (16, 17):
            print("          charpoly L(G) =", pG.factor())
            print("          charpoly L(Gbar) =", pH.factor())
        if verdict == "holds":
            break
        n += 1
    assert fails == list(range(2 * v, fails[-1] + 1))
    FAILING[k] = (fails[0], fails[-1])
    print("   failing n: %d..%d" % FAILING[k])

# ---------------------------------------------------------------- B2. closed forms
section("B2. Closed forms at the pairs not covered by the anonymous preprint (exact checks)")
NEW = {7: [16, 17], 8: [20, 21, 22], 9: [25, 26, 27], 11: [36, 37, 38],
       12: [44, 45, 46], 13: [49, 50, 51, 52]}
S2_EXACT = {7: sp.Integer(1), 8: sp.Integer(1), 9: sp.Integer(1), 11: sp.Integer(1),
            12: (7 - sp.sqrt(13)) / 2, 13: 3 - 2 * sp.cos(2 * sp.pi / 7)}


def s2_enclosure(k):
    if k == 12:
        return (7 - arb(13).sqrt()) / 2
    if k == 13:
        return 3 - 2 * arb.cos_pi(arb(2) / 7)
    return arb(1)


Y = sp.Symbol('Y')
for k, S in TABLE:
    v = k + 1
    r = len(S)
    B = circulant(v, S)
    s2b, q = s2_of(B)
    mp = sp.Poly(sp.minimal_polynomial(S2_EXACT[k], Y), Y)
    assert divmod(q, fmpz_poly([int(c) for c in reversed(mp.all_coeffs())]))[1] == 0
    assert s2_enclosure(k).overlaps(s2b)
    for n in NEW[k]:
        h = n - v
        s2 = S2_EXACT[k]
        D = sp.sqrt(h * h + 4 * s2)
        mu_G = (h + 2 * r + D) / 2
        mu_H = n - (h + 2 * r - D) / 2
        prod = sp.simplify(sp.expand(n * (n - v) + r * (v - r) + s2 + n * (D - h) / 2))
        A = graph_GvBt(B, n - 2 * v)
        pG = charpoly(laplacian(A))
        pH = charpoly(laplacian(complement(A)))
        Da = (arb(h * h) + 4 * s2_enclosure(k)).sqrt()
        check_closed_form(pG, k, mu_G, (h + 2 * r + Da) / 2)
        check_closed_form(pH, k, mu_H, n - (h + 2 * r - Da) / 2)
        Pa = ((h + 2 * r + Da) / 2) * (n - (h + 2 * r - Da) / 2)
        assert Pa > n * (n - k)
        print("   k=%2d n=%2d  mu_k(G) = %s,  mu_k(Gbar) = %s" % (k, n, sp.simplify(mu_G), sp.simplify(mu_H)))
        print("              product = %s = %s > %d" % (prod, Pa.str(12), n * (n - k)))

# ---------------------------------------------------------------- C. boundary
section("C. Corollary 2: n = floor((k+1)^2/4), k = v-1, v = 8..30, r = floor(v/2), B = circulant\n"
        "   with S = {0..r-1} (v odd) or S = {0..r-4} u {r-1, r, r+2} (v even)")


def boundary_S(v):
    r = v // 2
    if v % 2:
        return list(range(r))
    return list(range(r - 3)) + [r - 1, r, r + 2]


for v in range(8, 31):
    k, r, n = v - 1, v // 2, v * v // 4
    S = boundary_S(v)
    assert len({a % v for a in S}) == r
    B = circulant(v, S)
    s2, q = s2_of(B)
    A = graph_GvBt(B, n - 2 * v)
    a, b, P, pG, pH = certified_product(A, k)
    assert P.overlaps(theorem1(v, r, s2, n)[2])
    assert P > n * (n - k)
    print("   v=%2d k=%2d n=%3d  s^2=%s  product-n(n-k)=%s  FAILS" % (v, k, n, s2.str(8), (P - n * (n - k)).str(8)))

print("   Unit-circle certificate for the even pattern:")
q4 = X**4 + X**3 + 2 * X**2 + 2 * X + 1
p6 = X**6 - X**5 + X**4 + X**3 - X**2 + 1
Splus = 1 - X**3 + (X - 1) * (X**2 + X**3 + X**5)            # zeta^r = +1
Sminus = -1 - X**3 - (X - 1) * (X**2 + X**3 + X**5)          # zeta^r = -1
assert Splus == (X - 1)**2 * q4 and Sminus == -p6
rev = lambda f: fmpz_poly(list(reversed(f.coeffs())))
assert q4 - rev(q4) == -X**3 + X and p6 - rev(p6) == -X * (X - 1)**3 * (X + 1)
assert q4(1) != 0 and q4(-1) != 0 and p6(1) != 0 and p6(-1) != 0
print("     zeta^3 (zeta-1) f(zeta) = (zeta-1)^2 q(zeta) or -p(zeta);  q - q* = -x^3 + x,")
print("     p - p* = -x(x-1)^3(x+1), q(+-1), p(+-1) != 0: q and p have no root of modulus 1.")
bad = [v for v in range(8, 401, 2) if fmpz_mat(circulant(v, boundary_S(v))).det() == 0]
bad += [v for v in range(9, 401, 2) if fmpz_mat(circulant(v, boundary_S(v))).det() == 0]
assert not bad
print("   exact determinants: B nonsingular for every v in [8, 400]")

# ---------------------------------------------------------------- D. threshold graphs
section("D. Theorem 3: all threshold graphs on n <= 14 vertices, every 1 <= k <= 3n/4")


def threshold_graph(bits):
    n = len(bits) + 1
    A = [[0] * n for _ in range(n)]
    for i in range(1, n):
        if bits[i - 1]:                      # vertex i added as a dominating vertex
            for j in range(i):
                A[i][j] = A[j][i] = 1
    return A


def conjugate_degrees(A):
    n = len(A)
    deg = [sum(row) for row in A]
    return [sum(1 for d in deg if d >= i) for i in range(1, n + 1)]


count = 0
for n in range(1, 15):
    for bits in itertools.product([0, 1], repeat=n - 1):
        A = threshold_graph(bits)
        Ac = complement(A)
        sG, sH = conjugate_degrees(A), conjugate_degrees(Ac)
        for M, spec in ((A, sG), (Ac, sH)):
            pred = fmpz_poly([1])
            for c in spec:
                pred *= X - c
            assert charpoly(laplacian(M)) == pred        # Merris's theorem, exactly
        for k in range(1, n):
            if 4 * k > 3 * n:
                break
            assert sG[k - 1] * sH[k - 1] <= n * (n - k)
        count += 1
print("   %d threshold graphs: spectrum = conjugate degree sequence (exact), no violation" % count)

# ---------------------------------------------------------------- E. complete multipartite
section("E. Proposition 4: all complete multipartite graphs on n <= 12 vertices, 1 <= k <= 3n/4")


def partitions(n, maxp=None):
    maxp = n if maxp is None else maxp
    if n == 0:
        yield []
        return
    for p in range(min(n, maxp), 0, -1):
        for rest in partitions(n - p, p):
            yield [p] + rest


count = 0
for n in range(1, 13):
    for parts in partitions(n):
        lab = sum(([i] * p for i, p in enumerate(parts)), [])
        A = [[1 if lab[i] != lab[j] else 0 for j in range(n)] for i in range(n)]
        sG = sorted([0] + [n] * (len(parts) - 1) + sum(([n - p] * (p - 1) for p in parts), []), reverse=True)
        sH = sorted([0] * len(parts) + sum(([p] * (p - 1) for p in parts), []), reverse=True)
        for M, spec in ((A, sG), (complement(A), sH)):
            pred = fmpz_poly([1])
            for c in spec:
                pred *= X - c
            assert charpoly(laplacian(M)) == pred
        for k in range(1, n):
            if 4 * k > 3 * n:
                break
            assert sG[k - 1] * sH[k - 1] <= n * (n - k)
        count += 1
print("   %d complete multipartite graphs (exact integer spectra), no violation" % count)

# ---------------------------------------------------------------- F. Theorem 1, random
section("F. Theorem 1 on random instances: random regular 0/1 matrices B (switch chain),\n"
        "   random v in [2,10], r in [0,v], t in [0,8]")
rng = random.Random(20261202)


def random_regular(v, r):
    B = circulant(v, range(r))
    for _ in range(20 * v * v):
        i, j, a, b = (rng.randrange(v) for _ in range(4))
        if B[i][a] and B[j][b] and not B[i][b] and not B[j][a]:
            B[i][a] = B[j][b] = 0
            B[i][b] = B[j][a] = 1
    return B


count = nonsing = 0
for _ in range(400):
    v, t = rng.randrange(2, 11), rng.randrange(0, 9)
    r = rng.randrange(0, v + 1)
    B = random_regular(v, r)
    assert all(sum(row) == r for row in B) and all(sum(B[i][j] for i in range(v)) == r for j in range(v))
    s2, q = s2_of(B)
    nonsing += q(0) != 0
    n = 2 * v + t
    a, b, P, pG, pH = certified_product(graph_GvBt(B, t), v - 1)
    fa, fb, fP = theorem1(v, r, s2, n)
    assert a.overlaps(fa) and b.overlaps(fb) and P.overlaps(fP)
    tiny = arb(10) ** -60
    assert all(z.rad() < tiny for z in (a, b, P, fa, fb, fP))
    count += 1
print("   %d instances (%d with s > 0): mu_{v-1}(G), mu_{v-1}(Gbar) and the product agree with" % (count, nonsing))
print("   Theorem 1 (certified balls of radius < 1e-60 overlap)")

# ---------------------------------------------------------------- G. cographs
section("G. All Laplacian spectra of cographs on n <= 13 vertices (exact integers)")
conn = {1: {(0,)}}
memo = {}


def comp_spec(s):
    n = len(s)
    return tuple(sorted([n - y for y in s[:-1]] + [0], reverse=True))


def unions(n, maxp):
    key = (n, maxp)
    if key not in memo:
        res = {()} if n == 0 else set()
        for p in range(min(n, maxp), 0, -1):
            for s in conn.get(p, ()):
                for rest in unions(n - p, p):
                    res.add(tuple(sorted(s + rest, reverse=True)))
        memo[key] = res
    return memo[key]


total = 0
for n in range(1, 14):
    if n == 1:
        allsp = {(0,)}
    else:
        disc = set()
        for p in range(1, n):
            for s in conn[p]:
                for rest in unions(n - p, p):
                    disc.add(tuple(sorted(s + rest, reverse=True)))
        conn[n] = {comp_spec(s) for s in disc}
        allsp = disc | conn[n]
    for s in allsp:
        c = comp_spec(s)
        for k in range(1, n):
            if 4 * k > 3 * n:
                break
            assert s[k - 1] * c[k - 1] <= n * (n - k)
    total += len(allsp)
print("   %d distinct cograph spectra, no violation" % total)

print("=" * 78)
print("ALL CHECKS PASSED in %.1f s" % (time.time() - T0))
