"""Referee instrumentation: how often does thm67_check.py use its fallback (rescue) for n >= 52?
Usage: python3 rescue_count.py comet_table.txt feasible_out3.txt DIR_CONTAINING_thm67_check.py
Imports the author's thm67_check module unchanged and re-implements only the outer loop
(identical logic) to record which (N0, e) are closed by step 3 and which by the fallback."""
import sys, ast, mpmath
sys.path.insert(0, sys.argv[3])
import thm67_check as T
from mpmath import iv

G = {}
for line in open(sys.argv[1]):
    t = line.split(); G[int(t[0])] = mpmath.mpf(t[3]) * (1 + mpmath.mpf(10) ** -15)
tot = {'e0': 0, 'step3': 0, 'rescue_lock': 0, 'rescue_E': 0}
for line in open(sys.argv[2]):
    n, rest = line.split(' ', 1); n = int(n)
    if n < 52: continue
    fe = ast.literal_eval(rest)
    Gi = iv.mpf(G[n]); eta = 2 * iv.sqrt(iv.mpf(n - 1)) * Gi
    for N0, (_, Es) in sorted(fe.items()):
        r0 = iv.sqrt(iv.mpf(N0))
        for e in range(0, Es + 1):
            lockfail = any(not T.jlock_ok(N0, Ei, j) for Ei in range(0, e + 1)
                           for j in range(1, int(mpmath.floor((Ei + r0 / (r0 - 1)).b)) + 1))
            if lockfail:
                assert e >= 1 and T.rescue(n, N0, e, Gi, eta); tot['rescue_lock'] += 1
                print(n, N0, e, 'rescue (j-lock failed)'); continue
            if e == 0:
                tot['e0'] += 1; continue
            M = T.Phi(e)
            ok3 = True
            for N in (N0, N0 + 1):
                A = n - 2 * N
                if A < 2: continue
                mass = min(iv.sqrt(1 / (2 + 2 * (E1 + 1) / (N - T.Phi(E1)) ** 2)
                                   * 1 / (2 + 2 * (e - E1 + 1) / (N - T.Phi(e - E1)) ** 2)).a for E1 in range(0, e + 1))
                ylo = iv.mpf(N) - 2 - 1 / iv.mpf(N - 3)
                R2hi = N + (iv.mpf(e // 2 + 1) / (N - T.Phi(e // 2))) + eta
                yhi = R2hi - 2 - 1 / (R2hi - 2)
                u = iv.sqrt(iv.mpf(N0) - eta)
                Hm = u / (u * u - M); Hm = iv.mpf([0, max(Hm.b, (1 / (4 * u)).b)])
                Cm = (u * u + M) / (u * u - M) ** 2; Cm = iv.mpf([0, max(Cm.b, (1 / (8 * u * u)).b)])
                medge = iv.mpf(1)
                if Hm.b < 1:
                    eps = Cm * (1 + Hm * Hm) / (1 - Hm * Hm) ** 2
                    m2 = 4 / (2 + iv.mpf(eps.b))
                    if m2.a > 1: medge = m2
                mvert = 2 / (1 + 1 / ylo); mstar = min(medge.a, mvert.a)
                LB = mstar * mass * (1 - 1 / ylo) ** 2 * iv.exp(-iv.mpf(A - e) / 2 * iv.log(yhi))
                if not (LB.a > Gi.b): ok3 = False
            if ok3:
                tot['step3'] += 1
            else:
                assert T.rescue(n, N0, e, Gi, eta); tot['rescue_E'] += 1
                print(n, N0, e, 'rescue (step 3 failed)')
print(tot)
