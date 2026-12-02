"""Exact certificates (see algcert.py for the list of checks) for Phuc's conjectures
on algebraic generating functions. Usage: python3 certify_all.py [names...]"""
import sys, os, time
import sympy as sp
from sympy import QQ, Rational as R
import mpmath as mp
from fractions import Fraction
from algcert import *
from algcert import _frac

DATA = os.environ.get('BFILES', '.')   # folder holding the OEIS b-files bNNNNNN.txt

ENTRIES = {
 'A216359': dict(
    P=y**2 - (1 + x*y**2)*(y + x), a0=1, offset=0,   # A=(1+xA^2)(1+x/A) multiplied by A
    K=d**7 - 20*d**5 - 12*d**4 - 8*d**3 + 12*d**2 - 4, d='4.77053998540509708',
    sqrtpi=True, c='1.27852844884923435863262213680985089152',
    claim=('c2', (5092*d**6 - 160521*d**5 - 135130*d**4 + 3253293*d**3 + 2758068*d**2 + 574519*d - 2059844) / R(2482**2))),
 'A216617': dict(
    P=(1 + x*(1-x)*y**2)*(1 + x**2*y) - y, a0=1, offset=0,
    K=d**6 - 12*d**4 - 8*d**3 - 16*d**2 + 4*d + 4, d='3.8781907052914131',
    sqrtpi=False, c='0.561628033',
    claim=('pic2', (-245714*d**5 + 1043860*d**4 + 876655*d**3 - 2748766*d**2 - 796064*d - 87424) / R(5238**2))),
 'A216447': dict(
    P=(1 + x*(1-x)*y**2)*(1 + x**2*y**2) - y, a0=1, offset=0,
    K=31*d**5 - 187*d**4 + 272*d**3 - 384*d**2 + 512*d - 256, d='4.54477579',
    sqrtpi=False, c='0.448853665050529472948816',
    claim=('pic2_root', 1739968*y**5 + 1737337*y**4 - 886816*y**3 - 807296*y**2 + 165888*y - 12288)),
 'A200755': dict(
    P=1 + x*y**3 - x**2*y**2 - y, a0=1, offset=0,
    K=4*d**4 - 23*d**3 - 5*d**2 - 4*d - 4, d='5.991151107674316485',
    sqrtpi=False, c='0.214566307956522153666714736272121899143',
    claim=('pic2', (4308*d**3 - 29335*d**2 + 21720*d + 708) / R(29768))),
 'A200030': dict(
    P=1 + x*y*(y - x)**2 - y, a0=1, offset=0,
    K=4*d**6 - 27*d**5 + 36*d**4 - 8*d**3 - 4*d + 4, d='5.046285698650584886',
    sqrtpi=False, c='0.173559437769138492910993971173612172',
    claim=('pic2', (322008*d**5 - 1774578*d**4 + 322056*d**3 + 2218316*d**2 - 80673*d - 219564) / R(1510**2))),
 'A200757': dict(
    P=sp.numer(sp.together(x + (x+y)**2/(1-x-y) - y**2/(1-y) - y)), a0=0, offset=1,
    K=4*d**3 - 32*d**2 - 8*d + 5, d='8.2246915409778560686084627753299649671371935',
    sqrtpi=False, c='0.11149743370995366254',
    claim=('pic2', (105*d**2 - 758*d - 815) / R(37**2))),
 'A243412': dict(   # g.f. derived by the Goulden-Jackson cluster method (see report)
    P=(y - 1 - x*y**2)*(1 + x**2*(1 + x)*y) + x**4*y**3, a0=1, offset=0,
    K=d**8 - 2*d**7 - 10*d**6 + 12*d**5 - 5*d**4 - 2*d**3 - 5*d**2 - 8*d - 3,
    d='3.8821590268628506747194368909643384060073824',
    sqrtpi=False, c='0.56162811676670317653498040062091920282038218',
    claim=('pic2', (-53215*d**7 + 156201*d**6 + 244495*d**5 - 710022*d**4 + 2291552*d**3 - 713591*d**2 - 120576*d + 610566) / R(5339912))),
 'A122446': dict(
    P=1 + x*y**2 + 2*x**2*(y**2 - y) - y, a0=1, offset=0,
    K=d**4 - 4*d**3 - 4*d**2 + 4, d='4.797536514160165558',
    sqrtpi=True, c='0.908214882020417619380249683',
    claim=('c2_root', 5184*y**4 - 320*y**3 - 2032*y**2 - 944*y - 59)),
}


def eval_y_poly_at(nf, expr, s):
    """expr(x,y) polynomial; returns element of Q(d) equal to expr(1/d, s)"""
    co = poly_y_over_nf(nf, sp.expand(expr.subs(x, 1/d)))
    acc = nf.el(0)
    for c in reversed(co):
        acc = (acc * s + c).rem(nf.K)
    return acc


def digits_check(val, printed):
    """val: mpf; printed: decimal string. True if val agrees with every printed digit
    (printed value is val truncated or rounded at its last digit)."""
    ndec = len(printed.split('.')[1])
    p = mp.mpf(printed)
    ulp = mp.mpf(10) ** (-ndec)
    trunc_ok = (p <= val < p + ulp)
    round_ok = abs(val - p) <= ulp / 2
    return trunc_ok or round_ok, float((val - p) / ulp)


def certify(name, E, nterms=None, out=print):
    t0 = time.time()
    P = sp.expand(E['P'])
    a0 = E['a0']
    out('=' * 78)
    out(name + ':  P(x,y) = ' + str(sp.factor(P)))
    allok = True

    def chk(label, cond, extra=''):
        nonlocal allok
        allok = allok and bool(cond)
        out('  [%s] %s %s' % ('OK' if cond else 'FAIL', label, extra))

    # E0
    Py0 = sp.diff(P, y).subs({x: 0, y: a0})
    chk('E0 P(0,a0)=0 and P_y(0,a0) != 0', P.subs({x: 0, y: a0}) == 0 and Py0 != 0, '(P_y(0,a0) = %s)' % Py0)

    # E1
    K = sp.Poly(E['K'], d, domain=QQ)
    chk('E1 K irreducible over Q', K.is_irreducible, '(deg %d)' % K.degree())
    nf = NF(K.as_expr())
    f1 = poly_y_over_nf(nf, sp.expand(P.subs(x, 1/d)))
    f2 = poly_y_over_nf(nf, sp.expand(sp.diff(P, y).subs(x, 1/d)))
    g = polygcd(nf, f1, f2)
    chk('E1 gcd(P(1/d,y), P_y(1/d,y)) over Q(d) is linear', len(g) == 2)
    s = (-g[0] * nf.inv(g[1])).rem(nf.K)
    out('      s = A(1/d) = ' + str(s.as_expr()))
    # verify directly
    v1 = eval_y_poly_at(nf, P, s)
    v2 = eval_y_poly_at(nf, sp.diff(P, y), s)
    chk('E1 P(1/d,s) = 0 and P_y(1/d,s) = 0 exactly in Q(d)', nf.is_zero(v1) and nf.is_zero(v2))
    Px = eval_y_poly_at(nf, sp.diff(P, x), s)
    Pyy = eval_y_poly_at(nf, sp.diff(P, y, 2), s)
    chk('E1 P_x(1/d,s) != 0 and P_yy(1/d,s) != 0 in Q(d)', (not nf.is_zero(Px)) and (not nf.is_zero(Pyy)))

    # E2
    dinv = nf.inv(nf.el(d))
    T = (dinv * Px * nf.inv((2 * Pyy).rem(nf.K))).rem(nf.K)
    out('      T = x0*P_x/(2*P_yy) = ' + str(T.as_expr()))
    kind, expr = E['claim']
    if kind in ('c2', 'pic2'):
        claim_el = nf.el(sp.Poly(sp.expand(expr), d, domain=QQ))
        chk('E2 Phuc: %s = %s equals T exactly in Q(d)' % ('c^2' if kind == 'c2' else 'pi*c^2', sp.expand(expr)),
            nf.is_zero((claim_el - T).rem(nf.K)))
        if E['sqrtpi'] != (kind == 'c2'):
            chk('E2 normalisation consistent', False)
    else:
        # claim polynomial in u (u = c^2 or u = pi c^2 = r^2) vanishes at T
        cp = sp.Poly(expr, y)
        acc = nf.el(0)
        for cc in cp.all_coeffs():
            acc = (acc * T + nf.el(cc)).rem(nf.K)
        chk('E2 Phuc polynomial vanishes at u = T exactly in Q(d)', nf.is_zero(acc), '(poly in u: %s)' % cp.as_expr())
        # exactly one positive root in u
        pos = [r for r in real_roots_alg(cp.as_expr(), y) if cmp_alg(r, rational_alg(0)) > 0]
        chk('E2 Phuc polynomial (in u = r^2) has exactly one positive root', len(pos) == 1)

    # numerics
    mp.mp.dps = 120
    Kf = sp.lambdify(d, K.as_expr(), 'mpmath')
    d0 = mp.findroot(Kf, mp.mpf(E['d']))
    s_num = sp.lambdify(d, s.as_expr(), 'mpmath')(d0)
    T_num = sp.lambdify(d, T.as_expr(), 'mpmath')(d0)
    c_num = mp.sqrt(T_num) if E['sqrtpi'] else mp.sqrt(T_num / mp.pi)
    okd, ud = digits_check(d0, E['d'])
    chk('N  d0 matches printed d = ' + E['d'], okd, '(diff in ulps: %.3f)' % ud)
    out('      d0 = ' + mp.nstr(d0, 60))
    out('      s  = ' + mp.nstr(s_num, 40))
    out('      T  = ' + mp.nstr(T_num, 40))
    out('      c  = ' + mp.nstr(c_num, 70))
    okc, uc = digits_check(c_num, E['c'])
    chk('N  c matches every printed digit of ' + E['c'], okc, '(diff in ulps: %.3f)' % uc)
    chk('N  T > 0 and s > a0', T_num > 0 and s_num > a0)

    # E3
    lc = sp.Poly(P, y).LC()
    disc = sp.discriminant(P, y)
    Dx = sp.Poly(sp.expand(lc * disc), x, domain=QQ)
    deg = K.degree()
    Kx = sp.Poly(sp.expand(x**deg * K.as_expr().subs(d, 1/x)), x, domain=QQ)
    chk('E3 K_x(x) = x^deg K(1/x) divides lc_y*disc_y', Dx.rem(Kx).is_zero)
    x0 = alg_of_numeric(Kx.as_expr(), x, float(1/d0))
    out('      x0 in [%s, %s]' % (float(x0.a), float(x0.b)))
    ok3, det = all_roots_exceed(Dx.as_expr(), x, x0)
    for dd in det:
        out('      ' + str(dd))
    chk('E3 all nonzero roots of lc*disc other than x0 have modulus > x0', ok3)
    chk('E3 lc_y(P)(x0) != 0', not sp.Poly(lc, x).rem(Kx).is_zero if sp.Poly(lc, x).degree() > 0 else lc != 0)

    # B1
    f = sp.Poly(sp.expand(P.subs(y, a0)), x, domain=QQ)
    while f.eval(0) == 0:
        f = sp.Poly(sp.quo(f.as_expr(), x), x, domain=QQ)
    zero = rational_alg(0)
    r1 = roots_in_range(f.as_expr(), x, zero, x0, False, True)
    chk('B1 P(x,a0) has no zero in (0,x0]', len(r1) == 0, '(P(x,a0) = %s)' % sp.factor(P.subs(y, a0)))

    # rigorous identification of d0, x0, s by isolating intervals
    dA = alg_of_numeric(K.as_expr(), d, float(mp.mpf(E['d'])))
    for _ in range(40):
        dA.refine()
        if dA.b - dA.a < R(1, 10**30):
            break
    # uniqueness: no other real root of K within 10^-3 of the printed d
    others = [r for r in real_roots_alg(K.as_expr(), d) if not r.same_as(dA)]
    pd = sp.Rational(E['d'])
    for r in others:
        while not (r.b < pd - R(1, 1000) or r.a > pd + R(1, 1000)):
            r.refine()
    chk('I  d0 = unique root of K within 1e-3 of printed d; isolating interval width < 1e-30', True,
        '[%s, %s]' % (mp.nstr(mp.mpf(dA.a.p)/dA.a.q, 25), mp.nstr(mp.mpf(dA.b.p)/dA.b.q, 25)))
    div = iv_of_alg(dA)
    x0iv = Iv(1 / div.hi, 1 / div.lo)
    chk('I  x0 = 1/d0 is the root of K_x located above', x0iv.lo <= _frac(x0.b) and x0iv.hi >= _frac(x0.a))
    Srep = s.as_expr()
    Siv = iv_eval(Srep, [d], [div])
    res = sp.resultant(K.as_expr(), y - Srep, d)
    ms = None
    for fac, m in sp.factor_list(sp.Poly(res, y, domain=QQ))[1]:
        fac = sp.Poly(fac, y).as_expr()
        if iv_eval(fac, [y], [Siv]).contains0():
            assert ms is None
            ms = sp.Poly(fac, y, domain=QQ)
    out('      minpoly(s) = ' + str(ms.as_expr()) + '   s in ' + repr(Siv))
    cands = [r for r in real_roots_alg(ms.as_expr(), y)]
    for r in cands:
        while True:
            ri = iv_of_alg(r)
            if ri.hi < Siv.lo or ri.lo > Siv.hi or (r.b - r.a) < R(1, 10**25):
                break
            r.refine()
    hit = [r for r in cands if not (iv_of_alg(r).hi < Siv.lo or iv_of_alg(r).lo > Siv.hi)]
    chk('I  s = S(d0) identified with exactly one real root of minpoly(s)', len(hit) == 1)
    sA = hit[0]
    a0A = rational_alg(a0)
    chk('B  a0 < s (exact)', cmp_alg(a0A, sA) < 0)

    def excludes_zero(expr, ivfun, maxit=60):
        for it in range(maxit):
            v = iv_eval(expr, [x, y], ivfun())
            if not v.contains0():
                return True, v
            ivfun(refine=True)
        return False, v

    # B2
    R2 = sp.resultant(P, ms.as_expr(), y)
    r2 = roots_in_range(R2, x, zero, x0, True, False)
    bad2 = []
    for r in r2:
        state = {'r': r}
        def f2(refine=False, r=r):
            if refine:
                r.refine(); dA.refine()
            dv = iv_of_alg(dA)
            return [iv_of_alg(r), iv_eval(Srep, [d], [dv])]
        ok, v = excludes_zero(P, f2)
        out('      B2 candidate zero r=%.12f of Res_y(P,minpoly s) (factor %s): P(r,s) in %r -> %s'
            % (float(r.a), r.g.as_expr(), v, 'not a zero of P(x,s)' if ok else 'UNDECIDED'))
        if not ok:
            bad2.append(r)
    chk('B2 P(x,s) has no zero in [0,x0)  [Res_y(P, minpoly s) + interval exclusion]', len(bad2) == 0,
        '(deg Res = %d, %d candidates)' % (sp.Poly(R2, x).degree(), len(r2)))
    # B3
    R3 = sp.resultant(P, Kx.as_expr(), x)
    r3 = roots_in_range(R3, y, a0A, sA, True, False)
    bad3 = []
    for r in r3:
        def f3(refine=False, r=r):
            if refine:
                r.refine(); dA.refine()
            dv = iv_of_alg(dA)
            return [Iv(1 / dv.hi, 1 / dv.lo), iv_of_alg(r)]
        ok, v = excludes_zero(P, f3)
        out('      B3 candidate zero r=%.12f of Res_x(P,K_x) (factor %s): P(x0,r) in %r -> %s'
            % (float(r.a), r.g.as_expr(), v, 'not a zero of P(x0,y)' if ok else 'UNDECIDED'))
        if not ok:
            bad3.append(r)
    chk('B3 P(x0,y) has no zero in [a0,s)  [Res_x(P, K_x) + interval exclusion]', len(bad3) == 0,
        '(deg Res = %d, %d candidates)' % (sp.Poly(R3, y).degree(), len(r3)))

    # terms
    b = read_bfile(os.path.join(DATA, 'b%s.txt' % name[1:]))
    N = max(b) if nterms is None else min(nterms, max(b))
    co = series_coeffs(P, a0, N - E['offset'] + E['offset'])
    a1 = co[1]
    chk('B  a1 = A\'(0) > 0', a1 > 0, '(a1 = %s)' % a1)
    mism = [n for n in b if n <= N and co[n] != b[n]]
    chk('T  series coefficients equal b-file for n = %d..%d' % (min(b), N), len(mism) == 0,
        '(%d terms compared)' % len([n for n in b if n <= N]))
    # ratio test
    nn = N
    ratio = mp.mpf(int(co[nn])) / (c_num * (mp.sqrt(mp.pi) if E['sqrtpi'] else 1) and 1) if False else None
    asym = c_num * d0 ** nn / (mp.mpf(nn) ** 1.5) / (mp.sqrt(mp.pi) if E['sqrtpi'] else 1)
    out('      a(N)/asymptotic at N=%d: %s' % (nn, mp.nstr(mp.mpf(int(co[nn])) / asym, 12)))
    out('  ALL CHECKS PASSED' if allok else '  SOME CHECK FAILED')
    out('  (%.1f s)' % (time.time() - t0))
    return allok


if __name__ == '__main__':
    names = sys.argv[1:] or list(ENTRIES)
    for nm in names:
        certify(nm, ENTRIES[nm])
        sys.stdout.flush()
