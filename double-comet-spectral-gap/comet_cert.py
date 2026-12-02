"""Certified spectral gaps of balanced double comets C(k, l), n = 2k + l.

Eigenvalues of C(k,l) = eigenvalues of the (l+2)x(l+2) zero-diagonal tridiagonal
quotient with off-diagonal products  k, 1, ..., 1, k  (cluster-hub-path-hub-cluster),
plus 2k-2 zeros.  (k = 0: the path itself.)
Certification: mpmath approximations, then exact integer Sturm counts at dyadic
rationals: #sign changes of p_j(x) = det(xI - T_j) equals #eigenvalues > x.
Output: for each n, k, rational-bounded interval [glo, ghi] for g(C(k, n-2k)).
"""
import sys, mpmath
from fractions import Fraction

def prods(k, l):
    if k == 0:
        return [1] * (l - 1)
    return [k] + [1] * (l - 1) + [k]

def sturm_above(pr, num, P):
    """# eigenvalues > num/2^P of zero-diag tridiagonal with off-diag products pr. None if a minor vanishes."""
    den = 1 << P
    d2 = den * den
    a, b = 1, num  # P_0, P_1 (scaled)
    ch = 0
    if b == 0:
        return None
    if b < 0:
        ch += 1
    for c in pr[1:] if False else pr:
        a, b = b, num * b - c * d2 * a
        if b == 0:
            return None
        if (a < 0) != (b < 0):
            ch += 1
    return ch

def _newton_top(diag, pr, dps):
    import numpy as np
    m = len(diag)
    T = np.diag(np.array(diag, dtype=float))
    for i, c in enumerate(pr):
        T[i, i + 1] = T[i + 1, i] = c ** 0.5
    s = max(np.linalg.eigvalsh(T)) if m > 0 else None
    def poly(x):
        a, b = mpmath.mpf(1), x - diag[0]
        da, db = mpmath.mpf(0), mpmath.mpf(1)
        for i, c in enumerate(pr):
            dd = diag[i + 1]
            a, b, da, db = b, (x - dd) * b - c * a, db, b + (x - dd) * db - c * da
        return b, db
    x = mpmath.mpf(s) + mpmath.mpf(10) ** -12
    for _ in range(500):
        f, df = poly(x)
        dx = f / df
        x -= dx
        if abs(dx) < mpmath.mpf(10) ** (-dps + 5):
            break
    return x

def top2_approx(pr, dps):
    """top symmetric and top antisymmetric eigenvalue of the palindromic quotient."""
    mpmath.mp.dps = dps
    m = len(pr) + 1
    h = m // 2
    if m % 2 == 0:
        ps = pr[:h - 1]
        sym = _newton_top([0] * (h - 1) + [1], ps, dps)
        ant = _newton_top([0] * (h - 1) + [-1], ps, dps)
    else:
        sym = _newton_top([0] * (h + 1), pr[:h - 1] + [2], dps)
        ant = _newton_top([0] * h, pr[:h - 1], dps)
    return [sym, ant]

def certify(k, l, dps=None):
    pr = prods(k, l)
    # gap roughly (k-1)^{-(l-2)/2}; choose precision generously
    import math
    est = (l / 2) * math.log10(max(k, 2)) + 30
    dps = dps or int(est + 40)
    l1, l2 = top2_approx(pr, dps)
    eps = mpmath.mpf(10) ** (-(dps - 15))
    P = int((dps - 10) * 3.33)
    def dy(x):
        return int(mpmath.floor(x * (1 << P)))
    pts = [dy(l1 + eps) + 1, dy(l1 - eps), dy(l2 + eps) + 1, dy(l2 - eps)]
    cnt = [sturm_above(pr, p, P) for p in pts]
    want = [0, 1, 1, 2]
    if cnt != want or not (pts[2] < pts[1]):
        return None
    den = Fraction(1, 1 << P)
    b1, a1, b2, a2 = [Fraction(p) * den for p in pts]
    return (a1 - b2, b1 - a2)  # certified interval for gap

if __name__ == "__main__":
    n0, n1 = int(sys.argv[1]), int(sys.argv[2])
    for n in range(n0, n1 + 1):
        res = []
        for k in range(0, (n - 2) // 2 + 1):
            l = n - 2 * k
            r = certify(k, l)
            if r is None:
                r = certify(k, l, dps=int((l / 2) * 2 + 120))
            assert r is not None, (n, k)
            res.append((k, r))
        res.sort(key=lambda t: t[1][1])
        (kb, (lo, hi)), (k2, (lo2, hi2)) = res[0], res[1]
        assert hi < lo2, "best not separated"
        print(n, kb, mpmath.nstr(mpmath.mpf(lo.numerator) / lo.denominator, 20),
              mpmath.nstr(mpmath.mpf(hi.numerator) / hi.denominator, 20), k2,
              mpmath.nstr(mpmath.mpf(lo2.numerator) / lo2.denominator / (mpmath.mpf(hi.numerator) / hi.denominator), 8),
              flush=True)
