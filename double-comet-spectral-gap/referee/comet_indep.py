"""Referee's independent certification of the gaps g(C(k, n-2k)) of balanced double comets.

Method (different from comet_cert.py, which uses Sturm counts on the quotient matrix):
the two hubs are the only vertices kept in a Schur complement.  For z > 2 every eliminated
block (the k-leaf clusters and the path interior) has spectral radius < 2, and the 2x2 Schur
matrix is [[a, -b], [-b, a]] with a = z - k/z - p_{L-2}/p_{L-1}, b = 1/p_{L-1}, where L = l-1 is
the number of path edges and p_j = det(zI - A(P_j)), p_{-1} = 0, p_0 = 1.  Hence the eigenvalues
of C(k,l) above 2 are exactly the zeros above 2 of
    F_s(z) = z - k/z - (p_{L-2}(z) + 1)/p_{L-1}(z)     (symmetric vectors)
    F_a(z) = z - k/z - (p_{L-2}(z) - 1)/p_{L-1}(z)     (antisymmetric vectors),
and each of F_s, F_a is strictly increasing on [2, oo) (Schur derivative is positive definite),
so has at most one zero there.  lambda_1 is the zero of F_s (k >= 3), lambda_2 is the zero of F_a
if F_a(2) < 0, and lambda_2 <= 2 otherwise.
Signs of F at a dyadic rational z = m/2^P are computed EXACTLY with integers
(multiply by z p_{L-1} > 0 and by 2^{P(L+1)}).  For k <= 2 the comet is P_n (k = 0, 1) or
C(2, n-4), whose gaps are bounded below by 12/(n+1)^2 and 4/(n-3)^2 (Lemma 5.1 of the paper);
those bounds are used as certified lower bounds only (never as minimisers).
Output per n: n, best k, certified [lo, hi] of its gap (as exact-rational-derived decimals,
lo rounded down and hi rounded up), and the certified ratio min_{k' != k} lo(k') / hi(k).
"""
import sys, math
import mpmath
from fractions import Fraction

def sign_F(k, L, m, P, anti):
    """exact sign of F_s (anti=False) or F_a (anti=True) at z = m / 2^P (requires z > 2)."""
    s = 1 << P; s2 = s * s
    # scaled path polys: Pj = 2^{P j} p_j(z);  P_{-1} = 0, P_0 = 1
    Pm2, Pm1 = 0, 1          # P_{-1}, P_0
    if L == 1:
        PL2, PL1 = 0, 1      # p_{L-2} = p_{-1}, p_{L-1} = p_0
    else:
        for _ in range(L - 1):
            Pm2, Pm1 = Pm1, m * Pm1 - s2 * Pm2
        PL2, PL1 = Pm2, Pm1
    # z^2 p_{L-1} - k p_{L-1} - z (p_{L-2} +- 1), times 2^{P(L+1)}
    val = m * m * PL1 - k * s2 * PL1 - m * s2 * PL2 + (m * (1 << (P * L)) if anti else -m * (1 << (P * L)))
    return (val > 0) - (val < 0)

def F_mp(k, L, z, anti):
    p = [mpmath.mpf(0), mpmath.mpf(1)]   # p_{-1}, p_0
    for _ in range(L - 1):
        p.append(z * p[-1] - p[-2])
    pL1, pL2 = p[-1], p[-2]
    return z - k / z - (pL2 + (-1 if anti else 1)) / pL1

def root_above2(k, L, anti, lo, hi):
    f = lambda z: F_mp(k, L, z, anti)
    a, b = mpmath.mpf(lo), mpmath.mpf(hi)
    fa, fb = f(a), f(b)
    assert fa < 0 < fb
    # bisection to moderate accuracy then secant/Newton via findroot
    for _ in range(60):
        c = (a + b) / 2
        if f(c) < 0: a = c
        else: b = c
    return mpmath.findroot(f, (a, b), solver='illinois', tol=mpmath.mpf(10) ** (-mpmath.mp.dps + 8), maxsteps=400)

def certify_root(k, L, anti, x, P):
    """return dyadic rationals (lo, hi) with F(lo) < 0 < F(hi) around approximation x."""
    sc = 1 << P
    for w in (10, 100, 10 ** 4, 10 ** 8):
        m0 = int(mpmath.floor(x * sc))
        mlo, mhi = m0 - w, m0 + w
        if 2 * sc < mlo and sign_F(k, L, mlo, P, anti) < 0 and sign_F(k, L, mhi, P, anti) > 0:
            return Fraction(mlo, sc), Fraction(mhi, sc)
    raise RuntimeError('certification failed %s' % ((k, L, anti),))

def comet_gap(k, l):
    """certified (lo, hi) for g(C(k,l)), k >= 3."""
    L = l - 1
    est = (l / 2) * math.log10(max(k - 1, 2)) + 40
    mpmath.mp.dps = int(est)
    P = int((int(est) - 12) * 3.3)
    t = k - 1
    Lam = mpmath.sqrt(t) + 1 / mpmath.sqrt(t)
    x1 = root_above2(k, L, False, Lam, mpmath.mpf(k + 2))
    a1, b1 = certify_root(k, L, False, x1, P)
    # lambda_2
    if F2_nonneg(k, L):
        return a1 - 2, b1  # lambda_2 in [0, 2]: lambda_1 - 2 <= gap <= lambda_1
    x2 = root_above2(k, L, True, mpmath.mpf(2) + mpmath.mpf(10) ** (-mpmath.mp.dps + 10), x1)
    a2, b2 = certify_root(k, L, True, x2, P)
    assert b2 < a1
    return a1 - b2, b1 - a2

def F2_nonneg(k, L):
    """exact F_a(2) >= 0 ?  p_j(2) = j + 1."""
    pL1 = Fraction(L)          # p_{L-1}(2) = L
    pL2 = Fraction(L - 1)      # p_{L-2}(2) = L - 1  (p_{-1} = 0 when L = 1)
    return Fraction(2) - Fraction(k, 2) - (pL2 - 1) / pL1 >= 0

def table_row(n):
    rows = []
    for k in range(0, (n - 2) // 2 + 1):
        l = n - 2 * k
        if k <= 2:
            lb = Fraction(12, (n + 1) ** 2) if k <= 1 else Fraction(4, (n - 3) ** 2)
            rows.append((k, lb, None))
        else:
            lo, hi = comet_gap(k, l)
            rows.append((k, lo, hi))
    cand = [t for t in rows if t[2] is not None]
    kb, lob, hib = min(cand, key=lambda t: t[2])
    other_lo = min(t[1] for t in rows if t[0] != kb)
    assert hib < other_lo, ('best not separated', n)
    return kb, lob, hib, other_lo / hib

def dec(fr, up):
    """22-digit decimal that is <= fr (up=False) or >= fr (up=True): the 30-digit value is moved
    outward by a relative 1e-19, more than the 30-digit conversion error plus the 22-digit rounding."""
    mpmath.mp.dps = 30
    x = mpmath.mpf(fr.numerator) / fr.denominator
    return mpmath.nstr(x * (1 + mpmath.mpf(10) ** -19 if up else 1 - mpmath.mpf(10) ** -19), 22)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else range(20, 200)
    for n in ns:
        kb, lo, hi, ratio = table_row(n)
        mpmath.mp.dps = 30
        print(n, kb, dec(lo, False), dec(hi, True), mpmath.nstr(mpmath.mpf(ratio.numerator) / ratio.denominator, 10), flush=True)
