# Second route: build the linear system (6) of arXiv:2612.00554 directly from polynomials,
#   C (x+y)^t == sum_{l<a3} d_l x^{k-l} y^l Q   mod (x^{t+a1}, y^{t+a2}, x^{a1} y^{a2}),
# with Q from Lemma 2.2, deg C = (2(a1+a2)-a3)/3 - 1 and k = (2(a1+a3)-a2)/3 - 1, without using
# eqs. (10)-(11).  For t >= L with t = eps (mod 2) its determinant must agree with det A^(eps)(t)
# up to sign.  The samples t0, t0+2, ... also determine the degree (finite differences).
from math import comb
from flint import fmpz_mat
from wlp_check import matrix, det, predicted

def Qpoly(a1, a2, a3, t):
    # Lemma 2.2: Q = y^{a2-(a1+a3)+1} * sum_{r=0}^{t+a1-1} (-1)^r binom(t+a1+a3-2-r, a3-1) x^{t+a1-1-r} y^r
    s = a2 - (a1 + a3) + 1
    return {(t + a1 - 1 - r, r + s): (-1) ** r * comb(t + a1 + a3 - 2 - r, a3 - 1) for r in range(t + a1)}

def system(a1, a2, a3, t):
    degC = (2 * (a1 + a2) - a3) // 3 - 1
    k = (2 * (a1 + a3) - a2) // 3 - 1
    N = t + degC
    rows = [(N - j, j) for j in range(N + 1)
            if not (N - j >= t + a1 or j >= t + a2 or (N - j >= a1 and j >= a2))]
    ridx = {m: r for r, m in enumerate(rows)}
    M = [[0] * (degC + 1 + a3) for _ in rows]
    for (i, j), r in ridx.items():
        for q in range(degC + 1):
            if 0 <= j - q <= t: M[r][q] = comb(t, j - q)
    for l in range(a3):
        for (qi, qj), c in Qpoly(a1, a2, a3, t).items():
            m = (qi + k - l, qj + l)
            if m in ridx: M[ridx[m]][degC + 1 + l] -= c
    assert len(rows) == degC + 1 + a3, 'system is not square'
    return M

def degree_by_differences(ys):
    d, deg, k = list(ys), -1, 0
    while d:
        if any(d): deg = k
        d = [d[i + 1] - d[i] for i in range(len(d) - 1)]; k += 1
    return deg

for (K, L, a3) in [(4, 7, 2), (5, 10, 5), (8, 15, 6)]:
    a1, a2 = 2 * L - K - a3, L + K
    for eps in (0, 1):
        t0 = L if L % 2 == eps else L + 1
        ts = [t0 + 2 * i for i in range(predicted(K, L, a3) + 25)]
        s6 = [int(fmpz_mat(system(a1, a2, a3, t)).det()) for t in ts]
        agree = all(abs(v) == abs(det(matrix(K, L, a3, eps, t))) for v, t in zip(s6, ts))
        print(f'(K,L,a3)=({K},{L},{a3}) i.e. (a1,a2,a3)=({a1},{a2},{a3}), eps={eps}: '
              f'|det system (6)| = |det A(t)| at {len(ts)} values of t: {agree}; '
              f'degree from system (6) samples: {degree_by_differences(s6)} (conjectured {predicted(K, L, a3)})')
