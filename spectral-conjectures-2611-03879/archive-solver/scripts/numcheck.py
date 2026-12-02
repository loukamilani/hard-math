"""Soundness check (a): evaluate lhs - rhs of every proved statement on all connected graphs with
<= 8 vertices (own evaluator, own nauty database). Reports violations (relative margin > 1e-9) and
statements with a non-finite side on some graph (a proof certifies definedness, so this would
also be suspicious unless due to float overflow)."""
import csv
import json
import pickle
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prover as P
import evalf

db = pickle.load(open(sys.argv[1], 'rb'))
Pdb = evalf.prep(db)
src = {r['id']: r for r in csv.DictReader(open(sys.argv[2]))}
ids = [l.split(',')[0] for l in open(sys.argv[3]).read().split('\n')[1:] if l.strip()]
viol = nonfin = 0
for cid in ids:
    r = src[cid]
    f = P.parse(r['formule_prefixe'])
    mg, undef, tot = evalf.margin(f, Pdb)
    flag = ''
    if mg > 1e-9:
        viol += 1
        flag = 'VIOLATION'
    if undef:
        nonfin += 1
        flag += ' NONFINITE'
    print(cid, tot, f'{mg:.3e}', undef, flag, r['enonce'])
print(f'checked {len(ids)} statements on {sum(len(b["n"]) for b in Pdb)} graphs: violations={viol} nonfinite={nonfin}')
