"""
Exact certificate machinery for the asymptotics of an algebraic power series
A(x) with P(x, A(x)) = 0, A(0) = a0, P_y(0, a0) != 0.

Everything that is used as part of a proof is done in exact rational arithmetic
(sympy Poly over QQ, exact real/complex root isolation, resultants).
Floating point (mpmath) is used only for the digit comparisons at the end.

Checks performed by certify():
 E0  P_y(0,a0) != 0, so A is the unique power-series root, analytic at 0.
 E1  K (Kotesovec's polynomial in d) is irreducible; x0 = 1/d0; in Q(d) the gcd of
     P(1/d,y), P_y(1/d,y) is linear, giving s = S(d) in Q(d); P_x(1/d,s) != 0 and
     P_yy(1/d,s) != 0 in Q(d).
 E2  T = x0*P_x/(2*P_yy) at (x0,s), as an element of Q(d).
 E3  every zero z != 0 of lc_y(P)*disc_y(P) other than x0 has |z| > x0 (exact
     isolating rectangles), and x0 is a zero of it.
 B1  P(x,a0)/x^k has no real zero in (0, x0].
 B2  P(x,s) has no zero in [0, x0)   (via Res_y(P(x,y), minpoly(s)) ).
 B3  P(x0,y) has no zero in [a0, s)   (via Res_x(P(x,y), minpoly(x0)) ).
 plus a1 = A'(0) > 0 and a0 < s.
"""
import sympy as sp
from sympy import QQ, Rational as R
import mpmath as mp

x, y, d = sp.symbols('x y d')


# ---------------------------------------------------------------- number field Q(d)
class NF:
    def __init__(self, K):
        self.K = sp.Poly(K, d, domain=QQ)

    def el(self, e):
        return sp.Poly(e, d, domain=QQ).rem(self.K)

    def inv(self, a):
        return sp.Poly(a, d, domain=QQ).invert(self.K)

    def is_zero(self, a):
        return a.rem(self.K).is_zero


def poly_y_over_nf(nf, expr):
    """expr polynomial in y with coefficients rational functions of d -> list of NF elements
    (index = power of y). Denominators must be powers of d / nonzero mod K."""
    num, den = sp.fraction(sp.together(expr))
    den_el = nf.el(den)
    deninv = nf.inv(den_el)
    pn = sp.Poly(sp.expand(num), y)
    deg = pn.degree()
    coeffs = [nf.el(0)] * (deg + 1)
    for (k,), c in pn.terms():
        coeffs[k] = (nf.el(c) * deninv).rem(nf.K)
    return coeffs


def trim(nf, p):
    p = list(p)
    while p and nf.is_zero(p[-1]):
        p.pop()
    return p


def polydivmod(nf, a, b):
    a = trim(nf, a)
    b = trim(nf, b)
    q = [nf.el(0)] * max(1, len(a) - len(b) + 1)
    lbinv = nf.inv(b[-1])
    while len(a) >= len(b) and a:
        k = len(a) - len(b)
        f = (a[-1] * lbinv).rem(nf.K)
        q[k] = f
        for i in range(len(b)):
            a[i + k] = (a[i + k] - f * b[i]).rem(nf.K)
        a = trim(nf, a)
    return q, a


def polygcd(nf, a, b):
    a = trim(nf, a)
    b = trim(nf, b)
    while b:
        _, r = polydivmod(nf, a, b)
        a, b = b, r
    return a


# ---------------------------------------------------------------- real algebraic numbers
class RealAlg:
    """k-th real root (0-based, increasing) of irreducible g in QQ[t]"""
    def __init__(self, g, k):
        self.g = sp.Poly(g, domain=QQ).monic()
        self.k = k
        ivs = self.g.intervals()
        (a, b), m = ivs[k]
        self.a, self.b = R(a), R(b)

    def refine(self):
        w = (self.b - self.a) / 1000
        if w == 0:
            return
        a, b = self.g.refine_root(self.a, self.b, eps=w)
        self.a, self.b = R(a), R(b)

    def same_as(self, other):
        return self.g == other.g and self.k == other.k

    def num(self, dps=50):
        r = sp.CRootOf(self.g.as_expr(), self.k) if False else None
        mp.mp.dps = dps
        # bisection-free: use sympy nroots on interval via mpmath findroot
        f = sp.lambdify(self.g.gen, self.g.as_expr(), 'mpmath')
        return mp.findroot(f, (mp.mpf(self.a.p) / self.a.q + mp.mpf(self.b.p) / self.b.q) / 2)


def cmp_alg(r1, r2):
    """exact comparison of real algebraic numbers: -1, 0, 1"""
    if r1.same_as(r2):
        return 0
    if r1.g == r2.g:
        return -1 if r1.k < r2.k else 1
    # distinct irreducible polys -> distinct numbers: refine until intervals are disjoint
    for _ in range(200):
        if r1.b < r2.a:
            return -1
        if r2.b < r1.a:
            return 1
        r1.refine()
        r2.refine()
    raise RuntimeError('cmp_alg did not separate')


def rational_alg(q):
    t = sp.Symbol('t')
    return RealAlg(sp.Poly(t - q, t), 0)


def real_roots_alg(f, var):
    """all real roots of f (any poly) as RealAlg objects of its irreducible factors"""
    out = []
    for fac, m in sp.factor_list(sp.Poly(f, var, domain=QQ))[1]:
        fp = sp.Poly(fac, var, domain=QQ)
        if fp.degree() < 1:
            continue
        n = len(fp.intervals())
        for k in range(n):
            out.append(RealAlg(fp, k))
    return out


def roots_in_range(f, var, lo, hi, lo_closed, hi_closed):
    res = []
    for r in real_roots_alg(f, var):
        c1 = cmp_alg(r, lo)
        c2 = cmp_alg(r, hi)
        ok_lo = c1 > 0 or (lo_closed and c1 == 0)
        ok_hi = c2 < 0 or (hi_closed and c2 == 0)
        if ok_lo and ok_hi:
            res.append(r)
    return res


def alg_of_numeric(g, var, val):
    """the real root of irreducible g closest to numeric val, as RealAlg"""
    gp = sp.Poly(g, var, domain=QQ)
    ivs = gp.intervals()
    best = None
    for k, ((a, b), m) in enumerate(ivs):
        mid = (float(a) + float(b)) / 2
        if best is None or abs(mid - val) < best[0]:
            best = (abs(mid - val), k)
    return RealAlg(gp, best[1])


# ---------------------------------------------------------------- moduli of complex roots
def all_roots_exceed(f, var, x0alg, exclude_x0=True, eps0=R(1, 10**3)):
    """True if every nonzero complex root z of f, other than x0 itself, has |z| > x0.
    Returns (ok, details)."""
    details = []
    ok = True
    fl = sp.factor_list(sp.Poly(f, var, domain=QQ))[1]
    hi2 = None
    for fac, m in fl:
        fp = sp.Poly(fac, var, domain=QQ)
        if fp.degree() < 1:
            continue
        if fp.degree() == 1 and fp.eval(0) == 0:
            details.append(('factor t (root 0) ignored', str(fac)))
            continue
        is_K = (fp.monic() == x0alg.g)
        eps = eps0
        for attempt in range(12):
            re_ivs, c_ivs = fp.intervals(all=True, eps=eps)
            bad = False
            info = []
            # real roots
            for k, ((a, b), mm) in enumerate(re_ivs):
                a, b = R(a), R(b)
                if is_K and k == x0alg.k:
                    info.append(('x0 itself', float(a)))
                    continue
                # need |r| > x0: either a > x0_hi or b < -x0_hi
                xa, xb = x0alg.a, x0alg.b
                if a > xb or b < -xb:
                    info.append(('real', float(a), float(b)))
                else:
                    bad = True
            for (z1, z2), mm in c_ivs:
                ra, ia = sp.re(z1), sp.im(z1)
                rb, ib = sp.re(z2), sp.im(z2)
                ra, ia, rb, ib = R(ra), R(ia), R(rb), R(ib)
                assert ra <= rb and ia <= ib
                mx = 0 if ra <= 0 <= rb else min(ra * ra, rb * rb)
                my = 0 if ia <= 0 <= ib else min(ia * ia, ib * ib)
                if mx + my > x0alg.b ** 2:
                    info.append(('complex', float(ra), float(ia), float((mx + my) ** 0.5 if False else 0)))
                else:
                    bad = True
            if not bad:
                details.append((str(fac), 'ok', len(re_ivs), len(c_ivs)))
                break
            eps = eps / 1000
            x0alg.refine()
        else:
            ok = False
            details.append((str(fac), 'FAILED'))
    return ok, details


# ---------------------------------------------------------------- series coefficients
def series_coeffs(P, a0, N):
    """coefficients a_0..a_N of the power series root A of P(x,A)=0 with A(0)=a0,
    exact integers/rationals. P polynomial in x,y with rational coeffs."""
    Pp = sp.Poly(P, x, y)
    terms = [(i, j, sp.Rational(c)) for (i, j), c in Pp.terms()]
    J = max(j for i, j, c in terms)
    Py0 = sum(c * j * sp.Rational(a0) ** (j - 1) for i, j, c in terms if i == 0 and j >= 1)
    assert Py0 != 0
    from fractions import Fraction
    terms = [(i, j, Fraction(int(c.p), int(c.q))) for i, j, c in terms]
    Py0 = Fraction(int(sp.Rational(Py0).p), int(sp.Rational(Py0).q))
    a = [Fraction(a0)]
    pw = {0: [Fraction(1)], 1: a}  # pw[j] = coefficient list of A^j
    for j in range(2, J + 1):
        pw[j] = [Fraction(a0) ** j]
    for n in range(1, N + 1):
        a.append(Fraction(0))
        for j in range(2, J + 1):
            prev = pw[j - 1]
            pw[j].append(sum(prev[k] * a[n - k] for k in range(n + 1)))
        for j in range(J + 1):
            if j != 1 and len(pw[j]) <= n:
                pw[j].append(Fraction(0))
        # value of [x^n] P(x,A) with a_n = 0
        val = Fraction(0)
        for i, j, c in terms:
            if n - i >= 0:
                val += c * pw[j][n - i]
        an = -val / Py0
        a[n] = an
        for j in range(2, J + 1):
            pw[j][n] += j * Fraction(a0) ** (j - 1) * an
    return a


def read_bfile(path):
    out = {}
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        parts = line.split()
        if len(parts) >= 2:
            out[int(parts[0])] = int(parts[1])
    return out


# ---------------------------------------------------------------- rational interval arithmetic
from fractions import Fraction as _F


class Iv:
    """closed interval [lo, hi] with exact rational endpoints"""
    def __init__(self, lo, hi=None):
        if hi is None:
            hi = lo
        self.lo, self.hi = _F(lo), _F(hi)
        assert self.lo <= self.hi

    def __add__(self, o):
        o = o if isinstance(o, Iv) else Iv(o)
        return Iv(self.lo + o.lo, self.hi + o.hi)
    __radd__ = __add__

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def __sub__(self, o):
        o = o if isinstance(o, Iv) else Iv(o)
        return self + (-o)

    def __rsub__(self, o):
        return Iv(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, Iv) else Iv(o)
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return Iv(min(p), max(p))
    __rmul__ = __mul__

    def contains0(self):
        return self.lo <= 0 <= self.hi

    def __repr__(self):
        return '[%s, %s]' % (float(self.lo), float(self.hi))


def _frac(q):
    q = sp.Rational(q)
    return _F(int(q.p), int(q.q))


def iv_of_alg(r):
    return Iv(_frac(r.a), _frac(r.b))


def iv_eval(expr, vars_, ivs):
    """interval enclosure of polynomial expr (rational coeffs) at interval arguments (Horner-free
    term-by-term evaluation, rigorous)"""
    p = sp.Poly(expr, *vars_)
    tot = Iv(0)
    for mon, c in p.terms():
        t = Iv(_frac(c))
        for v, e in zip(ivs, mon):
            for _ in range(e):
                t = t * v
        tot = tot + t
    return tot
