#!/usr/bin/env python3
"""Independent computer checks for the note "Computer-free lemmas for backbite reconfiguration in Ore graphs".

Requirements: Python 3.9+, networkx, and nauty (programs `nauty-geng` and
`nauty-labelg`; on some systems they are called `geng` and `labelg`).

Usage:  python3 verify.py [--quick]      (output goes to stdout)

Conventions.  Vertices are 0..n-1.  A Hamiltonian path is a tuple; a path
and its reversal are identified by storing the orientation whose first
vertex is smaller than its last.  A backbite at the endpoint p_0 with target
p_k (0-based k >= 2, i.e. 1-based k >= 3) adds p_0 p_k and deletes
p_{k-1} p_k, producing p_{k-1} ... p_0 p_k ... p_{n-1}.

Sections
  1. Ore graphs for n <= 8: R(G) built explicitly, components counted.
  2. Statement tests: Reversal Lemma, (L1), (L3) on all Ore graphs, n <= 8.
  3. Proof tests: the proofs of Fact 1, the Reversal Lemma, (L1), (L3)
     executed as algorithms; every step is checked to be a legal backbite.
  4. Transition-level checks of the invariants in the proofs of the
     reduction theorem (kappa) and the Domination Lemma (mu), n <= 7.
  5. The reduction theorem and the Domination Lemma as implications, n <= 8.
  6. Corollary on complements of chordal graphs; explicit R(G) for
     K_{3,3}, K_{4,4}, K_{2,2,2}, K_{3,3,3}.
  7. Side facts and examples.
  8. Certification through the lemmas only (no enumeration of paths).
"""
import itertools
import random
import shutil
import subprocess
import sys
import time
from collections import Counter

import networkx as nx

QUICK = '--quick' in sys.argv
T0 = time.time()


def tool(*names):
    for nm in names:
        if shutil.which(nm):
            return nm
    raise SystemExit('nauty not found: need one of %s' % (names,))


GENG = tool('nauty-geng', 'geng')
LABELG = tool('nauty-labelg', 'labelg')


def say(*a):
    print(*a, flush=True)


def section(title):
    say('\n' + '=' * 78)
    say(title + '   [t=%.0fs]' % (time.time() - T0))
    say('=' * 78)


# ---------------------------------------------------------------- graphs
def geng(n, *args):
    out = subprocess.run([GENG, '-q', *args, str(n)], capture_output=True,
                         text=True, check=True).stdout.split()
    return out


def canon_many(g6s):
    if not g6s:
        return []
    out = subprocess.run([LABELG, '-q'], input='\n'.join(g6s) + '\n',
                         capture_output=True, text=True, check=True).stdout.split()
    assert len(out) == len(g6s)
    return out


def adj_from_g6(s):
    G = nx.from_graph6_bytes(s.encode())
    n = G.number_of_nodes()
    return n, [frozenset(G[v]) for v in range(n)]


def adj_from_edges(n, edges):
    a = [set() for _ in range(n)]
    for u, v in edges:
        a[u].add(v)
        a[v].add(u)
    return [frozenset(s) for s in a]


def g6_of(n, adj, verts=None):
    verts = list(range(n)) if verts is None else list(verts)
    pos = {v: i for i, v in enumerate(verts)}
    G = nx.Graph()
    G.add_nodes_from(range(len(verts)))
    for v in verts:
        for u in adj[v]:
            if u in pos and pos[u] > pos[v]:
                G.add_edge(pos[v], pos[u])
    return nx.to_graph6_bytes(G, header=False).decode().strip()


def is_ore(n, adj, verts=None):
    verts = list(range(n)) if verts is None else list(verts)
    vs = set(verts)
    deg = {v: len(adj[v] & vs) for v in verts}
    m = len(verts)
    for a, b in itertools.combinations(verts, 2):
        if b not in adj[a] and deg[a] + deg[b] < m:
            return False
    return True


def add_edges(adj, extra):
    a = [set(s) for s in adj]
    for u, v in extra:
        a[u].add(v)
        a[v].add(u)
    return [frozenset(s) for s in a]


# ----------------------------------------------------- paths and backbites
def canon(p):
    return p if p[0] < p[-1] else p[::-1]


def ham_paths(adj, verts):
    """All Hamiltonian paths of the subgraph induced on verts (canonical)."""
    verts = list(verts)
    m = len(verts)
    vs = frozenset(verts)
    nb = {v: [u for u in adj[v] if u in vs] for v in verts}
    res = []
    path = []
    used = set()

    def dfs():
        if len(path) == m:
            if path[0] < path[-1]:
                res.append(tuple(path))
            return
        for y in nb[path[-1]]:
            if y not in used:
                used.add(y)
                path.append(y)
                dfs()
                path.pop()
                used.discard(y)

    for s in verts:
        path.append(s)
        used.add(s)
        dfs()
        path.pop()
        used.discard(s)
    return res


def moves(p, adj):
    """All paths obtained from p by one backbite (in the graph adj)."""
    n = len(p)
    out = []
    a = p[0]
    for k in range(2, n):
        if p[k] in adj[a]:
            out.append(p[k - 1::-1] + p[k:])
    q = p[::-1]
    a = q[0]
    for k in range(2, n):
        if q[k] in adj[a]:
            out.append(q[k - 1::-1] + q[k:])
    return out


def bb(p, pivot, target, adj):
    """The backbite bb(pivot, target); checks legality and raises otherwise."""
    if p[0] != pivot:
        assert p[-1] == pivot, 'pivot is not an endpoint'
        p = p[::-1]
    k = p.index(target)
    assert k >= 2, 'k < 3'
    assert target in adj[pivot], 'added edge not in graph'
    return p[k - 1::-1] + p[k:]


def is_path(p, adj):
    return len(set(p)) == len(p) and all(p[i + 1] in adj[p[i]] for i in range(len(p) - 1))


def near(x, y, adj):
    """x == y up to reversal, or one backbite apart."""
    cy = canon(y)
    if canon(x) == cy:
        return True
    return any(canon(m) == cy for m in moves(x, adj))


class UF:
    def __init__(s, n):
        s.p = list(range(n))

    def f(s, x):
        while s.p[x] != x:
            s.p[x] = s.p[s.p[x]]
            x = s.p[x]
        return x

    def u(s, a, b):
        a, b = s.f(a), s.f(b)
        if a != b:
            s.p[a] = b


def components(adj, verts):
    """Returns (paths, comp) where comp maps a canonical path to a component id."""
    paths = ham_paths(adj, verts)
    idx = {p: i for i, p in enumerate(paths)}
    uf = UF(len(paths))
    for p in paths:
        i = idx[p]
        for m in moves(p, adj):
            uf.u(i, idx[canon(m)])
    comp = {p: uf.f(idx[p]) for p in paths}
    return paths, comp


def ncomp(comp):
    return len(set(comp.values()))


def check_seq(seq, adj):
    """Each consecutive pair equal (up to reversal) or one backbite apart."""
    for a, b in zip(seq, seq[1:]):
        assert is_path(a, adj) and is_path(b, adj)
        if not near(a, b, adj):
            return False
    return True


def rotations(x, f, adj):
    """x has adjacent endpoints (x = C - e).  Rotate C until the missing edge
    is f.  Each step is bb(x_{n-1}, x_0)."""
    seq = [x]
    cur = x
    for _ in range(len(x) + 1):
        if {cur[0], cur[-1]} == set(f):
            return seq
        cur = bb(cur, cur[-1], cur[0], adj)
        seq.append(cur)
    raise AssertionError('edge not on cycle')


# ------------------------------------------------- lifts (Lemma L notation)
def positions(adj, w, P):
    """Positions of w in the path P (not containing w): -1 left end, gap i
    between P[i], P[i+1], and len(P)-1 for the right end."""
    pos = []
    if P[0] in adj[w]:
        pos.append(-1)
    for i in range(len(P) - 1):
        if P[i] in adj[w] and P[i + 1] in adj[w]:
            pos.append(i)
    if P[-1] in adj[w]:
        pos.append(len(P) - 1)
    return pos


def lift(P, w, pos):
    if pos == -1:
        return (w,) + P
    if pos == len(P) - 1:
        return P + (w,)
    return P[:pos + 1] + (w,) + P[pos + 1:]


def lifts(adj, w, P):
    return [lift(P, w, q) for q in positions(adj, w, P)]


# ------------------------------------------- the proofs, run as algorithms
STATS = Counter()


def fact1_crossings(P, adj):
    """Indices i (0-based) with P[0] ~ P[i+1] and P[-1] ~ P[i]."""
    return [i for i in range(len(P) - 1) if P[i + 1] in adj[P[0]] and P[i] in adj[P[-1]]]


def case_a(X, Xs, L, al, om, R, adj):
    """(a): X, Xs have adjacent endpoints; C = X + end edge contains
    L al..om R consecutively and Xs is a path of C* = C - L al - om R + L om + al R."""
    s1 = rotations(X, (L, al), adj)
    Z = s1[-1]
    Y = bb(Z, L, om, adj)
    s2 = rotations(Y, (Xs[0], Xs[-1]), adj)
    assert canon(s2[-1]) == canon(Xs)
    return s1 + s2


def reversal(P, a, b, adj, mirrored=False):
    """Proof of the Reversal Lemma.  P = Z1 Z2 Z3, Z2 = P[a..b] (b > a).
    Returns a sequence of paths from P to P* (consecutive ones related by
    a backbite or equal)."""
    n = len(P)
    Ps = P[:a] + P[a:b + 1][::-1] + P[b + 1:]
    if a == 0 and b == n - 1:
        STATS['A:base-full'] += 1
        return [P, Ps]
    if a == 0:
        STATS['A:base'] += 1
        return [P, bb(P, P[a], P[b + 1], adj), Ps]
    if b == n - 1:
        STATS['A:base'] += 1
        return [P, bb(P, P[b], P[a - 1], adj), Ps]
    p, q, L, R, al, om = P[0], P[-1], P[a - 1], P[b + 1], P[a], P[b]
    if q in adj[p]:                                    # (b)
        STATS['A:(b)'] += 1
        return case_a(P, Ps, L, al, om, R, adj)
    for i in fact1_crossings(P, adj):                  # (c1)
        if i <= a - 2 or i >= b + 1:
            STATS['A:(c1)'] += 1
            X = bb(P, p, P[i + 1], adj)
            Xs = bb(Ps, p, Ps[i + 1], adj)
            return [P] + case_a(X, Xs, L, al, om, R, adj) + [Ps]
    if L in adj[q] and al in adj[p]:                   # (c2)
        STATS['A:(c2)'] += 1
        K = bb(P, p, al, adj)
        M1 = bb(Ps, q, L, adj)
        M2 = bb(M1, p, al, adj)
        rot = rotations(K, (M2[0], M2[-1]), adj)
        assert canon(rot[-1]) == canon(M2)
        return [P] + rot + [M1, Ps]
    if L in adj[q] and om in adj[p]:                   # (c2')
        STATS["A:(c2')"] += 1
        K = bb(Ps, p, om, adj)
        M1 = bb(P, q, L, adj)
        M2 = bb(M1, p, om, adj)
        rot = rotations(M2, (K[0], K[-1]), adj)
        assert canon(rot[-1]) == canon(K)
        return [P, M1] + rot + [Ps]
    if R in adj[p] and (om in adj[q] or al in adj[q]) and not mirrored:   # (c3), (c3')
        STATS['A:(c3)->mirror'] += 1
        return reversal(P[::-1], n - 1 - b, n - 1 - a, adj, mirrored=True)
    for t in range(a, b):                              # (c4), p has z_t, z_{t+1}
        if P[t] in adj[p] and P[t + 1] in adj[p]:
            STATS['A:(c4) tuck'] += 1
            Pg = P[1:t + 1] + (p,) + P[t + 1:]
            Psg = Pg[:a - 1] + Pg[a - 1:b + 1][::-1] + Pg[b + 1:]
            M = bb(P, p, P[t + 1], adj)
            Ms = bb(Ps, p, P[t], adj)
            inner = reversal(Pg, a - 1, b, adj)
            assert canon(inner[-1]) == canon(Psg)
            return [P, M] + inner + [Ms, Ps]
    if not mirrored:                                   # (c4) for q: mirror
        STATS['A:(c4) q-mirror'] += 1
        return reversal(P[::-1], n - 1 - b, n - 1 - a, adj, mirrored=True)
    raise AssertionError('Reversal Lemma: no case applies (claim fails)')


def connect_lifts(adj, w, P, i, j):
    """Proof of (L1): a sequence from lift(P,w,i) to lift(P,w,j)."""
    m = len(P)
    A, B = lift(P, w, i), lift(P, w, j)
    if i == j:
        return [A]
    if i > j:
        return connect_lifts(adj, w, P, j, i)[::-1]
    pos = positions(adj, w, P)
    if i == -1 and j == m - 1:
        STATS['L1:ends'] += 1
        return [A, bb(A, P[-1], w, adj)]
    if i == -1:
        STATS['L1:end-gap'] += 1
        return [A, bb(A, w, P[j + 1], adj), B]
    if j == m - 1:      # right end and gap i: mirror
        STATS['L1:end-gap'] += 1
        Pr = P[::-1]
        return connect_lifts(adj, w, Pr, -1, m - 2 - i)[::-1]
    # two gaps
    if -1 in pos:
        return connect_lifts(adj, w, P, i, -1) + connect_lifts(adj, w, P, -1, j)[1:]
    if m - 1 in pos:
        return connect_lifts(adj, w, P, i, m - 1) + connect_lifts(adj, w, P, m - 1, j)[1:]
    STATS['L1:two gaps, ends not in N(w)'] += 1
    ks = [k for k in range(2, m) if P[k] in adj[P[0]] and P[k - 1] in adj[w]]
    assert ks, '(L1): counting step fails'
    k = ks[0]
    Pp = bb(P, P[0], P[k], adj)
    assert Pp[0] == P[k - 1]

    def image(g):
        X = lift(P, w, g)
        Y = bb(X, P[0], P[k], adj)
        if Y[0] == w:
            Q = Y[1:]
            gp = -1
        else:
            t = Y.index(w)
            Q = Y[:t] + Y[t + 1:]
            gp = t - 1 if 0 < t < len(Y) - 1 else (m - 1 if t == len(Y) - 1 else -1)
        if canon(Q) != canon(Pp):
            raise AssertionError('(L1) image is not a lift of the new path')
        if Q != Pp:
            Q = Q[::-1]
            gp = {-1: m - 1, m - 1: -1}.get(gp, m - 2 - gp)
        assert lift(Pp, w, gp) in (Y, Y[::-1])
        return X, Y, gp

    Xi, Yi, gi = image(i)
    Xj, Yj, gj = image(j)
    mid = connect_lifts(adj, w, Pp, gi, gj)
    return [Xi, Yi] + mid + [Yj, Xj]


def make_endpoint(adj, w, P, crossing=None):
    """Proof of (L3): from P (w interior) to a path with w as an endpoint.
    crossing selects which crossing index of Fact 1 to use."""
    e, f = P[0], P[-1]
    t = P.index(w)
    x, y = P[t - 1], P[t + 1]
    if f in adj[e]:
        STATS['L3:e~f'] += 1
        return rotations(P, (x, w), adj)
    i = crossing
    if i == t - 1:
        STATS['L3:crossing at (x,w)'] += 1
        return [P, bb(P, f, x, adj)]
    if i == t:
        STATS['L3:crossing at (w,y)'] += 1
        return [P, bb(P, e, y, adj)]
    STATS['L3:other crossing'] += 1
    X = bb(P, e, P[i + 1], adj)
    return [P] + rotations(X, (x, w), adj)


# ---------------------------------------------------------- data sets
def ore_graphs(n):
    return [g for g in geng(n, '-c') if is_ore(*adj_from_g6(g))]


# ======================================================================
def main():
    say('Independent verification, backbite reconfiguration (arXiv:2610.05068, Conj. 7.8)')
    say('python %s, networkx %s, geng=%s%s' % (sys.version.split()[0], nx.__version__, GENG,
                                               '  [QUICK MODE]' if QUICK else ''))
    NMAX = 7 if QUICK else 8

    # ------------------------------------------------------------ 1
    section('1. Ore graphs: explicit R(G) for n <= %d' % NMAX)
    ORE = {}
    COMP = {}
    for n in range(3, NMAX + 1):
        gs = ore_graphs(n)
        ORE[n] = gs
        bad = 0
        npaths = 0
        for g in gs:
            _, adj = adj_from_g6(g)
            paths, comp = components(adj, range(n))
            COMP[g] = (adj, paths, comp)
            npaths += len(paths)
            if ncomp(comp) != 1:
                bad += 1
                say('   DISCONNECTED:', g, ncomp(comp))
        dirac = sum(1 for g in gs if 2 * min(len(s) for s in adj_from_g6(g)[1]) >= n)
        say('n=%d: %d Ore graphs (%d Dirac), %d Hamiltonian paths in total, R(G) disconnected for %d'
            % (n, len(gs), dirac, npaths, bad))
    if not QUICK:
        say('n=9: number of Ore graphs = %d (count only)' % len(ore_graphs(9)))
        say('n=10: number of graphs with minimum degree >= 5 = %d (count only)'
            % len(geng(10, '-c', '-d5')))

    # ------------------------------------------------------------ 2
    section('2. Statement tests on all Ore graphs, n <= %d (uses R(G) from section 1)' % NMAX)
    say('Note: section 1 found R(G) connected for all these graphs, so these tests cannot fail;')
    say('they are run as stated in the brief, as a consistency check of the code.')
    for n in range(3, NMAX + 1):
        cA = cL1 = cL3 = 0
        failA = failL1 = failL3 = 0
        for g in ORE[n]:
            adj, paths, comp = COMP[g]
            for P in paths:
                cp = comp[P]
                for a in range(n - 1):
                    for b in range(a + 1, n):
                        if a > 0 and P[b] not in adj[P[a - 1]]:
                            continue
                        if b < n - 1 and P[a] not in adj[P[b + 1]]:
                            continue
                        Ps = P[:a] + P[a:b + 1][::-1] + P[b + 1:]
                        cA += 1
                        if comp[canon(Ps)] != cp:
                            failA += 1
            for w in range(n):
                rest = [v for v in range(n) if v != w]
                for Pi in ham_paths(adj, rest):
                    ls = lifts(adj, w, Pi)
                    if len({comp[canon(L)] for L in ls}) > 1:
                        failL1 += 1
                    cL1 += 1
                ends = {comp[P] for P in paths if w in (P[0], P[-1])}
                for P in paths:
                    cL3 += 1
                    if comp[P] not in ends:
                        failL3 += 1
        say('n=%d: Reversal Lemma %d instances, %d failures; L1 %d (w, path of G-w) pairs, %d failures; '
            'L3 %d (w, path) pairs, %d failures' % (n, cA, failA, cL1, failL1, cL3, failL3))

    # ------------------------------------------------------------ 3
    section('3. Proofs executed as algorithms (every step checked as a legal backbite)')
    STATS.clear()
    rng = random.Random(1)
    for n in range(3, NMAX + 1):
        cnt = Counter()
        for g in ORE[n]:
            adj, paths, comp = COMP[g]
            sample = paths if n <= 7 else rng.sample(paths, min(len(paths), 60))
            # Fact 1
            for P in paths:
                if P[-1] not in adj[P[0]]:
                    cr = fact1_crossings(P, adj)
                    assert cr and all(1 <= i <= n - 3 for i in cr), 'Fact 1 fails'
                    X = bb(P, P[0], P[cr[0] + 1], adj)
                    assert X[-1] in adj[X[0]]
                    cnt['Fact 1'] += 1
            # Reversal Lemma
            for P in sample:
                for a in range(n - 1):
                    for b in range(a + 1, n):
                        if a > 0 and P[b] not in adj[P[a - 1]]:
                            continue
                        if b < n - 1 and P[a] not in adj[P[b + 1]]:
                            continue
                        Ps = P[:a] + P[a:b + 1][::-1] + P[b + 1:]
                        seq = reversal(P, a, b, adj)
                        assert canon(seq[0]) == canon(P) and canon(seq[-1]) == canon(Ps)
                        assert check_seq(seq, adj), 'illegal step in Reversal Lemma'
                        cnt['Reversal'] += 1
            # (L1), (L3)
            for w in range(n):
                rest = [v for v in range(n) if v != w]
                Pis = ham_paths(adj, rest)
                if n == 8:
                    Pis = rng.sample(Pis, min(len(Pis), 40))
                for Pi in Pis:
                    pos = positions(adj, w, Pi)
                    for i, j in itertools.combinations(pos, 2):
                        seq = connect_lifts(adj, w, Pi, i, j)
                        assert canon(seq[0]) == canon(lift(Pi, w, i))
                        assert canon(seq[-1]) == canon(lift(Pi, w, j))
                        assert check_seq(seq, adj), 'illegal step in L1'
                        cnt['L1'] += 1
                for P in sample:
                    if w in (P[0], P[-1]):
                        continue
                    crs = [None] if P[-1] in adj[P[0]] else fact1_crossings(P, adj)
                    for c in crs:
                        seq = make_endpoint(adj, w, P, c)
                        assert seq[-1][0] == w or seq[-1][-1] == w
                        assert check_seq(seq, adj), 'illegal step in L3'
                        cnt['L3'] += 1
        say('n=%d%s: %s' % (n, ' (sampled paths)' if n == 8 else ' (all paths)',
                            ', '.join('%s %d' % kv for kv in sorted(cnt.items()))))
    # larger graphs, random paths
    big = []
    for k in (4, 5, 6):
        big.append(('K_{%d,%d}' % (k, k), nx.complete_bipartite_graph(k, k)))
    big.append(('Circ(12;1,2,3)', nx.circulant_graph(12, [1, 2, 3])))
    big.append(('Circ(10;1,3,5)', nx.circulant_graph(10, [1, 3, 5])))
    big.append(('K_{3,3,3}', nx.complete_multipartite_graph(3, 3, 3)))
    for name, Gx in big:
        n = Gx.number_of_nodes()
        adj = [frozenset(Gx[v]) for v in range(n)]
        assert is_ore(n, adj)
        c = 0
        for trial in range(150):
            # random Hamiltonian path by random walk of backbites from a known one
            P = random_ham_path(adj, n, rng)
            for _ in range(30):
                a = rng.randrange(n - 1)
                b = rng.randrange(a + 1, n)
                if (a > 0 and P[b] not in adj[P[a - 1]]) or (b < n - 1 and P[a] not in adj[P[b + 1]]):
                    continue
                seq = reversal(P, a, b, adj)
                assert check_seq(seq, adj)
                c += 1
            w = rng.randrange(n)
            if w not in (P[0], P[-1]):
                crs = [None] if P[-1] in adj[P[0]] else fact1_crossings(P, adj)
                for cc in crs:
                    assert check_seq(make_endpoint(adj, w, P, cc), adj)
            t = P.index(w)
            if 0 < t < n - 1 and P[t + 1] in adj[P[t - 1]]:
                Pi = P[:t] + P[t + 1:]
                pos = positions(adj, w, Pi)
                for i, j in itertools.combinations(pos, 2):
                    assert check_seq(connect_lifts(adj, w, Pi, i, j), adj)
        say('%s (n=%d): %d random reversal instances, all steps legal' % (name, n, c))
    say('Branches exercised: ' + ', '.join('%s %d' % kv for kv in sorted(STATS.items())))

    # ------------------------------------------------------------ 4
    section('4. Transition-level checks of kappa (reduction theorem) and mu (Domination Lemma), n <= 7')
    say('Each transition is checked against the local witness the proof gives (one backbite, or')
    say('equality, between the stated representatives); no global component information is used.')
    for n in range(3, 8):
        tB = Counter()
        tC = Counter()
        instB = instC = 0
        for g in ORE[n]:
            adj = COMP[g][0]
            deg = [len(s) for s in adj]
            for w in range(n):
                if 2 * deg[w] < n:
                    continue
                rest = tuple(v for v in range(n) if v != w)
                for x in adj[w]:
                    cand = sorted(adj[w] - adj[x] - {x})
                    for r in range(len(cand) + 1):
                        for Y in itertools.combinations(cand, r):
                            if len(Y) >= 2 and 2 * deg[x] < n:
                                continue
                            instB += 1
                            check_B(n, adj, w, x, set(Y), rest, tB)
            for u in range(n):
                for v in range(n):
                    if u == v or v in adj[u] or 2 * deg[v] < n or not adj[v] <= adj[u]:
                        continue
                    instC += 1
                    check_C(n, adj, u, v, tC)
        say('n=%d: reduction theorem: %d (G,w,x,Y) instances, transitions by type: %s'
            % (n, instB, dict(sorted(tB.items()))))
        say('      Domination Lemma: %d (G,u,v) instances, transitions by type: %s'
            % (instC, dict(sorted(tC.items()))))

    # ------------------------------------------------------------ 5
    section('5. Reduction theorem and Domination Lemma as implications, n <= %d' % NMAX)
    conn_small = {}
    for m in range(2, NMAX):
        gs = geng(m, '-c')
        cs = canon_many(gs)
        for g, c in zip(gs, cs):
            nn, adj = adj_from_g6(g)
            paths, comp = components(adj, range(nn)) if nn >= 2 else ([], {})
            conn_small[c] = (len(paths) > 0 and ncomp(comp) == 1)
    ore_canon = {}
    for n in range(3, NMAX + 1):
        cs = canon_many(ORE[n])
        for g, c in zip(ORE[n], cs):
            ore_canon[c] = ncomp(COMP[g][2]) == 1
    for n in range(4, NMAX + 1):
        insts = []
        for g in ORE[n]:
            adj = COMP[g][0]
            deg = [len(s) for s in adj]
            for w in range(n):
                if 2 * deg[w] < n:
                    continue
                rest = [v for v in range(n) if v != w]
                for x in adj[w]:
                    cand = sorted(adj[w] - adj[x] - {x})
                    for r in range(len(cand) + 1):
                        for Y in itertools.combinations(cand, r):
                            if len(Y) >= 2 and 2 * deg[x] < n:
                                continue
                            Hp = add_edges(adj, [(x, y) for y in Y])
                            insts.append((g, g6_of(n, Hp, rest)))
        cs = canon_many([h for _, h in insts])
        prem = sum(1 for c in cs if conn_small.get(c, False))
        concl_fail = sum(1 for (g, _), c in zip(insts, cs)
                         if conn_small.get(c, False) and ncomp(COMP[g][2]) != 1)
        say('n=%d reduction theorem: %d instances, premise R(H+) connected in %d, '
            'premise true and conclusion false in %d' % (n, len(insts), prem, concl_fail))
        insts = []
        for g in ORE[n]:
            adj = COMP[g][0]
            deg = [len(s) for s in adj]
            for u in range(n):
                for v in range(n):
                    if u != v and v not in adj[u] and 2 * deg[v] >= n and adj[v] <= adj[u]:
                        insts.append((g, g6_of(n, add_edges(adj, [(u, v)]))))
        cs = canon_many([h for _, h in insts])
        prem = sum(1 for c in cs if ore_canon.get(c, False))
        fail = sum(1 for (g, _), c in zip(insts, cs) if ore_canon.get(c) and ncomp(COMP[g][2]) != 1)
        say('n=%d Domination Lemma: %d instances, premise true in %d, premise true and conclusion false in %d'
            % (n, len(insts), prem, fail))
    say('VACUITY: R(G) is connected for every Ore graph with n <= %d (section 1), so the conclusion' % NMAX)
    say('holds in every instance and these implication tests cannot fail.  Sections 3-4 are the')
    say('meaningful checks of the proofs.')

    # ------------------------------------------------------------ 6
    section('6. Complement-chordal corollary')
    for name, Gx in [('K_{3,3}', nx.complete_bipartite_graph(3, 3)),
                     ('K_{4,4}', nx.complete_bipartite_graph(4, 4)),
                     ('K_{2,2,2}', nx.complete_multipartite_graph(2, 2, 2)),
                     ('K_{3,3,3}', nx.complete_multipartite_graph(3, 3, 3))]:
        n = Gx.number_of_nodes()
        adj = [frozenset(Gx[v]) for v in range(n)]
        paths, comp = components(adj, range(n))
        steps = domination_chain(n, adj)
        say('%s: %d Hamiltonian paths, R(G) has %d component(s); domination chain to K_%d: %d steps, all '
            'hypotheses checked' % (name, len(paths), ncomp(comp), n, steps))
    for n in range(4, 11 if not QUICK else 9):
        tot = 0
        for g in geng(n, '-c', '-d%d' % ((n + 1) // 2)):
            nn, adj = adj_from_g6(g)
            Gc = nx.complement(nx.from_graph6_bytes(g.encode()))
            if nx.is_chordal(Gc):
                domination_chain(n, adj)
                tot += 1
        say('n=%d: %d graphs with min degree >= n/2 and chordal complement; domination chain to K_n '
            'valid for all' % (n, tot))

    # ------------------------------------------------------------ 7
    section('7. Side facts and examples')
    for g6 in ['IpSAHG@Ag', 'KhEGGCPGG?oP']:
        n, adj = adj_from_g6(g6)
        paths, comp = components(adj, range(n))
        sizes = sorted(Counter(comp.values()).values())
        say('%s: n=%d, min degree %d, Hamiltonian=%s, %d paths, component sizes %s'
            % (g6, n, min(len(s) for s in adj), any(P[-1] in adj[P[0]] for P in paths), len(paths), sizes))
        if g6.startswith('K'):
            cyc = {}
            for P in paths:
                if P[-1] in adj[P[0]]:
                    e = frozenset(frozenset((P[i], P[(i + 1) % n])) for i in range(n))
                    cyc.setdefault(e, set()).add(comp[P])
            say('   Hamiltonian cycles: %d; their components: %s'
                % (len(cyc), sorted(tuple(sorted(s)) for s in cyc.values())))
    n, adj = adj_from_g6('F?zew')
    for (u, v), lab in [((2, 6), '0-based (2,6)'), ((1, 5), '1-based (2,6)')]:
        if v in adj[u]:
            say('F?zew: %s is already an edge' % lab)
            continue
        _, c0 = components(adj, range(n))
        _, c1 = components(add_edges(adj, [(u, v)]), range(n))
        say('F?zew (Ore: %s, degrees %s), uv = %s: R(G) %d component(s), R(G+uv) %d component(s)'
            % (is_ore(n, adj), [len(s) for s in adj], lab, ncomp(c0), ncomp(c1)))
    # 3-rotation of arcs
    bad = 0
    tot = 0
    for n in range(3, 10):
        for l1 in range(1, n):
            for l2 in range(1, n - l1):
                l3 = n - l1 - l2
                A1, A2, A3 = tuple(range(l1)), tuple(range(l1, l1 + l2)), tuple(range(l1 + l2, n))
                C1 = A1 + A2 + A3
                C2 = A1 + A3 + A2
                E = [(C1[i], C1[(i + 1) % n]) for i in range(n)] + [(C2[i], C2[(i + 1) % n]) for i in range(n)]
                adj = adj_from_edges(n, E)
                p1 = {canon(C1[i:] + C1[:i]) for i in range(n)} | {canon((C1[i:] + C1[:i])[::-1]) for i in range(n)}
                p2 = {canon(C2[i:] + C2[:i]) for i in range(n)} | {canon((C2[i:] + C2[:i])[::-1]) for i in range(n)}
                frontier = set(p1)
                seen = set(p1)
                for d in range(3):
                    nxt = set()
                    for P in frontier:
                        for m in moves(P, adj):
                            cm = canon(m)
                            if cm not in seen:
                                seen.add(cm)
                                nxt.add(cm)
                    frontier = nxt
                tot += 1
                if not (seen & p2):
                    bad += 1
    say('3-rotation A1A2A3 -> A1A3A2 within 3 backbites in the graph C u C\': %d arc splits (n<=9), %d failures'
        % (tot, bad))
    # irreducibility of the two n=18 examples
    for g6 in ['QU^rPkroelHJqTA|avLpdzLQdMo', 'Q|drteZBrWadqNpTcxidhA^VkAw']:
        n, adj = adj_from_g6(g6)
        say('%s: n=%d, degrees %s, Ore %s; reductions to an Ore graph available: %s'
            % (g6, n, sorted(set(len(s) for s in adj)), is_ore(n, adj), reductions_to_ore(n, adj)))

    # ------------------------------------------------------------ 8
    section('8. Certification through the lemmas only')
    certify_all(9 if not QUICK else 7)
    say('\nTotal time %.0fs' % (time.time() - T0))


def random_ham_path(adj, n, rng):
    while True:
        start = rng.randrange(n)
        P = [start]
        used = {start}
        ok = True
        while len(P) < n:
            c = [u for u in adj[P[-1]] if u not in used]
            if not c:
                ok = False
                break
            u = rng.choice(c)
            P.append(u)
            used.add(u)
        if ok:
            P = tuple(P)
            for _ in range(50):
                P = rng.choice(moves(P, adj))
            return P


# ---------------------------------------------------- section 4 helpers
def check_B(n, adj, w, x, Y, rest, tally):
    virt = {frozenset((x, y)) for y in Y}
    Hp = add_edges(adj, [(x, y) for y in Y])
    deg = [len(s) for s in adj]
    restx = [v for v in range(n) if v != x]

    def typ(P):
        vs = [i for i in range(len(P) - 1) if frozenset((P[i], P[i + 1])) in virt]
        return len(vs), vs

    def up_w(P, vs):            # type 1: insert w in the virtual edge
        i = vs[0]
        return P[:i + 1] + (w,) + P[i + 1:]

    def ren(P):                 # type 2: rename x to w
        return tuple(w if v == x else v for v in P)

    for P in ham_paths(Hp, rest):
        t, vs = typ(P)
        for Q in moves(P, Hp):
            s, ws = typ(Q)
            key = '%d->%d' % (t, s)
            ok = False
            if (t, s) == (0, 0):
                LP, LQ = lifts(adj, w, P), lifts(adj, w, Q)
                assert len(LP) >= 2 and len(LQ) >= 2
                ok = any(near(A, B, adj) for A in LP for B in LQ)
            elif (t, s) in ((0, 1), (1, 0)):
                P0, P1, v1 = (P, Q, ws) if t == 0 else (Q, P, vs)
                ok = any(near(A, up_w(P1, v1), adj) for A in lifts(adj, w, P0))
            elif (t, s) == (1, 1):
                ok = near(up_w(P, vs), up_w(Q, ws), adj)
            elif (t, s) in ((1, 2), (2, 1)):
                P1, v1, P2 = (P, vs, Q) if t == 1 else (Q, ws, P)
                A = up_w(P1, v1)
                B = ren(P2)
                assert len(positions(adj, x, B)) >= 2
                ok = any(near(A, C, adj) for C in lifts(adj, x, B))
                if not ok and x in (A[0], A[-1]):
                    Xi = A[1:] if A[0] == x else A[:-1]
                    ok = near(Xi, B, adj) and len(positions(adj, x, Xi)) >= 2
                    key += ' (via L2 for x)'
            elif (t, s) == (2, 2):
                B1, B2 = ren(P), ren(Q)
                ok = near(B1, B2, adj) and len(positions(adj, x, B1)) >= 2 and len(positions(adj, x, B2)) >= 2
            else:
                raise AssertionError('impossible transition %s' % key)
            if not ok:
                raise AssertionError('kappa check fails: %s %s %s' % (key, P, Q))
            tally[key] += 1


def check_C(n, adj, u, v, tally):
    Gp = add_edges(adj, [(u, v)])
    restv = [z for z in range(n) if z != v]

    def rep(P):
        t = P.index(v)
        nbrs = {P[t - 1] if t > 0 else None, P[t + 1] if t < n - 1 else None}
        if u in nbrs:
            Pi = P[:t] + P[t + 1:]
            assert is_path(Pi, adj), 'removing v does not leave a path of G - v'
            return ('lam', Pi)
        return ('path', P)

    for P in ham_paths(Gp, range(n)):
        rp = rep(P)
        for Q in moves(P, Gp):
            rq = rep(Q)
            if rp[0] == 'lam' and rq[0] == 'lam':
                key = 'uv kept'
                Pi, Qi = rp[1], rq[1]
                ok = near(Pi, Qi, adj) and len(positions(adj, v, Pi)) >= 2 and len(positions(adj, v, Qi)) >= 2
            elif rp[0] == 'path' and rq[0] == 'path':
                key = 'no uv'
                ok = near(P, Q, adj)
            else:
                key = 'uv deleted/added'
                Pi, R = (rp[1], Q) if rp[0] == 'lam' else (rq[1], P)
                ok = any(near(A, R, adj) for A in lifts(adj, v, Pi))
                if not ok and v in (R[0], R[-1]):
                    Xi = R[1:] if R[0] == v else R[:-1]
                    ok = near(Xi, Pi, adj) and len(positions(adj, v, Xi)) >= 2
                    key += ' (via L2)'
            if not ok:
                raise AssertionError('mu check fails %s %s' % (P, Q))
            tally[key] += 1


# ---------------------------------------------------- section 6 helpers
def domination_chain(n, adj):
    """Corollary: add complement edges at simplicial vertices of the
    complement until K_n; check the Domination Lemma's hypotheses each time."""
    adj = [set(s) for s in adj]
    steps = 0
    while True:
        comp = nx.Graph()
        comp.add_nodes_from(range(n))
        comp.add_edges_from((a, b) for a in range(n) for b in range(a + 1, n) if b not in adj[a])
        if comp.number_of_edges() == 0:
            return steps
        assert nx.is_chordal(comp), 'complement no longer chordal'
        u = next(z for z in range(n) if comp.degree(z) > 0 and
                 all(comp.has_edge(a, b) for a, b in itertools.combinations(comp[z], 2)))
        v = next(iter(comp[u]))
        fadj = [frozenset(s) for s in adj]
        assert is_ore(n, fadj) and adj[v] <= adj[u] and 2 * len(adj[v]) >= n
        adj[u].add(v)
        adj[v].add(u)
        steps += 1


# ---------------------------------------------------- section 7 helpers
def reductions_to_ore(n, adj):
    deg = [len(s) for s in adj]
    found = []
    for u in range(n):
        for v in range(n):
            if u != v and v not in adj[u] and 2 * deg[v] >= n and adj[v] <= adj[u]:
                found.append(('Dom', u, v))
    for w in range(n):
        if 2 * deg[w] < n:
            continue
        rest = [z for z in range(n) if z != w]
        for x in adj[w]:
            cand = sorted(adj[w] - adj[x] - {x})
            Ys = [()] + [(y,) for y in cand]
            if 2 * deg[x] >= n and len(cand) >= 2:
                Ys.append(tuple(cand))
            for Y in Ys:
                if is_ore(n, add_edges(adj, [(x, y) for y in Y]), rest):
                    found.append(('B', w, x, Y))
    return found if found else 'none'


# ---------------------------------------------------- section 8
def has_sq_path(n, adj):
    order = []
    used = set()

    def rec():
        if len(order) == n:
            return True
        if not order:
            cand = range(n)
        elif len(order) == 1:
            cand = adj[order[-1]]
        else:
            cand = adj[order[-1]] & adj[order[-2]]
        for z in cand:
            if z not in used:
                used.add(z)
                order.append(z)
                if rec():
                    return True
                order.pop()
                used.discard(z)
        return False

    return rec()


def restrict(adj, rest):
    pos = {v: i for i, v in enumerate(rest)}
    return [frozenset(pos[u] for u in adj[v] if u in pos) for v in rest]


def certify_all(NMAX):
    """certified(G), for G Ore: G has a spanning squared path (Theorem 1.1),
    or a Domination step leads to a certified graph, or a reduction step
    (Lift, Lift+, general Y) leads to a certified Ore graph on n-1 vertices.
    Three rule sets are compared."""
    for mode in ('Lift+Dom', 'Lift+Lift++Dom', 'all'):
        cert = set()                      # canonical g6 of certified Ore graphs
        for n in range(3, NMAX + 1):
            gs = ore_graphs(n)
            cs = canon_many(gs)
            data = sorted(zip(gs, cs), key=lambda t: -sum(len(s) for s in adj_from_g6(t[0])[1]))
            miss = []
            via = Counter()
            for g, c in data:
                _, adj = adj_from_g6(g)
                if has_sq_path(n, adj):
                    cert.add(c)
                    via['squared path'] += 1
                    continue
                deg = [len(s) for s in adj]
                cands = []
                for u in range(n):
                    for v in range(n):
                        if u != v and v not in adj[u] and 2 * deg[v] >= n and adj[v] <= adj[u]:
                            cands.append(('Dom', add_edges(adj, [(u, v)]), None))
                for w in range(n):
                    if 2 * deg[w] < n:
                        continue
                    rest = [z for z in range(n) if z != w]
                    cands.append(('Lift', adj, rest))
                    for x in adj[w]:
                        cand = sorted(adj[w] - adj[x] - {x})
                        if mode != 'Lift+Dom':
                            for y in cand:
                                cands.append(('Lift+', add_edges(adj, [(x, y)]), rest))
                        if mode == 'all' and 2 * deg[x] >= n:
                            for r in range(2, len(cand) + 1):
                                for Y in itertools.combinations(cand, r):
                                    cands.append(('Y>=2', add_edges(adj, [(x, y) for y in Y]), rest))
                ok = None
                g6s = []
                kinds = []
                for kind, A, rest in cands:
                    if ok is None and has_sq_path(n if rest is None else n - 1,
                                                  A if rest is None else restrict(A, rest)):
                        ok = kind + ' (to squared path)'
                    if rest is None:
                        g6s.append(g6_of(n, A))
                        kinds.append(kind)
                    elif is_ore(n, A, rest):
                        g6s.append(g6_of(n, A, rest))
                        kinds.append(kind)
                for kind, cc in zip(kinds, [] if ok else canon_many(g6s)):
                    if cc in cert:
                        ok = kind
                        break
                if ok:
                    cert.add(c)
                    via[ok] += 1
                else:
                    miss.append(g)
            say('[%s] n=%d: %d Ore graphs, certified %d (%s), not certified %d%s'
                % (mode, n, len(gs), len(gs) - len(miss), dict(via), len(miss),
                   (': ' + ' '.join(miss[:12])) if miss else ''))


if __name__ == '__main__':
    main()
