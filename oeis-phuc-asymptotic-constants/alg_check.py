# Independent check of the fold-point lemma hypotheses and Phuc's identities for algebraic
# g.f.s P(x, A(x)) = 0 (entries whose defining equation has negative coefficients or 1/A).
# Lemma (fold point): with x0 = 1/d, s = A(x0-), need (i) P = P_y = 0, P_x != 0, P_yy != 0 at (x0,s);
# (ii) lc_y(P)*disc_y(P) has no zero in 0 < |x| <= x0 other than x0; (iii) P(x,a0) != 0 on (0,x0],
# P(x,s) != 0 on [0,x0), P(x0,y) != 0 on [a0,s).  Then pi*c_FS^2 = T = x0*P_x/(2*P_yy).
import sys
import sympy as sp
from mpmath import mp, mpf, polyroots, sqrt, pi, nstr
mp.dps = 80
x, y, d, u = sp.symbols('x y d u')

def nf_inv(a, K): return sp.Poly(sp.invert(a, K), d)
def nf_red(e, K):
    n_, m_ = sp.fraction(sp.together(sp.expand(e)))
    return (sp.Poly(n_, d) * nf_inv(sp.Poly(m_, d), K)).rem(K)
def strip(c):
    while c and c[0].is_zero: c = c[1:]
    return c
def nf_rem(a, b, K):
    a = list(a); binv = nf_inv(b[0], K)
    while len(a) >= len(b):
        q = (a[0] * binv).rem(K)
        for i in range(len(b)): a[i] = (a[i] - q * b[i]).rem(K)
        a = strip(a)
    return a
def nf_gcd(a, b, K):
    a, b = strip(a), strip(b)
    while b: a, b = b, nf_rem(a, b, K)
    return a

def series(P, a0, N):
    # A = a0 + a1 x + ...: solve P(x, A) = 0 order by order (P_y(0,a0) != 0)
    Py0 = sp.diff(P, y).subs({x: 0, y: a0})
    Pp = sp.Poly(P, x, y)
    coeffs = [sp.Integer(a0)]
    # represent A as list; evaluate P(x, A) mod x^(n+1) incrementally (simple, O(N^2 * deg))
    terms = Pp.terms()
    maxdy = max(j for (i, j), c in terms)
    for n in range(1, N + 1):
        A = coeffs + [0]
        # powers of A up to maxdy, truncated at x^n
        pw = [[sp.Integer(1)] + [0] * n]
        for k in range(1, maxdy + 1):
            prev = pw[-1]; new = [0] * (n + 1)
            for i in range(n + 1):
                if prev[i] == 0: continue
                for j in range(n + 1 - i): new[i + j] += prev[i] * A[j]
            pw.append(new)
        val = 0
        for (i, j), c in terms:
            if i <= n: val += c * pw[j][n - i]
        coeffs.append(-val / Py0)
    return coeffs

def check(name, P, a0, Kx, claim, mode, d_approx, printed, bfile=None, N=150):
    out = []
    K = sp.Poly(Kx, d); assert K.is_irreducible
    Px, Py, Pyy = sp.diff(P, x), sp.diff(P, y), sp.diff(P, y, 2)
    assert P.subs({x: 0, y: a0}) == 0 and Py.subs({x: 0, y: a0}) != 0
    A = series(P, a0, N)
    ok_series = A[1] > 0
    if bfile:
        b = {}
        for line in open(bfile):
            p_ = line.split()
            if len(p_) == 2 and p_[0].lstrip('-').isdigit(): b[int(p_[0])] = int(p_[1])
        match = all(A[n] == b[n] for n in range(min(N, max(b)) + 1) if n in b)
        out.append(f'series = b-file for n <= {min(N, max(b))}: {match}')
        ok_series &= match
    # s in Q(d) via Euclid
    f1 = sp.numer(sp.together(P.subs(x, 1/d))); f2 = sp.numer(sp.together(Py.subs(x, 1/d)))
    c1 = [nf_red(c, K) for c in sp.Poly(sp.expand(f1), y).all_coeffs()]
    c2 = [nf_red(c, K) for c in sp.Poly(sp.expand(f2), y).all_coeffs()]
    g = nf_gcd(c1, c2, K); assert len(g) == 2, 'gcd not linear'
    S = (-g[1] * nf_inv(g[0], K)).rem(K)
    sub = {x: 1/d, y: S.as_expr()}
    PxS, PyyS = nf_red(Px.subs(sub), K), nf_red(Pyy.subs(sub), K)
    assert not PxS.is_zero and not PyyS.is_zero
    T = (nf_inv(sp.Poly(d, d), K) * PxS * nf_inv(2 * PyyS, K)).rem(K)
    if claim[0] == 'poly':
        ok_id = (T - sp.Poly(claim[1], d)).rem(K).is_zero
    else:
        ok_id = nf_red(sp.expand(claim[1].subs(u, T.as_expr())), K).is_zero and sp.Poly(claim[1], u).count_roots(0, sp.oo) == 1
    # numerics at Kotesovec's root
    roots = [r.real for r in polyroots([int(c) for c in K.all_coeffs()], maxsteps=400, extraprec=600) if abs(r.imag) < mpf(10)**-60]
    d0 = min(roots, key=lambda r: abs(r - mpf(d_approx))); x0 = 1/d0
    ev = lambda p: sum(mpf(int(c.p)) / int(c.q) * d0**k for k, c in enumerate(reversed(p.all_coeffs())))
    s0, T0 = ev(S), ev(T)
    c = sqrt(T0/pi) if mode == 'plain' else sqrt(T0)
    pr = mpf(printed); nd = len(printed.split('.')[1])
    ok_digits = abs(c - pr) < mpf(10)**(-nd + 1)
    # (ii) discriminant condition
    Dpol = sp.Poly(sp.expand(sp.LC(sp.Poly(P, y)) * sp.discriminant(P, y)), x)
    Dr = []
    for fac, mult in sp.factor_list(Dpol.as_expr(), x)[1]:   # roots of each irreducible factor (avoids repeated roots)
        fp = sp.Poly(fac, x)
        if fp.degree() > 0:
            Dr += polyroots([int(c_) for c_ in fp.all_coeffs()], maxsteps=800, extraprec=2000)
    nz = [r for r in Dr if abs(r) > mpf(10)**-40]
    near = [r for r in nz if abs(r - x0) < mpf(10)**-30]
    others = [abs(r) for r in nz if abs(r - x0) >= mpf(10)**-30]
    margin = min(others) / x0 - 1 if others else mpf('inf')
    lc_x0 = sp.Poly(sp.LC(sp.Poly(P, y)), x).eval(sp.Rational(1)) if False else None
    ok_disc = len(near) >= 1 and margin > mpf(10)**-20
    # (iii)
    def real_roots_in(poly_coeffs, lo, hi):
        rs = polyroots(poly_coeffs, maxsteps=800, extraprec=2000)
        return [r.real for r in rs if abs(r.imag) < mpf(10)**-30 and lo - mpf(10)**-30 <= r.real <= hi + mpf(10)**-30]
    Pa0 = sp.Poly(sp.expand(P.subs(y, a0)), x)
    exact_a0 = [r for r in Pa0.real_roots() if 0 < r and sp.N(r, 50) <= sp.N(x0, 50) + sp.Rational(1, 10**40)] if Pa0.degree() > 0 else []
    Pxs = sp.Poly(P, x)                     # coefficients in y -> evaluate at s0
    cx = [sp.lambdify(y, cf, 'mpmath')(s0) for cf in Pxs.all_coeffs()]
    bad_s = [r for r in real_roots_in(cx, mpf(0), x0) if abs(r - x0) > mpf(10)**-25]
    Pys = sp.Poly(P, y)
    cy = [sp.lambdify(x, cf, 'mpmath')(x0) for cf in Pys.all_coeffs()]
    bad_y = [r for r in real_roots_in(cy, mpf(a0), s0) if abs(r - s0) > mpf(10)**-25]
    ok_iii = (not exact_a0) and (not bad_s) and (not bad_y) and s0 > a0
    allok = ok_series and ok_id and ok_digits and ok_disc and ok_iii
    out.append(f'identity exact: {ok_id}; c = {nstr(c, 30)} matches {nd} printed digits: {ok_digits}; s = {nstr(s0, 20)}')
    out.append(f'(ii) disc*lc zeros: x0 found {len(near)}x, nearest other zero has |x|/x0 - 1 = {nstr(margin, 6)}; (iii) P(x,a0) roots in (0,x0]: {len(exact_a0)}, P(x,s) roots in [0,x0): {len(bad_s)}, P(x0,y) roots in [a0,s): {len(bad_y)}')
    print(f'{name}: {"OK" if allok else "PROBLEM"}'); [print('   ' + o) for o in out]
    return allok

DL = sys.argv[1] if len(sys.argv) > 1 else '.'
cases = [
 ('A216359', y**2 - (1 + x*y**2)*(y + x), 1, d**7-20*d**5-12*d**4-8*d**3+12*d**2-4,
   ('poly', sp.Rational(1, 2482**2)*(5092*d**6-160521*d**5-135130*d**4+3253293*d**3+2758068*d**2+574519*d-2059844)), 'sqrtpi', 4.7705, '1.27852844884923435863262213680985089152'),
 ('A216617', (1 + x*(1-x)*y**2)*(1 + x**2*y) - y, 1, d**6-12*d**4-8*d**3-16*d**2+4*d+4,
   ('poly', sp.Rational(1, 5238**2)*(-245714*d**5+1043860*d**4+876655*d**3-2748766*d**2-796064*d-87424)), 'plain', 3.87819, '0.561628033'),
 ('A216447', (1 + x*(1-x)*y**2)*(1 + x**2*y**2) - y, 1, 31*d**5-187*d**4+272*d**3-384*d**2+512*d-256,
   ('rootpoly', 1739968*u**5+1737337*u**4-886816*u**3-807296*u**2+165888*u-12288), 'plain', 4.544776, '0.448853665050529472948816'),
 ('A200755', 1 + x*y**3 - x**2*y**2 - y, 1, 4*d**4-23*d**3-5*d**2-4*d-4,
   ('poly', sp.Rational(1, 29768)*(4308*d**3-29335*d**2+21720*d+708)), 'plain', 5.99115, '0.214566307956522153666714736272121899143'),
 ('A200030', 1 + x*y**3 - 2*x**2*y**2 + x**3*y - y, 1, 4*d**6-27*d**5+36*d**4-8*d**3-4*d+4,
   ('poly', sp.Rational(1, 1510**2)*(322008*d**5-1774578*d**4+322056*d**3+2218316*d**2-80673*d-219564)), 'plain', 5.0462857, '0.173559437769138492910993971173612172'),
 ('A200757', sp.expand(sp.numer(sp.together(x + (x + y)**2/(1 - x - y) - y**2/(1 - y) - y))), 0, 4*d**3-32*d**2-8*d+5,
   ('poly', sp.Rational(1, 37**2)*(105*d**2-758*d-815)), 'plain', 8.22469, '0.11149743370995366254'),
 ('A243412', sp.expand((y - 1 - x*y**2)*(1 + x**2*(1 + x)*y) + x**4*y**3), 1, d**8-2*d**7-10*d**6+12*d**5-5*d**4-2*d**3-5*d**2-8*d-3,
   ('poly', sp.Rational(1, 5339912)*(-53215*d**7+156201*d**6+244495*d**5-710022*d**4+2291552*d**3-713591*d**2-120576*d+610566)), 'plain', 3.88216, '0.56162811676670317653498040062091920282038218'),
 ('A122446', 1 + x*y**2 + 2*x**2*(y**2 - y) - y, 1, d**4-4*d**3-4*d**2+4,
   ('rootpoly', 5184*u**4-320*u**3-2032*u**2-944*u-59), 'sqrtpi', 4.79754, '0.90821488202041761938'),
]
allok = True
want = sys.argv[2:]
for name, P, a0, Kx, claim, mode, dap, printed in cases:
    if want and name not in want: continue
    allok &= check(name, P, a0, Kx, claim, mode, dap, printed, bfile=f'{DL}/b{name[1:]}.txt', N=150)
print('ALL OK' if allok else 'SOME PROBLEM')
