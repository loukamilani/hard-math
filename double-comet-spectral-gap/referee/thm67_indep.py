"""Referee's independent re-implementation of the parametrised Theorem 6.7 argument.

Written from the mathematics (not from thm67_check.py / feasible3.py).  mpmath interval
arithmetic (outward rounding), 40 digits.  G_n is read from the referee's own certified comet
table (comet_indep.py, column 4 = certified upper bound, already rounded up).

For a gap minimiser T of order n (beta = lambda_2, R = lambda_1, g <= G_n, eta = 2Rg <= 2 sqrt(n-1) G_n):
 step 0  G_n < min(12/(n+1)^2, 8/(n-1)^2, 4/(n-3)^2) and G_n < 1/162, so rho(T) > 2 + 1/162 and
         beta > 2 (paper, Lemma 5.1).  Since r_i >= beta > 2, Lemma 5.1 also gives
         r_i > 2 + 1/162, hence beta^2 >= r_i^2 - eta > (2 + 1/162)^2 - eta =: b2min.
 step A  Lemma 6.5 with N_1 + N_2 >= 2 N0, N0 = floor(beta^2), prefactor = max(paper's
         beta(beta-1)/(n-2beta-2), Lemma M bound for defect <= E); every E is tested (no early stop).
 step B  for each feasible N0 and each total defect e <= E*(N0):
   B1 j-lock for every component defect Ei <= e and every 1 <= j <= floor(Ei + r/(r-1)):
      (A) j (N0 - Phi(Ei+j)) >= min(Ei+j+1, smax)            [Lemma 4.4 + (6.12) + Lemma 4.2]
      (B) max over splits T'+eQ = Ei+j of the Lemma R bound < j  [Lemma R]
   B2 (e+1)/(N0 - Phi(e)) + eta < 1                           [(6.13) separation]
   B3 for e >= 1 and N in {N0, N0+1}: m* mass (1-1/ylo)^2 yhi^{-(n-2N-e)/2} > G_n
      (exact y(R^2) = ((R^2-2) + sqrt((R^2-2)^2-4))/2, R^2 in [N, N + delta(N, e//2) + eta])
   B4 fallback for e >= 1 when B1/B2/B3 fail: for every split E1+E2 <= e at least one component
      is j-locked; its r_k^2 in [N_k, N_k + delta_k) pins beta^2; Lemma 6.5 chain with multiplier 1,
      masses from Lemma 4.4/(6.13), Lemma M or Lemma 6.3; beta^2-interval bisected.
   e = 0 surviving B1, B2 gives the balanced double comet (last paragraph of the paper's proof).
Usage: python3 thm67_indep.py comet_indep_table.txt NMIN NMAX
"""
import sys
import mpmath
from mpmath import iv
iv.dps = 40
mpmath.mp.dps = 50   # plain mpf endpoints: exact conversion of 40-digit interval ends
mpf = iv.mpf

def lo_(x):
    return mpmath.mpf(x.a)

def hi_(x):
    return mpmath.mpf(x.b)

def Phi(m):
    return 2 + iv.sqrt(mpf(m) ** 2 + 4)

def flo(x):   # floor of the upper end (safe upper bound for an integer that is <= x)
    return int(mpmath.floor(x.b))

def y_of_R2(R2):
    t = R2 - 2
    return (t + iv.sqrt(t * t - 4)) / 2

class Ctx:
    def __init__(self, n, G):
        self.n = n
        self.G = mpf(G)
        self.eta = 2 * iv.sqrt(mpf(n - 1)) * self.G
        self.logG = iv.log(self.G).b
        self.b2min = lo_((2 + mpf(1) / 162) ** 2 - self.eta)
        self.lockcache = {}

    # ---------- j-lock -------------------------------------------------------------
    def j_excluded(self, N0, Ei, j):
        r = iv.sqrt(mpf(N0))
        smax = flo((Ei + 1) * (2 * r - 1) / (r - 1))
        P = Phi(Ei + j)
        if (mpf(N0) - P).a > 0 and (j * (N0 - P)).a >= min(Ei + j + 1, smax):
            return True
        qq = (r - iv.sqrt(r * r - 4)) / 2
        X = Ei + j
        worst = -mpmath.inf
        for eQ in range(0, X + 1):
            T = X - eQ
            if not ((r * r - T).a > 0 and (r - qq - mpf(eQ) / r).a > 0
                    and (mpf(eQ) - r * iv.sqrt(r * r - 4)).b <= 0):
                return False
            v = mpf(T) / (r * r - T) + r / (r - qq - mpf(eQ) / r) - 1
            worst = max(worst, v.b)
        return worst < j

    def locked(self, N0, Ei):
        key = (N0, Ei)
        if key not in self.lockcache:
            r = iv.sqrt(mpf(N0))
            Jmax = flo(Ei + r / (r - 1))
            self.lockcache[key] = all(self.j_excluded(N0, Ei, j) for j in range(1, Jmax + 1))
        return self.lockcache[key]

    # ---------- mass bounds for p_i(w_i)^2 --------------------------------------------
    def massM(self, x, E):
        """Lemma M: component with defect <= E and r^2 >= x (x an iv lower bound)."""
        r = iv.sqrt(mpf(x))
        J = flo(E + r / (r - 1))
        smax = flo((E + 1) * (2 * r - 1) / (r - 1))
        M = Phi(E + J)
        if not (mpf(x) - M).a > 0:
            return None
        s = min(E + J + 1, smax)
        return (1 / (2 + 2 * s / (mpf(x) - M) ** 2)).a

    def mass_locked(self, x, E):
        """Lemma 4.4 with j = 0: s <= E+1, ||B||^2 < Phi(E), r^2 >= x."""
        M = Phi(E)
        if not (mpf(x) - M).a > 0:
            return None
        return (1 / (2 + 2 * (E + 1) / (mpf(x) - M) ** 2)).a

    def mass63(self, x, N0):
        """Lemma 6.3 with h_i <= n - N0 - 1 (other component has >= N0 + 1 vertices)."""
        r = iv.sqrt(mpf(x)); h = self.n - N0 - 1
        den = 2 * (h - r - 1)
        if not den.a > 0:
            return None
        return (r * (r - 1) / den).a

    # ---------- step A ------------------------------------------------------------------
    def lb_feas(self, N0, E, b2lo, b2hi):
        n = self.n
        b = iv.sqrt(mpf([b2lo, b2hi]))
        pre = (b * (b - 1) / (n - 2 * b - 2)).a
        mM = self.massM(b2lo, E)
        if mM is not None and mM > pre:
            pre = mM
        y = mpf([y_of_R2(mpf(b2lo)).a, y_of_R2(mpf(b2hi) + self.eta).b])
        v = iv.log(mpf(pre)) + 2 * iv.log(1 - 1 / y) - mpf(n - 2 * N0 - E) / 2 * iv.log(y)
        return v.a

    def feasible(self, N0, E, depth=9):
        lo = max(mpmath.mpf(N0), self.b2min)
        hi = mpmath.mpf(N0 + 1)
        stack = [(lo, hi, depth)]
        while stack:
            a, b, dd = stack.pop()
            if self.lb_feas(N0, E, a, b) > self.logG:
                continue
            if dd == 0:
                return True
            m = (a + b) / 2
            stack += [(a, m, dd - 1), (m, b, dd - 1)]
        return False

    # ---------- step B ------------------------------------------------------------------
    def multiplier(self, N0, e, ylo):
        u = iv.sqrt(mpf(N0))
        M = Phi(e)
        mvert = (2 / (1 + 1 / mpf(ylo))).a
        medge = mpmath.mpf(1)
        if (u * u - M).a > 0:
            Hm = max((u / (u * u - M)).b, (1 / (4 * u)).b)
            Cm = max(((u * u + M) / (u * u - M) ** 2).b, (1 / (8 * u * u)).b)
            if Hm < 1:
                eps = (mpf(Cm) * (1 + mpf(Hm) ** 2) / (1 - mpf(Hm) ** 2) ** 2).b
                medge = max(medge, (4 / (2 + mpf(eps))).a)
        return min(mvert, medge)

    def exclude_positive(self, N0, e):
        """B3: both components locked, N1 = N2 = N; exclude total defect e >= 1."""
        n = self.n
        for N in (N0, N0 + 1):
            A = n - 2 * N
            if A < 2:     # impossible: h_i >= N + 1
                continue
            mass = None
            for E1 in range(0, e + 1):
                m1 = self.mass_locked(N, E1); m2 = self.mass_locked(N, e - E1)
                if m1 is None or m2 is None:
                    return False
                v = (iv.sqrt(mpf(m1) * mpf(m2))).a
                mass = v if mass is None else min(mass, v)
            dl = mpf(e // 2 + 1) / (N - Phi(e // 2))
            ylo = y_of_R2(mpf(N)).a
            yhi = y_of_R2(N + dl + self.eta).b
            mult = self.multiplier(N0, e, ylo)
            v = (iv.log(mpf(mult) * mpf(mass)) + 2 * iv.log(1 - 1 / mpf(ylo))
                 - mpf(A - e) / 2 * iv.log(mpf(yhi)))
            if not v.a > self.logG:
                return False
        return True

    def fallback(self, N0, e, depth=6):
        """B4: exclude total defect e for every split E1 + E2 <= e."""
        n = self.n
        for E1 in range(0, e + 1):
            for E2 in range(0, e - E1 + 1):
                lk = [Ek for Ek in (E1, E2) if self.locked(N0, Ek)]
                if not lk:
                    return False
                for Nk in (N0, N0 + 1):
                    # beta^2 range from every locked component with this N_k (use the tightest)
                    los = [mpmath.mpf(N0), self.b2min, lo_(Nk - self.eta)]
                    his = [mpmath.mpf(N0 + 1)]
                    Ek = min(lk)
                    if not (Nk - Phi(Ek)).a > 0:
                        return False
                    his.append(hi_(Nk + mpf(Ek + 1) / (Nk - Phi(Ek))))
                    lo, hi = max(los), min(his)
                    if hi <= lo:
                        continue
                    stack = [(lo, hi, depth)]
                    while stack:
                        a, b, dd = stack.pop()
                        ms = []
                        for Ei in (E1, E2):
                            cands = []
                            x = mpmath.mpf(a)
                            if self.locked(N0, Ei):
                                cands.append(self.mass_locked(max(x, mpmath.mpf(N0)), Ei))
                            cands.append(self.massM(x, Ei))
                            cands.append(self.mass63(x, N0))
                            cands = [c for c in cands if c is not None]
                            if not cands:
                                return False
                            ms.append(max(cands))
                        y = mpf([y_of_R2(mpf(a)).a, y_of_R2(mpf(b) + self.eta).b])
                        v = (iv.log(iv.sqrt(mpf(ms[0]) * mpf(ms[1]))) + 2 * iv.log(1 - 1 / y)
                             - mpf(n - N0 - Nk - e) / 2 * iv.log(y))
                        if v.a > self.logG:
                            continue
                        if dd == 0:
                            return False
                        m = (a + b) / 2
                        stack += [(a, m, dd - 1), (m, b, dd - 1)]
        return True

    def run(self):
        n = self.n
        G = self.G.b
        fails = []
        # step 0
        if not (G < min(12.0 / (n + 1) ** 2, 8.0 / (n - 1) ** 2, 4.0 / (n - 3) ** 2) and G < 1.0 / 162):
            return ['step0']
        # step A
        feas = {}
        N0 = 4
        while 2 * N0 + 2 <= n:
            Es = [E for E in range(0, n - 2 * N0 + 1) if self.feasible(N0, E)]
            if Es:
                feas[N0] = Es
            N0 += 1
        # step B
        for N0, Es in sorted(feas.items()):
            for e in range(0, max(Es) + 1):
                ok_lock = all(self.locked(N0, Ei) for Ei in range(0, e + 1))
                ok_sep = ok_lock and (mpf(N0) - Phi(e)).a > 0 and \
                    (mpf(e + 1) / (N0 - Phi(e)) + self.eta).b < 1
                if e == 0:
                    if not ok_sep:
                        fails.append((N0, 0, 'lock/sep'))
                    continue
                if ok_sep and self.exclude_positive(N0, e):
                    continue
                if self.fallback(N0, e):
                    continue
                fails.append((N0, e, 'lock' if not ok_lock else ('sep' if not ok_sep else 'E')))
        return feas, fails

if __name__ == '__main__':
    G = {}
    for line in open(sys.argv[1]):
        t = line.split()
        G[int(t[0])] = mpmath.mpf(t[3])
    for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        out = Ctx(n, G[n]).run()
        if isinstance(out, list):
            print(n, 'FAIL', out, flush=True); continue
        feas, fails = out
        summ = {N0: max(v) for N0, v in feas.items()}
        print(n, 'OK' if not fails else fails, 'Emax:', summ, flush=True)
