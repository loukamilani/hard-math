# Check the partial-fraction coefficients used in Step 2 of the A195055 proof (m odd),
# and identity (1) of Step 1, numerically.
import sympy as sp
from mpmath import mp, nsum, inf, mpf, factorial as mfac
n = sp.symbols('n')
for m in (1, 3, 5, 7, 9, 11):
    f = 1/(n**2 * sp.prod([n + i for i in range(1, m)]) * (n + m)**2)
    pf = sp.apart(f, n)
    terms = sp.Add.make_args(pf)
    coef = {}
    for t in terms:
        num, den = sp.fraction(sp.together(t))
        coef[sp.srepr(den)] = (t, num, den)
    alpha = sp.Rational(1, sp.factorial(m - 1) * m**2)
    Hm = sp.harmonic(m)
    beta = {j: (-1)**(j - 1) * sp.binomial(m, j) / (sp.factorial(m) * j * (m - j)) for j in range(1, m)}
    beta[m] = alpha * (Hm + sp.Rational(1, m)); beta[0] = -beta[m]
    claimed = alpha/n**2 + alpha/(n + m)**2 + sum(beta[j]/(n + j) for j in range(m + 1))
    print('m =', m, ' partial fractions as claimed:', sp.simplify(claimed - f) == 0)
mp.dps = 40
for m in range(1, 9):
    S = lambda k: sum(1/mpf(k + i)**2 for i in range(m + 1))
    P = lambda k: mp.fprod([k + i for i in range(m + 1)])
    f = lambda k: 1/(k**2 * mp.fprod([k + i for i in range(1, m)]) * (k + m)**2)
    lhs = m * mfac(m) * nsum(lambda k: S(k)/P(k), [1, inf])
    rhs = sum(1/mpf(i)**2 for i in range(1, m + 1)) - m * mfac(m) * nsum(f, [1, inf])
    print('m =', m, ' identity (1) error:', mp.nstr(abs(lhs - rhs), 3))
