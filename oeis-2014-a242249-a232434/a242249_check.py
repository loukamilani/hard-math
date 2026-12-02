# Independent check for A242249: d(k) = 1/rho_k where A_k = x*exp(sum_{i>=1} k A_k(x^i)/i).
# Proof gives: k*A(rho) = 1 and d(k) = k*e^(1 + C(rho)), C(rho) = sum_{i>=2} k A(rho^i)/i.
from mpmath import mp, mpf, e, exp, nstr, findroot
mp.dps = 40
def column(k, N):
    # Euler transform: A = x * prod_n (1 - x^n)^(-k a_n); integer coefficients a_0..a_N
    a = [0, 1] + [0] * (N - 1)
    # use the standard recurrence: if A = x*B, B = exp(sum k A(x^i)/i), then n b_n = sum_{j=1..n} c_j b_{n-j},
    # with c_j = sum_{d | j} d * k * a_d
    b = [1] + [0] * N
    c = [0] * (N + 1)
    for n in range(1, N + 1):
        # a_n = b_{n-1} is known once b_{n-1} is computed
        a[n] = b[n - 1]
        for j in range(n, N + 1, n): c[j] += n * k * a[n]
        b[n] = sum(c[j] * b[n - j] for j in range(1, n + 1)) // n
    return a
def Aval(a, y):
    return sum(mpf(c) * y**i for i, c in enumerate(a))
printed = {1: '2.9557652856519949747148175', 2: '5.6465426162329497128927135', 3: '8.3560268792959953682760695',
           5: '13.7856511100846851989303249', 10: '27.3718979186642404090999595', 100: '272.0126359583480733207362718'}
for k in (1, 2, 3, 5, 10, 100):
    N = 220 if k < 10 else 120
    a = column(k, N)
    if k <= 7:
        table = {1: [0, 1, 1, 2, 4, 9, 20], 2: [0, 1, 2, 7, 26, 107, 458], 3: [0, 1, 3, 15, 82, 495, 3144], 5: [0, 1, 5, 40, 360, 3570, 37476]}
        if k in table: assert a[:7] == table[k], (k, a[:7])
    C = lambda r: sum(k * Aval(a, r**i) / i for i in range(2, 80))
    rho = findroot(lambda r: k * r * exp(1 + C(r)) - 1, (mpf('0.7') / (k * e), 1 / (k * e)), solver='illinois')
    d = 1 / rho
    Cr = C(rho)
    ok_digits = abs(d - mpf(printed[k])) < mpf(10)**-24
    up1 = k * e * exp(1 / (2 * (k * e - 1)))
    lo2 = exp(-1 - 2 * Cr) / 2; up2 = exp(rho - 1) / (2 * (1 - rho))
    print(f'k={k}: d={nstr(d, 28)} printed digits match: {ok_digits}; kA(rho)={nstr(k*Aval(a, rho), 12)} (series truncated at rho itself, ~1 expected only approximately); '
          f'ke < d <= ke*exp(1/(2(ke-1))): {k*e < d <= up1}; {nstr(lo2,8)} <= d-ke={nstr(d-k*e,12)} <= {nstr(up2,8)}: {lo2 <= d - k*e <= up2}; k*(d-ke-1/(2e))={nstr(k*(d-k*e-1/(2*e)), 8)}')
