"""Soundness check (b): every lemma encoding evaluated on every connected graph with <= 8 vertices.
Also check (c): the full hypothesis set (all tiers) is satisfiable by z3 with the invariants of
actual graphs plugged in (we fix n,m,rA,l1,l2,mu1,mu2,R,rad,dia,D,d to rational approximations
cannot be exact for irrational eigenvalues, so instead we ask z3 for sat with the integer
invariants fixed and the real ones confined to tiny intervals around the true values)."""
import pickle
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import z3
from fractions import Fraction
import lemlib as LL

db = pickle.load(open(sys.argv[1], 'rb'))
bad_any = False
for L in LL.LEMMAS:
    tot = bad = 0
    ex = None
    for rec in db:
        ok = LL.num_check(L, rec)
        tot += len(ok)
        if (~ok).any():
            bad += int((~ok).sum())
            i = int(np.nonzero(~ok)[0][0])
            ex = ex or {k: float(rec[k][i]) for k in ['n', 'm', 'rA', 'l1', 'l2', 'mu1', 'mu2', 'R', 'rad', 'dia', 'D', 'd']}
    print(f"{L['name']:14s} {L['tier']:5s} graphs={tot} violations={bad} {ex or ''}  [{L['text']}]")
    bad_any |= bad > 0

# (c) satisfiability of the whole hypothesis set on actual graphs
INT = ['n', 'm', 'rA', 'rad', 'dia', 'D', 'd']
REAL = ['l1', 'l2', 'mu1', 'mu2', 'R']
rng = np.random.default_rng(1)
picks = [(0, 0)] + [(k, int(rng.integers(len(db[k]['n'])))) for k in range(1, len(db)) for _ in range(4)]
nsat = 0
for (k, i) in picks:
    rec = db[k]
    V = {a: z3.Real(a) for a in INT + REAL}
    s = z3.SolverFor('QF_NRA')
    s.set('timeout', 20000)
    for L in LL.LEMMAS:
        s.add(LL.z3_constraint(L, V))
    for a in INT:
        s.add(V[a] == int(round(rec[a][i])))
    for a in REAL:
        x = Fraction(float(rec[a][i])).limit_denominator(10**9)
        eps = Fraction(1, 10**6)
        s.add(V[a] >= z3.RealVal(str(x - eps)), V[a] <= z3.RealVal(str(x + eps)))
    r = s.check()
    nsat += r == z3.sat
    print('sat-check graph', {a: round(float(rec[a][i]), 4) for a in INT + REAL}, r)
print('hypothesis-set sat on', nsat, 'of', len(picks), 'sampled graphs')
print('ALL LEMMAS OK' if not bad_any else 'LEMMA VIOLATION')
