# Independent check of the A109143 closed forms for d and c.
# Usage: python3 a109143_check.py [b004007.txt] [b109143.txt]
# (the OEIS b-files of A004007 and A109143; defaults: current directory)
from mpmath import mp, mpf, hyp2f1, re, sqrt, pi, exp, gamma, log, nstr, qp, mpc
import sys
mp.dps = 120
F = lambda z: hyp2f1(mpf(1)/3, mpf(2)/3, 1, z)
F32 = F(mpf(3)/2)
y0 = re(F32) / (sqrt(3) * F(-mpf(1)/2))
d = exp(2*pi*y0)
c = (mpf(3)/2)**(mpf(1)/3) * F(-mpf(1)/2)**(mpf(5)/3) / (3*gamma(mpf(2)/3))
dprint = mpf('68.1926041339304593440433078460708736926328270041397481947611089811133711468')
cprint = mpf('0.241679782171000058724170446760823529819630243406508395073992160578')
print('F(3/2) =', nstr(F32, 20), ' (imag part sign is the branch; real part is what matters)')
print('d =', nstr(d, 85)); print('d - printed =', nstr(d - dprint, 5))
print('c =', nstr(c, 70)); print('c - printed =', nstr(c - cprint, 5))
# t(tau) at tau = 1/2 + i y0, via q-Pochhammer, should be -81
q = -exp(-2*pi*y0)
def poch(qq, N=4000):
    p = mpf(1)
    qn = qq
    for _ in range(N):
        p *= (1 - qn); qn *= qq
        if abs(qn) < mpf(10)**(-130): break
    return p
t = (poch(q)**12 / poch(q**3)**12) / q
print('t(1/2 + i y0) =', nstr(t, 40), '  |t + 81| =', nstr(abs(t + 81), 3))
# integer coefficients: Theta = B + 81 q C as power series, cube root, compare with b-file
N = 541
def series_prod_pow(step, power, N):
    # (q^step; q^step)_inf^power as integer list up to q^N
    s = [0]*(N+1); s[0] = 1
    for k in range(step, N+1, step):
        # multiply by (1 - q^k)^power, power may be negative
        if power > 0:
            for _ in range(power):
                for i in range(N, k-1, -1): s[i] -= s[i-k]
        else:
            for _ in range(-power):
                for i in range(k, N+1): s[i] += s[i-k]
    return s
def mul(a, b, N):
    r = [0]*(N+1)
    for i, ai in enumerate(a):
        if ai == 0: continue
        for j in range(0, N+1-i): r[i+j] += ai*b[j]
    return r
B = mul(series_prod_pow(1, 9, N), series_prod_pow(3, -3, N), N)
C = mul(series_prod_pow(3, 9, N), series_prod_pow(1, -3, N), N)
Th = [B[i] + (81*C[i-1] if i >= 1 else 0) for i in range(N+1)]
bE6 = {}
for line in open(sys.argv[1] if len(sys.argv) > 1 else 'b004007.txt'):
    p = line.split()
    if len(p) == 2 and p[0].isdigit(): bE6[int(p[0])] = int(p[1])
assert all(Th[i] == bE6[i] for i in range(N+1) if i in bE6), 'E6 theta mismatch'
print('E6 theta from eta form matches A004007 b-file for n <=', max(i for i in bE6 if i <= N))
g = [0]*(N+1); g[0] = 1
for n in range(1, N+1):
    s = sum((4*k - 3*n)*Th[k]*g[n-k] for k in range(1, n+1))
    assert s % (3*n) == 0
    g[n] = s // (3*n)
bA = {}
for line in open(sys.argv[2] if len(sys.argv) > 2 else 'b109143.txt'):
    p = line.split()
    if len(p) == 2 and p[0].isdigit(): bA[int(p[0])] = int(p[1])
assert all(g[i] == bA[i] for i in bA), 'cube root mismatch'
print('cube root of Theta_E6 equals A109143 b-file for n = 0..', max(bA))
for n in (10, 100, 300, 540):
    approx = -(-1)**n * c * d**n * mpf(n)**(-mpf(4)/3)
    ratio = mpf(g[n]) / approx
    print(f'n={n}: a(n)/asymptotic = {nstr(ratio, 12)},  n*(ratio-1) = {nstr(n*(ratio-1), 8)}')
