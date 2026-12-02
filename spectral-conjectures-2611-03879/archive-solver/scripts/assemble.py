"""Merge all pass results into proved.csv (+ doubtful.csv, summary on stdout).
A row is listed only if z3 returned unsat (status 'proved') on the negation, the proof was
re-confirmed with its unsat core alone, and the vacuity check (side facts + core lemmas
satisfiable at an actual graph) returned sat."""
import csv
import glob
import json
import os
import sys
import collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lemlib as LL

W = sys.argv[1]
IDX = sys.argv[2]
rows = {r['id']: r for r in csv.DictReader(open(IDX)) if r['statut'] in ('ouverte', 'conditionnelle')}
th = set(r['nom'] for r in csv.DictReader(open(os.path.join(os.path.dirname(IDX), 'lemmes.csv')))
         if r['statut'] == 'théorème')
NEWLY = {'mined_2', 'mined_4', 'mined_6', 'mined_8', 'mined_12', 'mined_13', 'mined_16', 'mined_17', 'mined_19'}
SQEN = {L['name'] for L in LL.LEMMAS if L['tier'] == 'sqen'}

best = {}
doubt = {}
last = {}
for fn in sorted(glob.glob(os.path.join(W, 'results', '*.jsonl'))):
    for l in open(fn):
        r = json.loads(l)
        cid = r['id']
        last.setdefault(cid, []).append(r['status'])
        if r['status'] != 'proved':
            continue
        if not r.get('core_confirmed') or r.get('vac') != 'sat':
            doubt[cid] = (r, os.path.basename(fn))
            continue
        tier = 'conditional on arXiv:2607.18031' if set(r['core']) & SQEN else 'unconditional'
        cand = (0 if tier == 'unconditional' else 1, len(r['core']), r, tier, os.path.basename(fn))
        if cid not in best or cand[:2] < best[cid][:2]:
            best[cid] = cand

with open(os.path.join(W, 'proved.csv'), 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['id', 'old_status', 'enonce', 'lemmas_used', 'tier', 'integrality_used', 'transcendental_encoding',
                'unlocked_without_solver', 'conditionnelle_a', 'pass'])
    for cid in sorted(best, key=int):
        _, _, r, tier, fn = best[cid]
        src = rows[cid]
        unl = ''
        if src['statut'] == 'conditionnelle':
            unl = 'yes' if (set(src['conditionnelle_a'].split()) <= NEWLY and
                            set(src['lemmes_utilises'].split()) <= th | NEWLY) else 'no'
        w.writerow([cid, {'ouverte': 'open', 'conditionnelle': 'conditional'}[src['statut']], src['enonce'],
                    ' '.join(r['core']), tier, 'yes' if r['ints'] else 'no', 'yes' if r['transc'] else 'no',
                    unl, src['conditionnelle_a'], fn])
with open(os.path.join(W, 'doubtful.csv'), 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['id', 'enonce', 'core', 'core_confirmed', 'vac', 'file'])
    for cid, (r, fn) in doubt.items():
        if cid not in best:
            w.writerow([cid, rows[cid]['enonce'], ' '.join(r['core']), r.get('core_confirmed'), r.get('vac'), fn])

# summary
C = collections.Counter()
for cid, (_, _, r, tier, fn) in best.items():
    C[(rows[cid]['statut'], tier)] += 1
unlocked = [cid for cid, r in rows.items() if r['statut'] == 'conditionnelle' and
            set(r['conditionnelle_a'].split()) <= NEWLY and set(r['lemmes_utilises'].split()) <= th | NEWLY]
print('conditional rows unlocked without solver:', len(unlocked),
      ' of which re-proved by z3 here:', sum(1 for c in unlocked if c in best and best[c][3] == 'unconditional'))
for k, v in sorted(C.items()):
    print(k, v)
print('doubtful (proved but not confirmed / vacuity not sat, not listed):',
      sum(1 for c in doubt if c not in best))
attempted = collections.Counter()
for cid, sts in last.items():
    attempted[rows[cid]['statut']] += 1
print('attempted:', dict(attempted))
tr = collections.Counter((rows[c]['statut'], b[2]['transc'], b[2]['ints']) for c, b in best.items())
print('by (status, transcendental, ints):', dict(tr))
