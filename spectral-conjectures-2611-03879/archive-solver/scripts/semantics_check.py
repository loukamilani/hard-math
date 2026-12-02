"""Cross-check own evaluator against the archive's marge_base column (max L-R over its database,
which contains all connected graphs <= 9 vertices and families): on our <=8 database, our max L-R
must be <= marge_base (+tol), and should be > 0 for many rows refuted by a small counterexample."""
import csv, pickle, random, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import prover as P, evalf
db = pickle.load(open(sys.argv[1], 'rb')); Pdb = evalf.prep(db)
rows = [r for r in csv.DictReader(open(sys.argv[2])) if r['marge_base'] not in ('', 'nan', 'inf', '-inf')]
random.seed(3); rows = random.sample(rows, 600)
bad = agree = pos = 0
for r in rows:
    f = P.parse(r['formule_prefixe'])
    best = -np.inf
    with np.errstate(all='ignore'):
        for b in Pdb:
            N = len(b['n'])
            L = np.broadcast_to(evalf.ev(f[1], b, None), (N, 1))[:, 0]
            R = np.broadcast_to(evalf.ev(f[2], b, None), (N, 1))[:, 0]
            ok = np.isfinite(L) & np.isfinite(R)
            if ok.any(): best = max(best, float(np.where(ok, L - R, -np.inf).max()))
    mb = float(r['marge_base'])
    if best > mb + 1e-6 * (1 + abs(mb)):
        bad += 1; print('MISMATCH', r['id'], r['statut'], best, mb, r['enonce'])
    elif abs(best - mb) <= 1e-6 * (1 + abs(mb)): agree += 1
    pos += best > 1e-9
print('rows', len(rows), 'ours>archive (bad):', bad, 'exact agreement:', agree, 'positive margin on <=8:', pos)
