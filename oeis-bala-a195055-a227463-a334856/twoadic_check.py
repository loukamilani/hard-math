# Usage: python3 twoadic_check.py N A227463.txt A334856.txt
# (N = largest index; the two files are the OEIS text records, fmt=text, used to check DATA)
# Independent check of Bala's 2-adic conjectures for A227463 (A = sinh(x e^A))
# and A334856 (A = sin(x e^A)).  a(n) = (n-1)! [x^n] exp(n*f(x)), f = sinh or sin
# (Lagrange inversion, proved in Bala's note for sin; identical for sinh).
# Here y = exp(t f(x)) satisfies y' = t f'(x) y, giving an integer recurrence for
# y_m = m! [x^m] y; then a(n) = y_n(t=n) / n.
import sys
from math import comb
N = int(sys.argv[1]) if len(sys.argv) > 1 else 320

def a_seq(sign, N):
    # sign = +1: f = sinh (f' = cosh); sign = -1: f = sin (f' = cos)
    out = {}
    binom = [[comb(m, j) for j in range(m + 1)] for m in range(N + 1)]
    for n in range(1, N + 1):
        t = n
        y = [1]
        for m in range(n):
            s = 0
            for j in range(0, m + 1, 2):
                c = binom[m][j] * y[m - j]
                s += c if (sign == 1 or (j // 2) % 2 == 0) else -c
            y.append(t * s)
        assert y[n] % n == 0
        out[n] = y[n] // n
    return out

def v2(z):
    z = abs(z)
    return (z & -z).bit_length() - 1 if z else None

def data(fname):
    vals = []
    for line in open(fname):
        if line[:2] in ('%S', '%T', '%U'):
            vals += [int(v) for v in line.split(None, 2)[2].strip().strip(',').split(',') if v]
    return vals

A = a_seq(1, N); B = a_seq(-1, N)
dA = data(sys.argv[2]) if len(sys.argv) > 2 else []
dB = data(sys.argv[3]) if len(sys.argv) > 3 else []
assert all(A[i + 1] == dA[i] for i in range(len(dA))), 'A227463 DATA mismatch'
assert all(B[i + 1] == dB[i] for i in range(len(dB))), 'A334856 DATA mismatch'
print(f'computed a(1..{N}); matches {len(dA)} DATA terms of A227463 and {len(dB)} of A334856')
bad = 0
for n in range(0, N):
    for m, want in ((8*n+1, 4*n), (8*n+3, 4*n+1), (8*n+5, 4*n+2), (8*n+4, 8*n+4)):
        if 1 <= m <= N and v2(A[m]) != want:
            bad += 1; print('A227463 FAIL', m, v2(A[m]), want)
print('A227463: conjectured valuations checked for all m <=', N, '; failures:', bad)
p = lambda n: [2, 1, 1][(n - 1) % 3]
q = lambda n: [5, 6, 5][(n - 1) % 3]
bad = 0
for n in range(0, N):
    tests = [(8*n+4, 8*n+4)]
    if n >= 1: tests += [(8*n+2, 8*n + p(n)), (8*n+6, 8*n + q(n))]
    for m, want in tests:
        if 1 <= m <= N and v2(B[m]) != want:
            bad += 1; print('A334856 FAIL', m, v2(B[m]), want)
print('A334856: conjectured valuations checked for all m <=', N, '(n >= 1 for the p, q cases); failures:', bad)
# the n = 0 cases outside the stated range, for information
print('  (n = 0, outside the stated range: v2(a(2)) =', v2(B[2]), ', v2(a(6)) =', v2(B[6]), ')')
