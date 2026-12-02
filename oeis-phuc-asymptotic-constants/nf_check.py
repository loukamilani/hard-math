# Independent exact check of Phuc's c-conjectures for implicit g.f.s A = G(x, A).
# Works in Q(d) = Q[d]/(K): finds s = A(1/d) as the common root of
# G(1/d,s)-s and G_A(1/d,s)-1 by Euclid over Q(d), then compares
# r*G_x/(2*G_AA) (times pi if the entry uses c/sqrt(pi)) with Phuc's expression.
# Usage: python3 nf_check.py [A-number ...]   (default: all 13 entries; they are
# independent, so they can also be run as separate processes in parallel).
import sympy as sp
from mpmath import mp, mpf, findroot, sqrt, pi, polyroots
mp.dps = 260
x, A, d, s, u = sp.symbols('x A d s u')

def nf_reduce(e, K):
    e = sp.together(sp.expand(e))
    n, m = sp.fraction(e)
    n = sp.Poly(n, d); m = sp.Poly(m, d)
    inv = sp.invert(m, K)          # m^{-1} mod K (fails if m = 0 in Q(d))
    return sp.Poly(n * inv, d).rem(K)

def nf_poly_in_s(e, K):
    # polynomial in s with coefficients reduced mod K
    e = sp.expand(e)
    P = sp.Poly(e, s)
    return [nf_reduce(c, K) for c in P.all_coeffs()]

def strip(cs):
    while cs and cs[0].is_zero:
        cs = cs[1:]
    return cs

def nf_rem(a, b, K):
    a = list(a)
    binv = sp.invert(b[0], K)
    while len(a) >= len(b):
        q = sp.Poly(a[0] * binv, d).rem(K)
        for i in range(len(b)):
            a[i] = sp.Poly(a[i] - q * b[i], d).rem(K)
        a = strip(a[1:]) if a[0].is_zero else a
        a = strip(a)
    return a

def nf_gcd(a, b, K):
    a, b = strip(a), strip(b)
    while b:
        a, b = b, nf_rem(a, b, K)
    return a

def check(name, G, Kexpr, phuc, mode, d_approx, extra=None):
    K = sp.Poly(Kexpr, d)
    assert K.is_irreducible, name
    r = 1/d
    f1 = sp.numer(sp.together(G.subs({x: r, A: s}) - s))
    f2 = sp.numer(sp.together(sp.diff(G, A).subs({x: r, A: s}) - 1))
    g = nf_gcd(nf_poly_in_s(f1, K), nf_poly_in_s(f2, K), K)
    assert len(g) == 2, (name, 'gcd degree', len(g) - 1)
    S = sp.Poly(-g[1] * sp.invert(g[0], K), d).rem(K)   # s in Q(d)
    # evaluate G_x and G_AA at (x, A) = (1/d, S) inside Q(d), reducing mod K after
    # every multiplication (expanding first is far too slow for rational G)
    rinv = sp.Poly(sp.invert(sp.Poly(d, d), K), d)          # 1/d in Q(d)
    def nf_eval(expr):
        P = sp.Poly(sp.expand(expr), x, A)
        acc = sp.Poly(0, d)
        for (i, j), cf in P.terms():
            term = sp.Poly(cf, d)
            for _ in range(i): term = (term * rinv).rem(K)
            for _ in range(j): term = (term * S).rem(K)
            acc = (acc + term).rem(K)
        return acc
    def nf_eval_rational(expr):
        n_, m_ = sp.fraction(sp.together(expr))
        return (nf_eval(n_) * sp.Poly(sp.invert(nf_eval(m_), K), d)).rem(K)
    Gx = nf_eval_rational(sp.diff(G, x))
    GAA = nf_eval_rational(sp.diff(G, A, 2))
    T = (rinv * Gx * sp.Poly(sp.invert(2 * GAA, K), d)).rem(K)   # = pi * c_FS^2
    # numerics at Kotesovec's root
    roots = [z for z in polyroots([int(c) for c in K.all_coeffs()], maxsteps=500, extraprec=800) if abs(z.imag) < mpf(10)**-200 and z.real > 0]
    dr = min(roots, key=lambda z: abs(z.real - mpf(d_approx))).real
    Sval = mpf(sp.N(0)) + sum(mpf(int(c.p)) / mpf(int(c.q)) * dr**k for k, c in enumerate(reversed(S.all_coeffs())))
    # target quantity per normalization:
    #   mode 'plain': a(n) ~ c d^n n^-3/2, so c^2 = T/pi
    #   mode 'sqrtpi': a(n) ~ c d^n/(sqrt(pi) n^3/2), so c^2 = T
    if phuc[0] == 'poly':      # Phuc gives c^2 * (norm) as polynomial in d
        target = sp.Poly(sp.expand(phuc[1]), d).rem(K) if not isinstance(phuc[1], sp.Poly) else phuc[1].rem(K)
        ok = sp.Poly(T - target, d).rem(K).is_zero
    else:                      # Phuc gives c (or c*sqrt(pi)) as root of polynomial Q(c^2)
        Q = phuc[1]
        val = sp.expand(Q.subs(u, T.as_expr()))
        ok = nf_reduce(val, K).is_zero
        npos = sp.Poly(Q, u).count_roots(0, sp.oo)
        print(f"   Phuc's polynomial in u = r^2 has {npos} positive real root(s)")
        ok = ok and npos == 1
    Tval = sum(mpf(int(c.p)) / mpf(int(c.q)) * dr**k for k, c in enumerate(reversed(T.all_coeffs())))
    c = sqrt(Tval / pi) if mode == 'plain' else sqrt(Tval)
    print(f"{name}: K irreducible, gcd linear, exact identity {'HOLDS' if ok else 'FAILS'}; d={mp.nstr(dr,20)} s={mp.nstr(Sval,15)} (s>1: {Sval>1}) c={mp.nstr(c,30)}")
    return ok, dr, Sval, c

cases = [
 ('A198951', (1+x*A)*(1+x**3*A**3), 27*d**3-112*d**2+180*d-324,
   ('poly', sp.Rational(1,54621)*(7859*d**2-17343*d+41715)), 'plain', 3.234076, '0.6286981954423757284622435'),
 ('A216490', 1+x*A**2+x**3*A**5, 256*d**3-1573*d**2+2142*d-3125,
   ('poly', sp.Rational(1,16443304)*(432656*d**2-1205333*d+1584375)), 'plain', 4.9527745, '0.3472109760934755295223550512446412412267'),
 ('A198953', (1+x*A)*(1+x*A**3), 4*d**5-72*d**4+324*d**3-108*d**2+108*d-27,
   ('poly', sp.Rational(1,1147500)*(-1064*d**4+7944*d**3+34884*d**2+27351*d-31806)), 'sqrtpi', 10.5255, '0.5321376859604656812266678970406658537671'),
 ('A218250', (1+x*A)*(1+x**2*A)**2, 4*d**5-8*d**4-16*d**3-11*d**2+12*d-4,
   ('poly', sp.pi*0 + sp.Rational(1,860**2)*(28256*d**4+222036*d**3-23711*d**2-82292*d+25932)), 'plain', 3.36196, '2.227460242885392531198808525530878354'),
 ('A218251', (1+x*A)**2*(1+x**3*A), d**7-20*d**5+12*d**4-8*d**3-12*d**2+4,
   ('poly', sp.Rational(1,2482**2)*(206752*d**6-909307*d**5+847812*d**4-1251664*d**3-1889808*d**2+133160*d+415908)), 'plain', 4.2143, '2.164253883870'),
 ('A200074', (1+x*A**2)*(1+x**2*A), d**7-20*d**5-12*d**4-8*d**3+12*d**2-4,
   ('poly', sp.Rational(1,2482**2)*(-21186*d**6-63456*d**5+660222*d**4+649767*d**3-66884*d**2+583935*d+21800)), 'plain', 4.77054, '0.612892860188927397373456'),
 ('A200725', (1+x**2)*(1+x*A**3), 4*d**7-27*d**6-81*d**4-81*d**2-27,
   ('poly', sp.Rational(1,144)*(-52*d**5+351*d**4+28*d**3+864*d**2+513)), 'plain', 7.1535, '0.26300783791885411389369671'),
 ('A200028', 1+x*A**3+2*x**2*A**2+x**3*A, 4*d**6-27*d**5-36*d**4-8*d**3+4*d+4,
   ('poly', sp.Rational(1,538**2)*(272856*d**5-2044146*d**4-902664*d**3-138236*d**2-129057*d+357804)), 'plain', 7.91823, '0.283739249'),
 ('A200029', 1+x*A**3+x**2*A**2+x**3*A, 4*d**9-27*d**8-18*d**7-11*d**6+14*d**4+10*d**3-3,
   ('poly', sp.Rational(1,120870152)*(15821028*d**8-44879319*d**7-447020667*d**6-596661405*d**5-422978325*d**4-93725181*d**3+125291698*d**2+194395245*d+68124564)), 'plain', 7.40644, '0.268208461330470914429962064'),
 ('A199874', (1+x*A**2)*(1+x**2*A**2), 31*d**5-148*d**4-68*d**3-92*d**2+64*d-16,
   ('rootpoly', 10589104*u**5-9222768*u**4+870944*u**3-46589*u**2+772*u-4), 'plain', 5.28246, '0.49559010377906722118329'),
 ('A200075', (1+x*A**2)*(1+x**2*A**3), 256*d**4-1301*d**3-1028*d**2-1188*d-108,
   ('rootpoly', 569901056*u**4-272097840*u**3+11581968*u**2-129420*u-135), 'sqrtpi', 5.89829, '0.656947859044624009263362998790812821830934'),
 ('A198888', (1+x*A)*(1+x**3*A**4), 283*d**5-1424*d**4+2880*d**3-5632*d**2+768*d-256,
   ('poly', sp.Rational(1,2045413182336)*(2886141257*d**4+30108163672*d**3-77270060032*d**2+30732844032*d-3666337280)), 'sqrtpi', 3.68637, '0.73361916425726935915879240304621641469885'),
 ('A212383', 1+x*A/(1-(x*A)**3), 27*d**6-108*d**5+162*d**4-162*d**3-189*d**2+18*d+23,
   ('poly', sp.Rational(1,128744)*(19710*d**5-87423*d**4+161569*d**3-193999*d**2-52224*d+29371)), 'plain', 2.91702, '0.415028509255451481644332'),
]
import sys
want = sys.argv[1:]
allok = True
for name, G, Kx, phuc, mode, dap, printed in cases:
    if want and name not in want: continue
    # For A199874 the polynomial is in u = c^2*pi = T (plain mode, c = r/sqrt(pi) so r^2 = T);
    # for A200075 c = r with sqrt(pi) normalization so r^2 = c^2 = T.
    ok, dr, Sv, c = check(name, G, Kx, phuc, mode, dap)
    pr = mpf(printed)
    nd = len(printed.split('.')[1])
    match = abs(c - pr) < mpf(10)**(-nd + 1)
    print(f"   printed c matches to {nd} digits: {match};  diff={mp.nstr(c-pr,5)}")
    allok &= ok and match and Sv > 1
print("ALL OK" if allok else "SOME FAILED")
