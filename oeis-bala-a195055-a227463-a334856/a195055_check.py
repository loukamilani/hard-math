# Independent check of Bala's conjecture in A195055:
#   pi^2/3 = c(k) - m*m!*Sum_{n>=1} S(n)/P(n),  m = 2k+1,
#   S(n) = Sum_{i=0..m} (n+i)^-2,  P(n) = n(n+1)...(n+m),
#   c(k) = 4*Sum_{i=0..k} (2i+1)^-2.
# (1) Exact: partial fractions of S/P, summed with zeta(2), zeta(3) and harmonic numbers.
# (2) Numerical: direct summation to 60 digits.
# (3) The finite-sum lemmas used in the general proof, in exact rationals.
from fractions import Fraction as Fr
from math import comb, factorial
from mpmath import mp, mpf, nsum, inf, pi
mp.dps = 60

def H(n, r=1): return sum((Fr(1, i**r) for i in range(1, n + 1)), Fr(0))

def exact(k):
    m = 2*k + 1
    # S(n)/P(n) = Sum_i [ 1/((n+i)^3 Q_i(n)) + Sum_{j!=i} 1/((n+i)^2 (n+j) Q_ij) ] ... do it by
    # expanding around each pole n = -i: S/P = sum over poles of A_i/(n+i)^3 + B_i/(n+i)^2 + C_i/(n+i).
    # Compute Laurent coefficients exactly with rational arithmetic.
    z2 = Fr(0); z3 = Fr(0); rat = Fr(0); sumC = Fr(0)
    for i in range(m + 1):
        # at n = -i + e: P = e * prod_{j!=i} (j - i + e);  S = 1/e^2 + sum_{j!=i} 1/(j-i+e)^2
        # g(e) = 1/prod_{j!=i}(j-i+e) = g0 + g1 e + g2 e^2 + ...
        others = [j - i for j in range(m + 1) if j != i]
        g0 = Fr(1)
        for a in others: g0 /= a
        s1 = sum(Fr(1, a) for a in others)             # sum 1/a
        s2 = sum(Fr(1, a*a) for a in others)
        g1 = -g0 * s1
        g2 = g0 * (s1*s1 + s2) / 2
        # S(e) = 1/e^2 + T0 + O(e),  T0 = sum 1/a^2
        T0 = s2
        # S/P = (1/e) * g(e) * S(e) = g0/e^3 + g1/e^2 + (g2 + g0*T0)/e + ...
        A_, B_, C_ = g0, g1, g2 + g0*T0
        # Sum_{n>=1} 1/(n+i)^r = zeta(r) - H_i^(r)
        z3 += A_; rat -= A_ * H(i, 3)
        z2 += B_; rat -= B_ * H(i, 2)
        sumC += C_; rat -= C_ * H(i, 1)    # simple poles: Sum_n sum_i C_i/(n+i) = -Sum_i C_i H_i if Sum C_i = 0
    assert sumC == 0
    return z2, z3, rat   # Sum S/P = z2*zeta(2) + z3*zeta(3) + rat

ok = True
for k in range(0, 11):
    m = 2*k + 1
    z2, z3, rat = exact(k)
    c = 4 * sum(Fr(1, (2*i + 1)**2) for i in range(k + 1))
    M = m * factorial(m)
    # claim: M*(z2*zeta2 + z3*zeta3 + rat) = c - 2*zeta2
    good = (z3 == 0) and (M * z2 == -2) and (M * rat == c)
    num = M * nsum(lambda n: sum(1/(n+i)**2 for i in range(m+1)) / mp.fprod([n+i for i in range(m+1)]), [1, inf])
    err = abs(pi**2/3 - (mpf(c.numerator)/c.denominator - num))
    print(f'k={k}: exact identity {"HOLDS" if good else "FAILS"};  c(k) = {c};  numerical error {mp.nstr(err, 3)}')
    ok &= good and err < mpf(10)**-40   # numerical sanity check only; the exact test is "good"
listed = [Fr(4), Fr(40, 9), Fr(1036, 225), Fr(51664, 11025), Fr(469876, 99225), Fr(57251896, 12006225)]
assert all(4 * sum(Fr(1, (2*i + 1)**2) for i in range(k + 1)) == listed[k] for k in range(6))
print('the six listed values of c(k) agree with 4*Sum 1/(2i+1)^2')
# lemmas of the general proof
for n in range(1, 151):
    a = sum((-1)**(j-1) * comb(n, j) * Fr(1, j) for j in range(1, n+1)) == H(n)
    b = sum((-1)**(j-1) * comb(n, j) * H(j) for j in range(1, n+1)) == Fr(1, n)
    LA = sum((-1)**(j-1) * comb(n, j) * H(j) / j for j in range(1, n+1)) == H(n, 2)
    LB = sum((-1)**(i-1) * comb(n, i) * H(n-i) / i for i in range(1, n+1)) == H(n)**2 - H(n, 2) + H(n // 2, 2)
    if not (a and b and LA and LB): ok = False; print('lemma failure at n =', n)
print('lemmas (a), (b), A, B hold for n = 1..150')
print('ALL OK' if ok else 'FAILURE')
