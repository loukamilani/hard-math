"""Per-n verification of a parametrised version of Cai-Chen-Zhang Theorem 6.7.

Input: comet_table.txt (certified G_n upper bound) and feasible_out.txt
(for each n, the pairs N0=floor(beta^2) -> (0, E*) allowed by Lemma 6.5).
For every feasible N0 we verify, in interval arithmetic:
 (1) j-locking: for every E_i in [0,E*] and every 1 <= j <= Jmax,
       N0 > Phi(E_i+j)  and  j (N0 - Phi(E_i+j)) >= min(E_i+j+1, smax)
     where Jmax = floor(E_i + r/(r-1)) at r = sqrt(N0) (refined count, see report),
           smax = floor((E_i+1)(2r-1)/(r-1)) at r = sqrt(N0).
 (2) integer separation: delta(N0, E*) + eta < 1, delta(N,E) = (E+1)/(N-Phi(E)).
 (3) for N in {N0, N0+1} (common hub degree), with E = 1 (worst positive defect):
       LB = m* * mass * (1-1/ylo)^2 * yhi^{-(A-1)/2} > G_n,  A = n - 2N,
     mass = 1/(2 + 2(E*+1)/(N-Phi(E*))^2),
     ylo = N-2-1/(N-3), yhi = N-2+delta(N, floor(E*/2))+eta,
     m* = min( max(1, 4/(2+eps)), 2/(1+1/ylo) ),
     eps <= Cmax (1+Hmax^2)/(1-Hmax^2)^2, Hmax = max(u/(u^2-M), 1/(4u)),
     Cmax = max((u^2+M)/(u^2-M)^2, 1/(8u^2)), u = sqrt(N0 - eta), M = Phi(E*).
If all pass, the minimiser is C(N-1, n-2N+2).
"""
import sys, ast, mpmath
from mpmath import iv
iv.dps = 40

def Phi(m):
    return 2 + iv.sqrt(iv.mpf(m) ** 2 + 4)

def jlock_ok(N0, Ei, j):
    """True if j >= 1 is impossible for a component with N_i >= N0, E_i = Ei."""
    r = iv.sqrt(iv.mpf(N0))
    smax = int(mpmath.floor(((Ei + 1) * (2 * r - 1) / (r - 1)).b))
    P = Phi(Ei + j)
    # criterion A (paper, Lemmas 4.3/4.4)
    if N0 > P.b and (j * (N0 - P)).a >= min(Ei + j + 1, smax):
        return True
    # criterion B (resolvent split, see report): r^2-d <= T/(r^2-T) + r/(r-q-eQ/r) - 1
    q = (r - iv.sqrt(r * r - 4)) / 2
    X = Ei + j
    worst = None
    for eQ in range(0, X + 1):
        T = X - eQ
        if not ((r * r - T).a > 0 and (r - q - iv.mpf(eQ) / r).a > 0
                and (iv.mpf(eQ) - r * iv.sqrt(r * r - 4)).b <= 0):
            return False
        val = iv.mpf(T) / (r * r - T) + r / (r - q - iv.mpf(eQ) / r) - 1
        worst = val.b if worst is None else max(worst, val.b)
    return worst < j

def comp_mass(N0, Ei, n=None, x=None):
    """lower bound for p_i(w_i)^2 of a component with N_i >= N0, defect Ei, and r_i^2 >= x
    (x defaults to N0; x is a real lower bound).  None if unavailable."""
    xr = iv.mpf(N0) if x is None else iv.mpf(x)
    r0 = iv.sqrt(iv.mpf(N0))
    J0 = int(mpmath.floor((Ei + r0 / (r0 - 1)).b))
    locked = all(jlock_ok(N0, Ei, j) for j in range(1, J0 + 1))
    r = iv.sqrt(xr)
    if locked:
        M = Phi(Ei); s = Ei + 1
    else:
        Jmax = int(mpmath.floor((Ei + r / (r - 1)).b))
        M = Phi(Ei + Jmax)
        smax = int(mpmath.floor(((Ei + 1) * (2 * r - 1) / (r - 1)).b))
        s = min(Ei + Jmax + 1, smax)
    best = None
    if (xr - M).a > 0:
        best = 1 / (2 + 2 * s / (xr - M) ** 2)
    if n is not None:
        # Lemma 6.3 (universal amplitude) with h_i <= n - N0 - 1, r_i >= sqrt(x)
        h = n - N0 - 1
        u = r * (r - 1) / (2 * (h - r - 1))
        if best is None or u.a > best.a:
            best = u
    return best

def is_locked(N0, Ei):
    r = iv.sqrt(iv.mpf(N0))
    Jmax = int(mpmath.floor((Ei + r / (r - 1)).b))
    return all(jlock_ok(N0, Ei, j) for j in range(1, Jmax + 1))

def _yof(R2):
    R = iv.sqrt(R2)
    return 1 / ((R - iv.sqrt(R2 - 4)) / 2) ** 2

def rescue(n, N0, e, Gi, eta):
    """Exclude total defect E = e at floor(beta^2) = N0 (multiplier 1, Lemma 6.5 chain),
    for every split E1 + E2 <= e.  At least one component must be j-locked (else E1, E2 both
    exceed the j-lock range and e is too large); for a locked component k,
    r_k^2 in [N_k, N_k + delta_k), delta_k = (E_k+1)/(N_k - Phi(E_k)), N_k in {N0, N0+1},
    and beta^2 <= r_k^2 <= beta^2 + eta."""
    logG = iv.log(Gi).b
    for E1 in range(0, e + 1):
        for E2 in range(0, e - E1 + 1):
            lk = [Ek for Ek in (E1, E2) if is_locked(N0, Ek)]
            if not lk:
                return False
            Ek = min(lk)
            for Nk in (N0, N0 + 1):
                xlow = max(mpmath.mpf(N0), (Nk - eta).a)       # beta^2 >= xlow, hence r_i^2 >= xlow
                m1, m2 = comp_mass(N0, E1, n, xlow), comp_mass(N0, E2, n, xlow)
                if m1 is None or m2 is None:
                    return False
                logP = iv.log(iv.sqrt(m1 * m2)).a
                if not (Nk > Phi(Ek).b):
                    return False
                dk = iv.mpf(Ek + 1) / (Nk - Phi(Ek))
                # beta^2 in [max(N0, Nk - eta), min(N0+1, Nk + dk)), R^2 <= beta^2 + eta
                lo = iv.mpf(max(mpmath.mpf(N0), (Nk - eta).a))
                hi = iv.mpf(min(mpmath.mpf(N0 + 1), (Nk + dk).b))
                if hi.b <= lo.a:
                    continue
                y = iv.mpf([_yof(lo).a, _yof(hi + eta).b])
                Nsum = N0 + Nk
                val = logP + 2 * iv.log(1 - 1 / y) - iv.mpf(n - Nsum - e) / 2 * iv.log(y)
                if not (val.a > logG):
                    return False
    return True

def check(n, G, fe, verbose=False):
    Gi = iv.mpf(G)
    eta = 2 * iv.sqrt(iv.mpf(n - 1)) * Gi
    fails = []
    fails_rescued = []
    for N0, (_, Es) in sorted(fe.items()):
        r0 = iv.sqrt(iv.mpf(N0))
        for e in range(0, Es + 1):          # actual total defect E = e
            bad = False
            # (1) j-locking for every component defect E_i <= e
            for Ei in range(0, e + 1):
                Jmax = int(mpmath.floor((Ei + r0 / (r0 - 1)).b))
                for j in range(1, Jmax + 1):
                    if not jlock_ok(N0, Ei, j):
                        if e >= 1 and rescue(n, N0, e, Gi, eta):
                            fails_rescued.append((N0, e))
                        else:
                            fails.append((N0, e, 'jlock', Ei, j))
                        bad = True; break
                if bad: break
            if bad: continue
            # (2) separation
            if not (N0 > Phi(e).b):
                fails.append((N0, e, 'sep-Phi')); continue
            delta = (e + 1) / (N0 - Phi(e))
            if not ((delta + eta).b < 1):
                fails.append((N0, e, 'sep')); continue
            if e == 0:
                continue   # E = 0 => balanced double comet C(N-1, n-2N+2)
            # (3) exclude E = e >= 1
            for N in (N0, N0 + 1):
                A = n - 2 * N
                if A < 2:
                    continue
                M = Phi(e)
                mass = min(iv.sqrt(1 / (2 + 2 * (E1 + 1) / (N - Phi(E1)) ** 2)
                                   * 1 / (2 + 2 * (e - E1 + 1) / (N - Phi(e - E1)) ** 2)).a
                           for E1 in range(0, e + 1))
                ylo = iv.mpf(N) - 2 - 1 / iv.mpf(N - 3)
                R2hi = N + (iv.mpf(e // 2 + 1) / (N - Phi(e // 2))) + eta
                yhi = R2hi - 2 - 1 / (R2hi - 2)      # y = R^2 - 2 - 1/y and y < R^2 - 2
                u = iv.sqrt(iv.mpf(N0) - eta)
                if not ((u * u - M).a > 0):
                    fails.append((N0, e, 'u2>M')); continue
                Hm = u / (u * u - M)
                Hm = iv.mpf([0, max(Hm.b, (1 / (4 * u)).b)])
                Cm = (u * u + M) / (u * u - M) ** 2
                Cm = iv.mpf([0, max(Cm.b, (1 / (8 * u * u)).b)])
                medge = iv.mpf(1)
                if Hm.b < 1:
                    eps = Cm * (1 + Hm * Hm) / (1 - Hm * Hm) ** 2
                    m2 = 4 / (2 + iv.mpf(eps.b))
                    if m2.a > 1:
                        medge = m2
                mvert = 2 / (1 + 1 / ylo)
                mstar = min(medge.a, mvert.a)
                LB = mstar * mass * (1 - 1 / ylo) ** 2 * iv.exp(-iv.mpf(A - e) / 2 * iv.log(yhi))
                if not (LB.a > Gi.b):
                    if rescue(n, N0, e, Gi, eta):
                        fails_rescued.append((N0, e)); break
                    fails.append((N0, e, 'E', N, mpmath.nstr(LB.a / Gi.b, 5)))
    return fails

if __name__ == "__main__":
    G = {}
    for line in open(sys.argv[1]):
        t = line.split()
        G[int(t[0])] = mpmath.mpf(t[3]) * (1 + mpmath.mpf(10) ** -15)
    for line in open(sys.argv[2]):
        n, rest = line.split(' ', 1)
        n = int(n)
        fe = ast.literal_eval(rest)
        f = check(n, G[n], fe)
        print(n, 'OK' if not f else f, flush=True)
