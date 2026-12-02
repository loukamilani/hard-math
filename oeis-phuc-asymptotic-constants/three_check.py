# Independent checks for A246455, A187925 and A075514 (Phuc's c-conjectures).
import sys
import sympy as sp
from math import comb
from fractions import Fraction as Fr
from mpmath import mp, mpf, sqrt, pi, nstr, hyp2f1, polyroots
mp.dps = 60
DL = sys.argv[1] if len(sys.argv) > 1 else '.'
X, z, k_, d = sp.symbols('X z k d')

def bfile(name):
    b = {}
    for line in open(f'{DL}/b{name[1:]}.txt'):
        p = line.split()
        if len(p) == 2 and p[0].isdigit(): b[int(p[0])] = int(p[1])
    return b

def in_field(minpoly, var, expr):
    # reduce a rational function of var modulo the (irreducible) minimal polynomial
    M = sp.Poly(minpoly, var); assert M.is_irreducible
    n_, m_ = sp.fraction(sp.together(sp.expand(expr)))
    return (sp.Poly(n_, var) * sp.Poly(sp.invert(sp.Poly(m_, var), M), var)).rem(M)

# ---------- A246455 ----------
N = 120
# defining g.f.: sum_n x^n/(1-2x)^(2n+1) * S_n(x) * S_n(2x), S_n(t) = sum_k C(n,k)^2 t^k  (exact series)
def mul(a, b):
    r = [0] * (N + 1)
    for i, ai in enumerate(a):
        if ai:
            for j in range(N + 1 - i): r[i + j] += ai * b[j]
    return r
inv12 = [2**i for i in range(N + 1)]              # 1/(1-2x)
A = [0] * (N + 1)
pw = inv12[:]                                     # (1-2x)^-(2n+1), start n = 0
for n in range(N + 1):
    Sx = [comb(n, k)**2 if k <= n else 0 for k in range(N + 1)]
    S2 = [comb(n, k)**2 * 2**k if k <= n else 0 for k in range(N + 1)]
    term = mul(mul(Sx, S2), pw)
    for i in range(N + 1 - n): A[i + n] += term[i]
    pw = mul(mul(pw, inv12), inv12)
b = bfile('A246455')
print('A246455: defining g.f. = b-file for n <=', max(i for i in b if i <= N), ':', all(A[i] == b[i] for i in b if i <= N))
# closed form q^(-1/2) 2F1(1/4,3/4;1;128x^4/q^2) = sum_m C(4m,2m) C(2m,m) 2^m x^(4m) q^(-2m-1/2)
q = 1 - 6*X - X**2 - 6*X**3 + X**4
cf = sum(comb(4*m, 2*m) * comb(2*m, m) * 2**m * X**(4*m) * q**(-2*m - sp.Rational(1, 2)) for m in range(N // 4 + 1))
ser = sp.series(cf, X, 0, 41).removeO()
print('A246455: closed form = defining g.f. through x^40:', all(sp.Poly(ser, X).coeff_monomial(X**i) == A[i] for i in range(41)))
# also numerically at x = 0.05 against the hypergeometric form
xv = mpf('0.05'); qv = 1 - 6*xv - xv**2 - 6*xv**3 + xv**4
val = qv**-0.5 * hyp2f1(0.25, 0.75, 1, 128*xv**4/qv**2)
print('A246455: closed form at x=0.05 minus partial sum of series:', nstr(val - sum(mpf(A[i]) * xv**i for i in range(N + 1)), 5))
dval = max(r.real for r in polyroots([1, -10, 19, -10, 1]) if abs(r.imag) < 1e-30)
c = dval / (2**mpf(2.25) * pi)
print('A246455: c = d/(2^(9/4) pi) =', nstr(c, 40), '; Phuc sqrt(d^3-5d^2+d)/(8 pi) =', nstr(sqrt(dval**3 - 5*dval**2 + dval)/(8*pi), 40))
print('   printed: 0.51515814369432019442929480754730417101213524575391074352368')
print('   d^2-(5+2sqrt2)d+1 =', nstr(dval**2 - (5 + 2*sqrt(2))*dval + 1, 5))

# ---------- A187925 ----------
zeta = sp.symbols('zeta')
phi = 1 + zeta + zeta**2 + zeta**3 + zeta**4
mz = 3*zeta**4 + 2*zeta**3 + zeta**2 - 1
dd = in_field(mz, zeta, phi / zeta)
K = 27*d**4 - 94*d**3 - 15*d**2 - 50*d - 125
print('A187925: zeta*phi\'(zeta) = phi(zeta) is equivalent to 3z^4+2z^3+z^2-1 = 0:', sp.expand(zeta*sp.diff(phi, zeta) - phi - mz) == 0)
print('A187925: K(phi(zeta)/zeta) = 0 in Q(zeta):', in_field(mz, zeta, K.subs(d, dd.as_expr())).is_zero)
T = in_field(mz, zeta, phi / (2 * zeta**2 * sp.diff(phi, zeta, 2)))
claim = in_field(mz, zeta, ((3834*d**3 - 2413*d**2 - 3975*d + 66075) / 635800).subs(d, dd.as_expr()))
print('A187925: pi*c^2 = phi/(2 zeta^2 phi\'\') equals Phuc\'s expression in Q(zeta):', (T - claim).is_zero)
zr = [r.real for r in polyroots([3, 2, 1, 0, -1]) if abs(r.imag) < 1e-40 and r.real > 0][0]
ph = lambda t: 1 + t + t**2 + t**3 + t**4
phpp = lambda t: 2 + 6*t + 12*t**2
cA = sqrt(ph(zr) / (2 * zr**2 * phpp(zr)) / pi)
print('A187925: c =', nstr(cA, 40), ' printed 0.3404440985692437948910444085315314358395; d =', nstr(ph(zr)/zr, 30))
# terms: [x^n] phi^n and ratio at n = 2000
def coef(n):
    return sum((-1)**i * comb(n, i) * comb(2*n - 5*i - 1, n - 5*i) for i in range(n // 5 + 1)) if n else 1
b = bfile('A187925')
print('A187925: Kruchinin sum = b-file for n <= 200:', all(coef(i) == b[i] for i in b if i <= 200))
for n in (500, 2000):
    print(f'   n={n}: a(n)/(c d^n/sqrt(n)) = {nstr(mpf(coef(n)) / (cA * (ph(zr)/zr)**n / sqrt(n)), 12)}')

# ---------- A075514 ----------
kap = sp.symbols('kappa')
mk = 2*kap**4 + 2*kap**3 - 2*kap - 1
print('A075514: g\'(kappa) = 0 i.e. (1-k)(1+k)^3 = k^4 is 2k^4+2k^3-2k-1 = 0:', sp.expand((1 - kap)*(1 + kap)**3 - kap**4 + mk) == 0)
dk = in_field(mk, kap, (1 + kap)**6 / kap**4)
K = 4*d**4 - 284*d**3 - 112*d**2 - 16*d + 1
print('A075514: K((1+k)^6/k^4) = 0 in Q(kappa):', in_field(mk, kap, K.subs(d, dk.as_expr())).is_zero)
gam = 1/(1 - kap) - 3/(1 + kap) + 4/kap
T = in_field(mk, kap, (1 + kap)**3 / (8 * kap**8 * (1 - kap) * gam))
claim = in_field(mk, kap, ((1288*d**3 - 90921*d**2 - 64619*d - 10453) / 421572).subs(d, dk.as_expr()))
print('A075514: pi^3 c^2 = (1+k)^3/(8 k^8 (1-k) gamma) equals Phuc\'s expression in Q(kappa):', (T - claim).is_zero)
kr = [r.real for r in polyroots([2, 2, 0, -2, -1]) if abs(r.imag) < 1e-40 and 0 < r.real < 1][0]
gv = 1/(1 - kr) - 3/(1 + kr) + 4/kr
cB = sqrt((1 + kr)**3 / (8 * kr**8 * (1 - kr) * gv) / pi**3); dB = (1 + kr)**6 / kr**4
print('A075514: kappa =', nstr(kr, 20), ' d =', nstr(dB, 25), ' c =', nstr(cB, 35), ' printed 0.2216473197208166381284001749414')
def a075514(n):
    return 1 if n == 0 else sum(comb(n, k) * comb(n + k, k + 1)**2 * comb(n + k, k) for k in range(n + 1))
b = bfile('A075514')
print('A075514: definition = b-file:', all(a075514(i) == b[i] for i in b))
for n in (400, 1600):
    print(f'   n={n}: a(n)/(c d^n n^-3/2) = {nstr(mpf(a075514(n)) / (cB * dB**n * mpf(n)**-1.5), 12)}')
