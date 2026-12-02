"""Resumable sweep driver.  One worker process (forked) runs the z3 queries; the parent kills and
restarts it if a query exceeds timeout + 15 s wall clock.

usage: sweep.py INDEX OUT.jsonl --status ouverte|conditionnelle [--ids FILE] --timeout MS
                [--tiers csv,new] [--select full|rel|core] [--ints] [--retry-sat-ints]
Each output line: {"id", "status", "core", "ints", "tiers", "select", "time", "transc", "vac"}
"""
import argparse
import csv
import json
import multiprocessing as mp
import os
import sys
import time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prover as P
import lemlib as LL
import z3

# a real graph (n=8, from the database) used for the vacuity check of every proof
PIN_INT = dict(n=8, m=12, rA=8, rad=2, dia=3, D=4, d=2)
PIN_REAL = dict(l1=(3.1041, 3.1042), l2=(2.0222, 2.0224), mu1=(5.8950, 5.8952), mu2=(3.9999, 4.0001), R=(3.9711, 3.9713))


def select(f, tiers, mode):
    lib = [L for L in LL.LEMMAS if L['tier'] in tiers]
    if mode == 'full':
        return lib
    vis = P.visible_vars(f)
    if mode == 'rel':          # lemmas touching a visible variable
        return [L for L in lib if L['vars'] & vis]
    if mode == 'rel2':         # lemmas inside the 1-step closure of the visible variables
        clos = set(vis)
        for L in lib:
            if L['vars'] & vis:
                clos |= L['vars']
        return [L for L in lib if L['vars'] <= clos and L['vars'] & vis] + \
               [L for L in lib if L['tier'] == 'csv' and len(L['vars']) <= 1]
    raise ValueError(mode)


def vacuity(f, core, ints):
    """side constraints + core lemmas must be satisfiable near an actual graph (n=8 example);
    'sat' means the proof did not come from contradictory definitional facts or lemma encodings."""
    V = P.make_vars(False)
    E = P.Encoder(V, False)
    E.transcendental = P.has_transcendental(f)
    E.enc(f[1], {})
    E.enc(f[2], {})
    s = z3.SolverFor('QF_NRA')
    s.set('timeout', 20000)
    for c in E.side:
        s.add(c)
    for name in core:
        s.add(LL.z3_constraint(LL.BY_NAME[name], V))
    for k, v in PIN_INT.items():
        s.add(V[k] == v)
    for k, (a, b) in PIN_REAL.items():
        s.add(V[k] >= z3.RealVal(str(a)), V[k] <= z3.RealVal(str(b)))
    return str(s.check())


def work(task):
    cid, src, tiers, mode, ints, timeout, explicit = task
    t0 = time.time()
    try:
        f = P.parse(src)
        if not P.binder_ok(f):
            return dict(id=cid, status='skip-binder')
    except P.ParseError as ex:
        return dict(id=cid, status='skip-parse', info=str(ex))
    lemmas = [LL.BY_NAME[x] for x in explicit] if explicit else select(f, tiers, mode)
    try:
        st, info = P.attempt(f, lemmas, LL.z3_constraint, ints=ints, timeout=timeout)
    except z3.Z3Exception as ex:
        st, info = 'error', str(ex)
    out = dict(id=cid, status=st, ints=ints, select=mode, tiers=sorted(tiers), nlem=len(lemmas),
               transc=P.has_transcendental(f), time=round(time.time() - t0, 2))
    if st == 'proved':
        # confirm with the core alone (also a robustness check), then vacuity check
        st2, info2 = P.attempt(f, [LL.BY_NAME[x] for x in info], LL.z3_constraint, ints=ints,
                               timeout=max(timeout, 10000))
        out['core'] = info2 if st2 == 'proved' else info
        out['core_confirmed'] = st2 == 'proved'
        out['vac'] = vacuity(f, out['core'], ints)
    elif st == 'sat':
        out['model'] = info
    else:
        out['info'] = str(info)[:100]
    return out


def worker(conn):
    while True:
        task = conn.recv()
        if task is None:
            return
        conn.send(work(task))


class Pool:
    def __init__(self):
        self.start()

    def start(self):
        ctx = mp.get_context('fork')
        self.a, b = ctx.Pipe()
        self.p = ctx.Process(target=worker, args=(b,), daemon=True)
        self.p.start()

    def run(self, task, wall):
        self.a.send(task)
        if self.a.poll(wall):
            return self.a.recv()
        self.p.kill()
        self.p.join()
        self.start()
        return dict(id=task[0], status='killed')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('index')
    ap.add_argument('out')
    ap.add_argument('--status', required=True)
    ap.add_argument('--ids')
    ap.add_argument('--timeout', type=int, default=3000)
    ap.add_argument('--tiers', default='csv,new')
    ap.add_argument('--select', default='full')
    ap.add_argument('--ints', action='store_true')
    ap.add_argument('--retry-sat-ints', action='store_true',
                    help='after a real sat model with non-integral integer atoms, retry with Int vars')
    ap.add_argument('--no-int-retry-unknown', dest='int_retry_unknown', action='store_false')
    a = ap.parse_args()
    tiers = set(a.tiers.split(','))
    rows = [r for r in csv.DictReader(open(a.index)) if r['statut'] == a.status]
    if a.ids:
        want = set(open(a.ids).read().split())
        rows = [r for r in rows if r['id'] in want]
    done = set()
    if os.path.exists(a.out):
        for l in open(a.out):
            done.add(json.loads(l)['id'])
    rows = [r for r in rows if r['id'] not in done]
    print(f'{len(rows)} rows to do', file=sys.stderr, flush=True)
    pool = Pool()
    t0 = time.time()
    cnt = {}
    with open(a.out, 'a') as fh:
        for k, r in enumerate(rows):
            task = (r['id'], r['formule_prefixe'], tiers, a.select, a.ints, a.timeout, None)
            res = pool.run(task, a.timeout / 1000 * 3 + 30)
            if a.retry_sat_ints and res['status'] in ('sat', 'unknown') and not a.ints:
                m = res.get('model') or {}
                nonint = any('/' in m.get(x, '') or '?' in m.get(x, '') for x in P.INT_ATOMS) if m else a.int_retry_unknown
                if nonint:
                    r2 = pool.run((r['id'], r['formule_prefixe'], tiers, a.select, True, a.timeout, None),
                                  a.timeout / 1000 * 3 + 30)
                    if r2['status'] == 'proved':
                        res = r2
                    else:
                        res['int_retry'] = r2['status']
            res.pop('model', None)
            fh.write(json.dumps(res) + '\n')
            fh.flush()
            cnt[res['status']] = cnt.get(res['status'], 0) + 1
            if k % 200 == 0:
                print(k, cnt, round(time.time() - t0), file=sys.stderr, flush=True)
    print('done', cnt, round(time.time() - t0), file=sys.stderr, flush=True)


if __name__ == '__main__':
    main()
