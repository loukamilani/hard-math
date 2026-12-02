#!/usr/bin/env python3
"""Verification of the proofs of two OEIS conjectures.

  Part 1: A259557 (conjecture of Peter Bala, Nov 27 2026).
  Part 2: A336023 (conjecture of Le Duy Phuc, Nov 28 2026).

Part 1 uses exact rational arithmetic only. Part 2 uses exact integers and
fractions for the algebraic facts and mpmath (at least 80 significant digits)
for the transcendental ones.

Requirements: Python 3.8+, mpmath. Optional argument: path to the OEIS b-file
b336023.txt; if given, the recurrence is also compared with it.
Usage:  python3 verify.py [b336023.txt]
"""
import sys
import time
from fractions import Fraction
from math import comb, factorial

import mpmath
from mpmath import mp, mpf, mpc, sqrt, quad, inf, ellipk, jtheta, pi, cbrt

T0 = time.time()


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)
    print("  ok:", msg)


# ---------------------------------------------------------------------------
# Part 1.  A259557
# ---------------------------------------------------------------------------
print("PART 1: A259557, a(n) = binomial(4n-1, 2n)")

NMAX = 200
H = [Fraction(0)]
for i in range(1, 2 * NMAX + 2):
    H.append(H[-1] + Fraction(1, i))

# (a) Bala's conjectured formula, exactly.
NB = 100
for n in range(1, NB + 1):
    s = sum(comb(2 * n, n + j) ** 2 * j * (H[n + j] - H[n - j])
            for j in range(-n, n + 1))
    assert s == comb(4 * n - 1, 2 * n), n
check(True, f"Bala's sum equals binomial(4n-1,2n) for n = 1..{NB}")

DATA_259557 = [1, 3, 35, 462, 6435, 92378, 1352078, 20058300, 300540195,
               4537567650, 68923264410, 1052049481860, 16123801841550,
               247959266474052, 3824345300380220, 59132290782430712,
               916312070471295267, 14226520737620288370,
               221256270138418389602, 3446310324346630677300,
               53753604366668088230810]
check(all(comb(4 * n - 1, 2 * n) == v for n, v in enumerate(DATA_259557) if n)
      and DATA_259557[0] == 1,
      f"binomial(4n-1,2n) reproduces all {len(DATA_259557)} DATA terms")

# (b) The general identity S(N) = binomial(2N-1, N).
for N in range(1, NMAX + 1):
    s = sum(comb(N, k) ** 2 * (2 * k - N) * H[k] for k in range(N + 1))
    assert s == comb(2 * N - 1, N), N
check(True, f"sum_k C(N,k)^2 (2k-N) H(k) = C(2N-1,N) for N = 1..{NMAX}")


# (c) Steps 1-2 of the proof, as exact polynomial identities in M.
def pmul(p, q):
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def padd(p, q, cp=1, cq=1):
    n = max(len(p), len(q))
    p = p + [Fraction(0)] * (n - len(p))
    q = q + [Fraction(0)] * (n - len(q))
    return [cp * a + cq * b for a, b in zip(p, q)]


def binom_poly(shift, k):
    """Coefficients (in M) of binomial(M + shift, k) = prod_{i<k} (M+shift-i)/k!."""
    p = [Fraction(1)]
    for i in range(k):
        p = pmul(p, [Fraction(shift - i), Fraction(1)])
    return [c / factorial(k) for c in p]


def peval(p, x):
    return sum(c * x ** i for i, c in enumerate(p))


def pder(p):
    return [i * c for i, c in enumerate(p)][1:]


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


NP = 30
for N in range(1, NP + 1):
    lhs = [Fraction(0)]
    for k in range(N + 1):
        lhs = padd(lhs, binom_poly(0, k), 1, comb(N, k) * (2 * k - N))
    rhs = padd(binom_poly(N - 1, N), binom_poly(N, N), 2 * N, -N)
    assert trim(lhs) == trim(rhs), N            # G(M) identity, as polynomials
    for M in range(0, 12):                     # and at integers M >= 0
        assert peval(lhs, M) == sum(comb(N, k) * comb(M, k) * (2 * k - N)
                                    for k in range(N + 1))
    # derivative formula d/dM C(M,k) at M = N (k <= N)
    for k in range(N + 1):
        assert peval(pder(binom_poly(0, k)), N) == comb(N, k) * (H[N] - H[N - k])
    dl = peval(pder(lhs), N)
    assert dl == comb(2 * N - 1, N)
    dr1 = 2 * N * comb(2 * N - 1, N) * (H[2 * N - 1] - H[N - 1])
    dr2 = N * comb(2 * N, N) * (H[2 * N] - H[N])
    assert dl == dr1 - dr2
check(True, f"G(M) = 2N C(N+M-1,N) - N C(N+M,N) as polynomials in M, the "
      f"derivative formula, and G'(N) = C(2N-1,N), for N = 1..{NP}")

# ---------------------------------------------------------------------------
# Part 2.  A336023
# ---------------------------------------------------------------------------
print("\nPART 2: A336023, a(0..2) = 1, a(n) = (1/2) sum C(n-2,k) a(k) a(n-k-2)")

NA = 500
a = [1, 1, 1]
for n in range(3, NA + 1):
    s = sum(comb(n - 2, k) * a[k] * a[n - 2 - k] for k in range(n - 1))
    assert s % 2 == 0
    a.append(s // 2)

DATA_336023 = [1, 1, 1, 1, 2, 4, 9, 24, 73, 241, 881, 3526, 15252, 70989,
               354454, 1887349, 10674773, 63936181, 404240736, 2690174976,
               18798077227, 137612318374, 1053181689299, 8410678868749,
               69966341141373, 605313810207096, 5438284743262816,
               50668461879077851]
check(a[:len(DATA_336023)] == DATA_336023,
      f"recurrence reproduces all {len(DATA_336023)} DATA terms")
if len(sys.argv) > 1:
    bf = {}
    for line in open(sys.argv[1]):
        parts = line.split()
        if len(parts) == 2 and not line.startswith('#'):
            bf[int(parts[0])] = int(parts[1])
    check(all(a[n] == v for n, v in bf.items() if n <= NA) and len(bf) > 0,
          f"recurrence reproduces the b-file ({len(bf)} terms)")


def egf_mul(x, y, L):
    return [sum(comb(n, k) * x[k] * y[n - k] for k in range(n + 1))
            for n in range(L)]


L = 80
A2 = egf_mul(a, a, L)
check(all(a[m + 2] == Fraction((1 if m == 0 else 0) + A2[m], 2) for m in range(L)),
      f"EGF satisfies A'' = (1 + A^2)/2 (coefficients m = 0..{L-1}), A(0) = A'(0) = 1")
Ad = a[1:L + 2]
lhs = egf_mul(Ad, Ad, L)
A3 = egf_mul(A2, a, L)
check(all(lhs[n] == Fraction(A3[n], 3) + a[n] - (Fraction(1, 3) if n == 0 else 0)
          for n in range(L)),
      f"first integral A'^2 = A^3/3 + A - 1/3 (coefficients 0..{L-1})")

# Exact algebraic facts about f(t) = 4t^3 - g2 t - g3, g2 = -1/12, g3 = 1/432.
g2q, g3q = Fraction(-1, 12), Fraction(1, 432)


def fq(t):
    return 4 * t ** 3 - g2q * t - g3q


check(g2q ** 3 - 27 * g3q ** 2 == Fraction(-5, 6912), "g2^3 - 27 g3^2 = -5/6912 < 0")
check(fq(Fraction(0)) < 0 < fq(Fraction(1, 12)),
      "f(0) < 0 < f(1/12), so the real root e1 of f lies in (0, 1/12)")
check(fq(Fraction(1, 12)) == Fraction(1, 144), "f(1/12) = 1/144, so P'(rho) = -1/12")
t = Fraction(1, 12)
psi3 = 3 * t ** 4 - Fraction(3, 2) * g2q * t ** 2 - 3 * g3q * t - g2q ** 2 / 16
check(psi3 == 0, "3-division polynomial 3t^4 - (3/2)g2 t^2 - 3g3 t - g2^2/16 "
      "vanishes at t = 1/12")
# psi3 comes from P(2z) = P(z):  (P'')^2 - 12 P P'^2 = -4 psi3(P)
x = Fraction(7, 5)
check((6 * x ** 2 - g2q / 2) ** 2 - 12 * x * fq(x) ==
      -4 * (3 * x ** 4 - Fraction(3, 2) * g2q * x ** 2 - 3 * g3q * x - g2q ** 2 / 16),
      "(6P^2 - g2/2)^2 - 12 P (4P^3 - g2 P - g3) = -4 psi3(P) (spot value)")

# Transcendental facts with mpmath.
mp.dps = 90
g2, g3 = mpf(-1) / 12, mpf(1) / 432


def f(t):
    return 4 * t ** 3 - g2 * t - g3


phi = (1 + sqrt(5)) / 2
u = cbrt(phi) - 1 / cbrt(phi)          # real root of u^3 + 3u - 1
e1 = u / 12
check(abs(f(e1)) < mpf(10) ** -85, f"e1 = u/12 = {mpmath.nstr(e1, 20)} is the real root of f")

# f(e1 + v) = v*g(v), -f(e1 - v) = v*h(v); substituting v = s^2 removes the
# endpoint singularity:  T/2 = int_0^oo 2 ds/sqrt(g(s^2)),  Y = int_0^oo 2 ds/sqrt(h(s^2)).
def g_(v):
    return 4 * v ** 2 + 12 * e1 * v + 12 * e1 ** 2 + mpf(1) / 12


def h_(v):
    return 4 * v ** 2 - 12 * e1 * v + 12 * e1 ** 2 + mpf(1) / 12


Thalf = quad(lambda s: 2 / sqrt(g_(s * s)), [0, 1, 4, inf])
Y = quad(lambda s: 2 / sqrt(h_(s * s)), [0, 1, 4, inf])
# rho = int_{1/12}^oo dt/sqrt(f(t)); with t = 1/x^2 this is int_0^sqrt(12) 2 dx/(x^3 sqrt(f(1/x^2))).
rho_int = quad(lambda x: 2 / (x ** 3 * sqrt(f(1 / x ** 2))), [0, 1, sqrt(12)])
T = 2 * Thalf
print(f"  T/2 = int_e1^oo dt/sqrt(f)       = {mpmath.nstr(Thalf, 40)}")
print(f"  Y   = int_-oo^e1 dt/sqrt(-f)     = {mpmath.nstr(Y, 40)}")
print(f"  rho = int_1/12^oo dt/sqrt(f)     = {mpmath.nstr(rho_int, 40)}")
check(abs(rho_int - T / 3) < mpf(10) ** -80, "int_{1/12}^oo dt/sqrt(f) = T/3, i.e. P(T/3) = 1/12")
check(Y > Thalf and Y > T / (2 * sqrt(3)),
      f"Y > T/2 > T/(2 sqrt 3)  (Y/(T/2) = {mpmath.nstr(Y / Thalf, 12)})")

Hh = sqrt(3 * e1 ** 2 - g2 / 4)
m = mpf(1) / 2 - 3 * e1 / (4 * Hh)
check(abs(ellipk(m) / sqrt(Hh) - Thalf) < mpf(10) ** -80 and
      abs(ellipk(1 - m) / sqrt(Hh) - Y) < mpf(10) ** -80,
      f"A&S 18.9 formulas: T/2 = K(m)/sqrt(H), Y = K(1-m)/sqrt(H), m = {mpmath.nstr(m, 15)}")
d = 3 / T
d_phuc = mpf(3) ** (mpf(3) / 4) * (u ** 2 + 1) ** (mpf(1) / 4) / (4 * ellipk(
    mpf(1) / 2 - sqrt(3) * u / (4 * sqrt(u ** 2 + 1))))
check(abs(d - d_phuc) < mpf(10) ** -80, "Le Duy Phuc's closed form for d equals 3/T")

d_entry = "0.3327497845052484431663758951399704951054382840130942017786917698589406"
c_entry = "1.32866902905947132298206039595972284396998740457110699720662454969901375"
dd = mpmath.nstr(d, 75, strip_zeros=False)
cc = mpmath.nstr(12 * d ** 2, 76, strip_zeros=False)
print("  d = 3/T  =", dd)
print("  12 d^2   =", cc)
check(dd.startswith(d_entry[:-1]) and abs(d - mpf(d_entry)) < mpf(10) ** -69,
      f"3/T agrees with all {len(d_entry) - 2} printed digits of d")
check(abs(12 * d ** 2 - mpf(c_entry)) < mpf(10) ** -70,
      f"12 d^2 agrees with all {len(c_entry) - 2} printed digits of c")

# Independent construction of P for the lattice L = Z T + Z w, w = T/2 + iY,
# by the theta-function formula (DLMF 23.6.5 with 2*omega1 = T, tau = w/T).
w = mpc(Thalf, Y)
tau = w / T
q = mpmath.exp(1j * pi * tau)
om1 = T / 2
th2, th3 = jtheta(2, 0, q), jtheta(3, 0, q)


def wp(z):
    v = pi * z / (2 * om1)
    return ((pi * th2 * th3 * jtheta(4, v, q) / (2 * om1 * jtheta(1, v, q))) ** 2
            - pi ** 2 / (12 * om1 ** 2) * (th2 ** 4 + th3 ** 4))


def wpd(z):
    return mpmath.diff(wp, z)


errs = []
for z in [mpc('0.37', '0.21'), mpc('1.9', '-0.8'), mpc('3.3', '1.4')]:
    errs.append(abs(wpd(z) ** 2 - (4 * wp(z) ** 3 - g2 * wp(z) - g3)))
check(max(errs) < mpf(10) ** -60,
      "P built from the lattice Z T + Z(T/2 + iY) satisfies P'^2 = 4P^3 + P/12 - 1/432")
check(abs(wp(mpf('1e-12')) - mpf('1e24')) < mpf(10) ** -20, "P(z) = z^-2 + O(z^2) near 0")
check(abs(wp(T / 3) - mpf(1) / 12) < mpf(10) ** -70 and abs(wpd(T / 3) + mpf(1) / 12) < mpf(10) ** -60,
      "P(T/3) = 1/12 and P'(T/3) = -1/12")

# Closed form A(x) = 12 P(T/3 - x), compared with the partial sums of the EGF.
fac = [1]
for n in range(1, NA + 1):
    fac.append(fac[-1] * n)
errs = []
for xv in [mpf('0.5'), mpf('-1.5'), mpf('2.2'), mpc('1.2', '1.7'), mpc('-2.0', '-1.1')]:
    ser = mpmath.fsum(mpf(a[n]) / fac[n] * xv ** n for n in range(NA + 1))
    errs.append(abs(ser - 12 * wp(T / 3 - xv)) / abs(ser))
# (the truncation error of the partial sum is about 500*(|x|/rho)^500 < 1e-55)
check(max(errs) < mpf(10) ** -50,
      f"sum a(n) x^n/n! = 12 P(T/3 - x) at five test points (max rel. err {mpmath.nstr(max(errs), 3)})")

# The two e.g.f. formulas already in the entry are this same function:
# Kotesovec (2020): 12^(1/3) P((x+c)/12^(1/3); -12^(1/3), 1/3) = 12 P(x+c; -1/12, 1/432), c = 2T/3;
# Mangaldan (2020): 1 + 72 (P(x) - P'(x))/(1 - 12 P(x))^2.
c_kot = "6.010522299732561104963296256980218197216667207108031458739075310344"
check(abs(2 * T / 3 - mpf(c_kot)) < mpf(10) ** -65,
      "Kotesovec's constant c = 6.0105... in the e.g.f. formula equals 2T/3 (all printed digits)")
xv = mpc('0.7', '0.3')
check(abs(1 + 72 * (wp(xv) - wpd(xv)) / (1 - 12 * wp(xv)) ** 2 - 12 * wp(T / 3 - xv)) < mpf(10) ** -55,
      "Mangaldan's expression 1 + 72(P - P')/(1 - 12P)^2 equals 12 P(T/3 - x) (test point)")

# Lattice geometry: the poles of A are T/3 - (sT/2 + i t Y), s = t (mod 2).
rho = T / 3
poles = []
for s_ in range(-8, 9):
    for t_ in range(-8, 9):
        if (s_ - t_) % 2 == 0:
            poles.append(mpc(rho - s_ * T / 2, -t_ * Y))
poles.sort(key=abs)
check(abs(poles[0] - rho) < mpf(10) ** -80 and abs(poles[1]) > rho,
      "x = T/3 is the unique pole of smallest modulus")
R2 = abs(poles[1])
print(f"  rho = T/3 = {mpmath.nstr(rho, 20)},  next poles -T/6 -+ iY of modulus "
      f"R2 = {mpmath.nstr(R2, 20)},  rho/R2 = {mpmath.nstr(rho / R2, 10)}")
check(abs(abs(poles[1]) - abs(poles[2])) < mpf(10) ** -80 and abs(poles[3]) > R2 + 0.5
      and abs(abs(poles[1]) - sqrt(T ** 2 / 36 + Y ** 2)) < mpf(10) ** -80,
      "second ring: exactly two conjugate poles of modulus sqrt(T^2/36 + Y^2)")
x3 = poles[3]
print(f"  third ring: pole {mpmath.nstr(x3, 12)} of modulus {mpmath.nstr(abs(x3), 15)} (= 2T/3)")

# Asymptotics: a(n)/n! = 12(n+1) rho^(-n-2) + (contributions of further poles).
# (T and Y are recomputed at 260 digits from the A&S formulas checked above.)
mp.dps = 260
phi = (1 + sqrt(5)) / 2
u = cbrt(phi) - 1 / cbrt(phi)
e1 = u / 12
Hh = sqrt(3 * e1 ** 2 + mpf(1) / 48)
m = mpf(1) / 2 - 3 * e1 / (4 * Hh)
T, Y = 2 * ellipk(m) / sqrt(Hh), ellipk(1 - m) / sqrt(Hh)
rho = T / 3
poles = [rho, mpc(-T / 6, -Y), mpc(-T / 6, Y), -2 * T / 3]
x3 = poles[3]
print("  n    a(n)/main - 1     after 2nd ring    after 3rd ring    (rho/R2)^n")
for n in [10, 20, 50, 100, 200, 300, 400, 500]:
    an = mpf(a[n]) / fac[n]
    main = 12 * (n + 1) * rho ** (-n - 2)
    ring2 = sum(12 * (n + 1) * p ** (-n - 2) for p in poles[1:3]).real
    ring3 = 12 * (n + 1) * x3 ** (-n - 2)
    print(f"  {n:<4d} {mpmath.nstr(an / main - 1, 5):>16s}  "
          f"{mpmath.nstr((an - ring2) / main - 1, 5):>16s}  "
          f"{mpmath.nstr((an - ring2 - ring3.real) / main - 1, 5):>16s}  "
          f"{mpmath.nstr((rho / R2) ** n, 5):>12s}")
mp.dps = 90
print(f"\nAll checks passed in {time.time() - T0:.1f} s "
      f"(Python {sys.version.split()[0]}, mpmath {mpmath.__version__}).")
