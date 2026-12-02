"""For each n, determine which (N = floor(beta^2), E) are compatible with the
lower bound of Cai-Chen-Zhang Lemma 6.5 (7.2):
   g >= beta(beta-1)/(n-2beta-2) * (1-1/y)^2 * y^{-(n-N1-N2-E)/2},  N1+N2 >= 2 floor(beta^2),
and g <= G_n (certified upper bound for the best balanced double comet, comet_table.txt).
Interval arithmetic (mpmath.iv). beta ranges over (2, sqrt(n-1)].
y = q^{-2}, q = (R - sqrt(R^2-4))/2, R in [beta, sqrt(beta^2+eta)], eta = 2 R g <= 2 sqrt(n-1) G_n.
A pair (N,E) is reported 'feasible' unless the lower bound exceeds G_n on all of
beta^2 in [N, N+1) (subdivided).  Output: for each n the feasible pairs.

Referee patches (2 Dec 2026), marked "REFEREE" below; everything else is the author's code:
 (1) every E is tested: the original stopped at the first excluded E, which is not justified
     because the Lemma M factor decreases with E (it missed (N0,E) = (5,1) at n = 40, 41).
     Output for n >= 52 is unchanged.
 (2) E is no longer capped at 60; it runs up to n - 2N (the exponent must be >= 0).
 (3) the comment on the cut-off beta^2 >= 4.001 for N = 4 now gives its justification.
"""
import sys, mpmath
from mpmath import iv
iv.dps = 30
import os
NOMASS = os.environ.get('NOMASS') == '1'   # 1: use only the paper's Lemma 6.5 prefactor

def load():
    G = {}
    for line in open(sys.argv[1]):
        t = line.split()
        G[int(t[0])] = mpmath.mpf(t[3]) * (1 + mpmath.mpf(10) ** -15)  # upper bound (printed 20 digits)
    return G

def yof(R):
    q = (R - iv.sqrt(R * R - 4)) / 2
    return 1 / (q * q)

def Phi(m):
    return 2 + iv.sqrt(iv.mpf(m) ** 2 + 4)

def mass_lb(b2lo, E):
    """Lower bound for p_1(w_1) p_2(w_2) when both components have defect <= E and
    squared radius >= b2lo (Lemma 4.4 with s <= E+J+1 (and <= smax), ||B||^2 < Phi(E+J),
    J = floor(E + r/(r-1)) bound on j).  Returns None if not applicable."""
    r = iv.sqrt(iv.mpf(b2lo))
    J = int(mpmath.floor((E + r / (r - 1)).b))
    smax = int(mpmath.floor(((E + 1) * (2 * r - 1) / (r - 1)).b))
    M = Phi(E + J)
    if not (r * r - M).a > 0:
        return None
    s = min(E + J + 1, smax)
    return 1 / (2 + 2 * s / (r * r - M) ** 2)   # = lower bound for p_i(w_i)^2, so product >= this

def lb_log(n, b2lo, b2hi, N, E, eta):
    """rigorous lower bound of log LB over beta^2 in [b2lo,b2hi]"""
    b = iv.sqrt(iv.mpf([b2lo, b2hi]))
    f = b * (b - 1) / (n - 2 * b - 2)
    mb = None if NOMASS else mass_lb(b2lo, E)
    logf = iv.log(f).a
    if mb is not None:
        logf = max(logf, iv.log(mb).a)
    ylo = yof(iv.sqrt(iv.mpf(b2lo)))
    yhi = yof(iv.sqrt(iv.mpf(b2hi) + eta))
    y = iv.mpf([ylo.a, yhi.b])
    expo = iv.mpf(n - 2 * N - E) / 2
    val = logf + 2 * iv.log(1 - 1 / y) - expo * iv.log(y)
    return val.a

def _feas(n, lo, hi, N, E, eta, logG, depth):
    if lb_log(n, lo, hi, N, E, eta) > logG:
        return False
    if depth == 0:
        return True
    mid = (lo + hi) / 2
    return _feas(n, lo, mid, N, E, eta, logG, depth - 1) or _feas(n, mid, hi, N, E, eta, logG, depth - 1)

def feasible(n, G, Emax=60, depth=7):
    eta = iv.mpf(2) * iv.sqrt(iv.mpf(n - 1)) * iv.mpf(G)
    logG = iv.log(iv.mpf(G)).b
    out = {}
    for N in range(4, n):
        # REFEREE: beta^2 >= r_i^2 - eta > (2 + 1/162)^2 - eta > 4.001, since r_i >= beta > 2 and
        # Lemma 5.1 (5.1) gives r_i > 2 + 1/162; eta <= 2 sqrt(n-1) G_n < 0.02 for n >= 24.
        lo = max(N, 4 + mpmath.mpf(1) / 1000)
        hi = N + 1
        if 2 * N + 2 > n:  # h_i >= N_i + 1 for both selected components
            break
        for E in range(0, n - 2 * N + 1):   # REFEREE: all E up to n - 2N (was: E <= Emax = 60)
            if _feas(n, lo, hi, N, E, eta, logG, depth):
                out.setdefault(N, []).append(E)
            # REFEREE: no early stop here (the bound is not monotone in E once Lemma M is used)
    return out

if __name__ == "__main__":
    G = load()
    n0, n1 = int(sys.argv[2]), int(sys.argv[3])
    for n in range(n0, n1 + 1):
        fe = feasible(n, G[n])
        print(n, {N: (min(v), max(v)) for N, v in fe.items()}, flush=True)
