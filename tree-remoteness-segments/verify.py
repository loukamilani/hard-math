#!/usr/bin/env python3
"""
Independent computer checks for the note on Conjecture 4.4 of arXiv:2611.27685
(remoteness-minimising trees with a given segment sequence).

Every tree below is built explicitly as a graph (each segment of length L is a
path of L edges), its segment sequence and number of branch vertices are read
back from the graph, and transmissions are computed by breadth-first search.
No closed formula for transmissions is used in any comparison.

Requirements: Python 3, networkx, and nauty's gentreeg (Debian/Ubuntu package
`nauty`, binary `nauty-gentreeg`; set GENTREEG=/path/to/gentreeg otherwise).

Usage:  python3 verify.py [--quick]
--quick shrinks the exhaustive ranges (for a fast smoke test).
"""
import itertools
import os
import random
import subprocess
import sys
import time
from collections import Counter, deque

import networkx as nx

QUICK = "--quick" in sys.argv
GENTREEG = os.environ.get("GENTREEG", "nauty-gentreeg")
FAILS = []


def say(*a):
    print(*a, flush=True)


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        say("  FAIL:", msg)


# ---------------------------------------------------------------- trees

def build(nskel, edges, lengths):
    """Adjacency lists of the tree obtained from a skeleton (nodes 0..nskel-1,
    list of edges) by replacing edge i with a path of lengths[i] edges."""
    adj = [[] for _ in range(nskel)]
    for (u, v), L in zip(edges, lengths):
        prev = u
        for _ in range(L - 1):
            w = len(adj)
            adj.append([])
            adj[prev].append(w)
            adj[w].append(prev)
            prev = w
        adj[prev].append(v)
        adj[v].append(prev)
    return adj


def spine(pends, internals):
    """Skeleton of the tree whose branch vertices b0..b(h-1) lie on a path,
    joined by internal segments `internals`, with pendant segments pends[i]
    at b_i. Returns (nskel, edges, lengths, reps) where reps lists one leaf
    per (branch vertex, pendant length) class."""
    h = len(pends)
    edges, lengths, reps, seen = [], [], [], set()
    nxt = h
    for i in range(h - 1):
        edges.append((i, i + 1))
        lengths.append(internals[i])
    for i, P in enumerate(pends):
        for p in P:
            edges.append((i, nxt))
            lengths.append(p)
            if (i, p) not in seen:
                seen.add((i, p))
                reps.append(nxt)
            nxt += 1
    return nxt, edges, lengths, reps


def trans(adj, s):
    """Transmission (sum of distances) of vertex s, by BFS."""
    dist = [-1] * len(adj)
    dist[s] = 0
    dq = deque([s])
    tot = 0
    while dq:
        x = dq.popleft()
        d = dist[x] + 1
        for y in adj[x]:
            if dist[y] < 0:
                dist[y] = d
                tot += d
                dq.append(y)
    return tot


def leaves(adj):
    return [v for v in range(len(adj)) if len(adj[v]) == 1]


def maxsigma(adj, sources=None):
    """Max transmission. Default: BFS from every leaf (outposts are leaves,
    Obs. 2.7 of the paper; re-checked on all small trees in part 5)."""
    if sources is None:
        sources = leaves(adj)
    return max(trans(adj, s) for s in sources)


def maxsigma_all(adj):
    return max(trans(adj, s) for s in range(len(adj)))


def segments_exact(adj):
    ends = [v for v in range(len(adj)) if len(adj[v]) != 2]
    segs = []
    seen = set()
    for x in ends:
        for y in adj[x]:
            prev, cur, L = x, y, 1
            while len(adj[cur]) == 2:
                a, b = adj[cur]
                prev, cur = cur, (b if a == prev else a)
                L += 1
            key = frozenset([(x, y), (cur, prev)])
            if key not in seen:
                seen.add(key)
                segs.append(L)
    h = sum(1 for v in range(len(adj)) if len(adj[v]) >= 3)
    return sorted(segs, reverse=True), h


def canon(adj):
    """Canonical string of an unrooted tree (AHU encoding rooted at centre)."""
    n = len(adj)
    deg = [len(a) for a in adj]
    layer = [v for v in range(n) if deg[v] <= 1]
    rem = n
    removed = [False] * n
    while rem > 2:
        rem -= len(layer)
        nl = []
        for v in layer:
            removed[v] = True
            for w in adj[v]:
                if not removed[w]:
                    deg[w] -= 1
                    if deg[w] == 1:
                        nl.append(w)
        layer = nl
    centres = [v for v in range(n) if not removed[v]]

    def enc(root):
        parent = [-1] * n
        order = [root]
        parent[root] = root
        for x in order:
            for y in adj[x]:
                if parent[y] < 0:
                    parent[y] = x
                    order.append(y)
        code = [None] * n
        for x in reversed(order):
            code[x] = "(" + "".join(sorted(code[y] for y in adj[x] if parent[y] == x and y != root)) + ")"
        return code[root]

    return min(enc(c) for c in centres)


# ------------------------------------------------- the trees with h <= 2

def submultisets(items):
    c = sorted(Counter(items).items())
    vals = [v for v, _ in c]
    for choice in itertools.product(*[range(m + 1) for _, m in c]):
        A = []
        for v, t in zip(vals, choice):
            A += [v] * t
        B = []
        for (v, m), t in zip(c, choice):
            B += [v] * (m - t)
        yield tuple(sorted(A, reverse=True)), tuple(sorted(B, reverse=True))


def le2_trees(D):
    """All D-trees with at most two branch vertices, up to isomorphism:
    the star, and for every value s used as the internal segment, every split
    of the other segments into two sides of size >= 2."""
    D = sorted(D, reverse=True)
    out = [("star", [D], [])]
    for s in sorted(set(D), reverse=True):
        rest = list(D)
        rest.remove(s)
        seen = set()
        for A, B in submultisets(rest):
            if len(A) < 2 or len(B) < 2:
                continue
            key = tuple(sorted([A, B]))
            if key in seen:
                continue
            seen.add(key)
            out.append(("double", [list(A), list(B)], [s]))
    return out


def eval_spine(pends, internals, D=None, reps_only=True):
    nskel, edges, lengths, reps = spine(pends, internals)
    adj = build(nskel, edges, lengths)
    if D is not None:
        sg, h = segments_exact(adj)
        check(sg == sorted(D, reverse=True), "segment sequence mismatch %r %r" % (pends, internals))
        check(h == len(pends), "branch count mismatch %r %r" % (pends, internals))
    return maxsigma(adj, reps if reps_only else None), adj


def best_le2(D):
    best, arg, cnt = None, None, 0
    for kind, pends, ints in le2_trees(D):
        cnt += 1
        M, _ = eval_spine(pends, ints, D)
        if best is None or M < best:
            best, arg = M, (kind, pends, ints)
    return best, arg, cnt


def fmt(L):
    c = Counter(L)
    parts = []
    for v in sorted(c, reverse=True):
        parts.append(str(v) if c[v] == 1 else "%d^%d" % (v, c[v]))
    return "(" + ",".join(parts) + ")"


def fmt_tree(pends, ints):
    s = "{" + ",".join(map(str, pends[0])) + "}"
    for i, L in enumerate(ints):
        s += " -%d- {%s}" % (L, ",".join(map(str, pends[i + 1])))
    return s


# ------------------------------------------------- skeletons via gentreeg

def skeletons(k):
    """Series-reduced trees (no vertex of degree 2) with k edges."""
    out = subprocess.run([GENTREEG, "-q", str(k + 1)], capture_output=True, check=True).stdout
    res = []
    for line in out.split():
        G = nx.from_sparse6_bytes(line)
        if all(d != 2 for _, d in G.degree()):
            res.append(sorted(G.edges()))
    return res


def all_D_trees(D):
    """Every (skeleton, assignment of lengths to skeleton edges) for D."""
    k = len(D)
    for sk in skeletons(k):
        for perm in set(itertools.permutations(D)):
            yield sk, perm


# ====================================================================== parts

def part0():
    say("=" * 78)
    say("PART 0. The worked example in Section 4 of the paper (it reports 79 < 85 for D = (10,1,1,1,1))")
    for D in ([10, 1, 1, 1, 1], [9, 1, 1, 1, 1]):
        vals = []
        for kind, pends, ints in le2_trees(D):
            M, adj = eval_spine(pends, ints, D)
            check(M == maxsigma_all(adj), "part 0 leaf max")
            vals.append("%s: %d" % (fmt_tree(pends, ints), M))
        say("  D=%s  max transmissions: %s" % (fmt(D), "; ".join(vals)))


def part1():
    say("=" * 78)
    say("PART 1. D* = (622,399,47,13,13,1,1,1)")
    D = [622, 399, 47, 13, 13, 1, 1, 1]
    say("  n =", sum(D) + 1)
    pends, ints = [[13, 13], [47], [1, 1, 1]], [622, 399]
    M3, adj = eval_spine(pends, ints, D)
    Mall = maxsigma_all(adj)
    G = nx.Graph([(u, v) for u in range(len(adj)) for v in adj[u] if u < v])
    Mnx = max(sum(nx.single_source_shortest_path_length(G, v).values()) for v in G)
    say("  three-branch tree T* =", fmt_tree(pends, ints))
    say("  max transmission of T*: leaves %d, all vertices %d, networkx %d (claimed 569439)" % (M3, Mall, Mnx))
    check(M3 == Mall == Mnx == 569439, "T* value")
    best, arg, cnt = best_le2(D)
    say("  trees with <= 2 branch vertices (star + all double stars): %d" % cnt)
    say("  minimum max transmission among them: %d (claimed 569540), attained by %s" % (best, fmt_tree(arg[1], arg[2])))
    check(best == 569540, "D* <=2 value")
    check(M3 < best, "D* not a counterexample")
    say("  gap in max transmission: %d" % (best - M3))

    say("  -- exhaustive: all skeletons with 8 edges and all length assignments")
    t0 = time.time()
    sks = skeletons(len(D))
    say("  series-reduced skeletons with 8 edges: %d" % len(sks))
    byh = {}
    minimisers = []
    total = 0
    best_all = None
    for sk, perm in all_D_trees(D):
        total += 1
        adj = build(len(sk) + 1, sk, perm)
        sg, h = segments_exact(adj)
        check(sg == sorted(D, reverse=True), "enumerated tree has wrong D")
        M = maxsigma(adj)
        byh[h] = min(byh.get(h, M), M)
        if best_all is None or M < best_all:
            best_all, minimisers = M, [adj]
        elif M == best_all:
            minimisers.append(adj)
    cs = {canon(a) for a in minimisers}
    _, adjT = eval_spine(pends, ints, D)
    say("  labelled (skeleton, assignment) pairs: %d" % total)
    say("  minimum max transmission by number of branch vertices h: %s" % dict(sorted(byh.items())))
    say("  global minimum %d; minimising pairs %d; isomorphism classes %d; equal to T*: %s"
        % (best_all, len(minimisers), len(cs), cs == {canon(adjT)}))
    check(best_all == M3 and cs == {canon(adjT)}, "T* is not the unique minimiser")
    say("  (%.0fs)" % (time.time() - t0))


TABLE = [
    # D, pends, internals, claimed T, claimed <=2, source
    ([336, 193, 27, 10, 10, 1, 1, 1], [[10, 10], [27], [1] * 3], [336, 193], 157045, 157046, "study8677 (n=580)"),
    ([163, 67, 14, 10, 10] + [1] * 4, [[10, 10], [14], [1] * 4], [163, 67], 32589, 32590, ""),
    ([200, 93, 23, 13, 13] + [1] * 4, [[13, 13], [23], [1] * 4], [200, 93], 53635, 53662, ""),
    ([72, 43, 32, 7, 7, 7] + [1] * 4, [[7, 7, 7], [32], [1] * 4], [72, 43], 11248, 11249, ""),
    ([56, 27, 23, 8, 8, 8] + [1] * 5, [[8, 8, 8], [23], [1] * 5], [56, 27], 6622, 6623, ""),
    ([52, 21, 19, 9, 9, 9] + [1] * 6, [[9, 9, 9], [19], [1] * 6], [52, 21], 5526, 5528, ""),
    ([50, 21, 10, 10, 9, 9, 9] + [1] * 6, [[9, 9, 9], [10, 10], [1] * 6], [50, 21], 5268, 5270, "study8677 (n=125)"),
    ([61, 19, 17, 11, 11, 11] + [1] * 8, [[11] * 3, [17], [1] * 8], [61, 19], 6699, 6704, ""),
    ([65, 19, 17, 12, 12, 12] + [1] * 9, [[12] * 3, [17], [1] * 9], [65, 19], 7458, 7459, ""),
    ([71, 19, 17, 13, 13, 13] + [1] * 10, [[13] * 3, [17], [1] * 10], [71, 19], 8519, 8520, ""),
    ([77, 20, 18, 14, 14, 14] + [1] * 11, [[14] * 3, [18], [1] * 11], [77, 20], 9864, 9870, ""),
    # earlier public examples
    ([315, 116, 25, 21, 21] + [1] * 8, [[21, 21], [25], [1] * 8], [315, 116], 115399, 115501, "s66lem (n=507)"),
    ([5111, 3694, 79, 15, 15, 1, 1, 1], [[15, 15], [79], [1] * 3], [5111, 3694], 39336710, 39337833, "s66lem (n=8918)"),
    ([127, 42, 12, 12, 12] + [1] * 5, [[12, 12], [12], [1] * 5], [127, 42], 19373, 19374, "study8677 (n=211)"),
    ([1832, 1084, 74, 24, 24, 1, 1, 1], [[24, 24], [74], [1] * 3], [1832, 1084], None, None, "tangle-network (n=3042), tree not stated there; ours"),
    ([467, 253, 11, 8, 8, 8, 1, 1, 1], [[8, 8], [11, 8], [1] * 3], [467, 253], None, None, "tangle-network (n=759), tree not stated there; ours"),
]


def part2():
    say("=" * 78)
    say("PART 2. Table of further examples: three-branch tree vs all trees with <= 2 branch vertices")
    say("  %-3s %-5s %-30s %-38s %10s %10s %5s  %s" % ("k", "n", "D", "three-branch tree", "T", "<=2", "gap", "note"))
    for D, pends, ints, cT, c2, src in TABLE:
        M3, adj = eval_spine(pends, ints, D)
        if len(adj) <= 1200:
            check(M3 == maxsigma_all(adj), "leaf max != all-vertex max")
        best, arg, cnt = best_le2(D)
        ok = M3 < best
        say("  %-3d %-5d %-30s %-38s %10d %10d %5d  %s%s" % (len(D), sum(D) + 1, fmt(D), fmt_tree(pends, ints), M3, best,
                                                         best - M3, src, "" if ok else "  NOT A COUNTEREXAMPLE"))
        if cT is not None:
            check(M3 == cT and best == c2, "table values differ for %s: %d %d" % (fmt(D), M3, best))
        check(ok, "not a counterexample: %s" % fmt(D))


def part3():
    say("=" * 78)
    say("PART 3. Theorem B family D(lam,m) = lam*(622,399,47,13,13,1,1,1) + (1^m)")
    say("  T' = {13lam,13lam} -622lam- {47lam,1^m} -399lam- {lam,lam,lam}")
    cases = {0: [1, 2, 3], 1: list(range(1, 9)), 2: list(range(5, 15)), 3: list(range(10, 22))}
    if QUICK:
        cases = {0: [1], 1: [6, 7], 2: [13, 14]}
    for m, lams in cases.items():
        res = []
        for lam in lams:
            D = [622 * lam, 399 * lam, 47 * lam, 13 * lam, 13 * lam, lam, lam, lam] + [1] * m
            pends = [[13 * lam] * 2, [47 * lam] + [1] * m, [lam] * 3]
            ints = [622 * lam, 399 * lam]
            M3, _ = eval_spine(pends, ints, D)
            best, arg, cnt = best_le2(D)
            res.append((lam, M3 < best))
            flag = "counterexample" if M3 < best else "not beaten by T'"
            say("  m=%d k=%2d lam=%2d n=%6d  T'=%12d  min(<=2)=%12d  diff=%8d  %s%s"
                % (m, 8 + m, lam, sum(D) + 1, M3, best, best - M3, flag,
                   "   [lam >= 7m: theorem applies]" if lam >= max(1, 7 * m) else ""))
            if lam >= max(1, 7 * m):
                check(M3 < best, "Theorem B fails at m=%d lam=%d" % (m, lam))
        good = [l for l, ok in res if ok]
        say("  m=%d: T' beats every tree with <=2 branch vertices for lam in %s" % (m, good))


def three_branch_trees(D):
    """All D-trees with three branch vertices when |D| = 7 (degrees 3,3,3):
    {a,b} -s1- {c} -s2- {d,e}, up to isomorphism."""
    seen = set()
    for p in set(itertools.permutations(D)):
        a, b, s1, c, s2, d, e = p
        x = (tuple(sorted((a, b))), s1, c, s2, tuple(sorted((d, e))))
        y = (x[4], x[3], x[2], x[1], x[0])
        key = min(x, y)
        if key in seen:
            continue
        seen.add(key)
        yield [list(key[0]), [key[2]], list(key[4])], [key[1], key[3]]


def check_seven(D):
    best2, _, _ = best_le2(D)
    best3 = None
    for pends, ints in three_branch_trees(D):
        M, _ = eval_spine(pends, ints, D)
        if best3 is None or M < best3:
            best3 = M
    return best2, best3


def partitions(N, k, maxpart=None):
    if maxpart is None:
        maxpart = N
    if k == 0:
        if N == 0:
            yield ()
        return
    for first in range(min(N - (k - 1), maxpart), 0, -1):
        for rest in partitions(N - first, k - 1, first):
            yield (first,) + rest


def part4():
    say("=" * 78)
    say("PART 4. Theorem C: k = 7 segments, every three-branch tree loses to a tree with <= 2 branch vertices")
    S = 22 if QUICK else 30
    t0 = time.time()
    cnt = 0
    worst = None
    for N in range(7, S + 1):
        for D in partitions(N, 7):
            cnt += 1
            b2, b3 = check_seven(list(D))
            check(b3 > b2, "Theorem C fails for %r" % (D,))
            if worst is None or b3 - b2 < worst[0]:
                worst = (b3 - b2, D)
    say("  all %d multisets of 7 positive integers with sum <= %d: min(h=3) > min(h<=2) in every case;"
        " smallest gap %d at D=%s  (%.0fs)" % (cnt, S, worst[0], worst[1], time.time() - t0))
    rng = random.Random(20261202)
    nsamp = 10 if QUICK else 150
    t0 = time.time()
    worst = None
    for i in range(nsamp):
        if i % 3 == 0:
            D = [rng.randint(1, 60) for _ in range(7)]
        elif i % 3 == 1:
            D = [rng.randint(1, 400), rng.randint(1, 150)] + [rng.randint(1, 25) for _ in range(5)]
        else:
            D = [rng.choice([1, 1, 2, 3, 5, 8, 13, 40, 100, 300]) * rng.randint(1, 3) for _ in range(7)]
        D.sort(reverse=True)
        b2, b3 = check_seven(D)
        check(b3 > b2, "Theorem C fails for %r" % (D,))
        if worst is None or b3 - b2 < worst[0]:
            worst = (b3 - b2, tuple(D))
    say("  %d random 7-segment sequences (entries up to 900): no failure; smallest gap %d at D=%s  (%.0fs)"
        % (nsamp, worst[0], worst[1], time.time() - t0))


def nx_trans_all(G):
    return {v: sum(nx.single_source_shortest_path_length(G, v).values()) for v in G}


def part5():
    say("=" * 78)
    nmax = 11 if QUICK else 14
    say("PART 5. Lemma 1, Lemma 2 (and paper's Lemma 4.1, Obs. 2.7, k >= 2h+1, Theorem C) on all trees with <= %d vertices" % nmax)
    st = Counter()
    t0 = time.time()
    for n in range(4, nmax + 1):
        out = subprocess.run([GENTREEG, "-q", str(n)], capture_output=True, check=True).stdout
        for line in out.split():
            G = nx.from_sparse6_bytes(line)
            if max(d for _, d in G.degree()) < 3:
                continue
            st["trees"] += 1
            adj = [sorted(G[v]) for v in range(n)]
            sig = nx_trans_all(G)
            for v in range(n):
                check(sig[v] == trans(adj, v), "own BFS != networkx")
            N = n - 1
            # segments with their end-vertices
            segs = []
            seen = set()
            for x in G:
                if G.degree(x) == 2:
                    continue
                for y in G[x]:
                    path = [x, y]
                    while G.degree(path[-1]) == 2:
                        a, b = list(G[path[-1]])
                        path.append(b if a == path[-2] else a)
                    key = frozenset([(path[0], path[1]), (path[-1], path[-2])])
                    if key not in seen:
                        seen.add(key)
                        segs.append(path)
            D = [len(p) - 1 for p in segs]
            Q = sum(L * (L + 1) // 2 for L in D)
            k = len(D)
            branch = [v for v in G if G.degree(v) >= 3]
            h = len(branch)
            check(k >= 2 * h + 1, "k >= 2h+1")
            # Lemma 1 (c): max transmission attained at a leaf (Obs 2.7)
            M = max(sig.values())
            check(any(sig[v] == M for v in G if G.degree(v) == 1), "outpost not a leaf")
            st["Obs2.7"] += 1

            def W(b):
                dist = nx.single_source_shortest_path_length(G, b)
                return sum((len(p) - 1) * min(dist[p[0]], dist[p[-1]]) for p in segs)

            for b in branch:  # Lemma 1 (a)
                check(sig[b] == Q + W(b), "Lemma 1(a)")
                st["L1a"] += 1
            for p in segs:  # Lemma 1 (b)
                for leaf, other in ((p[0], p[-1]), (p[-1], p[0])):
                    if G.degree(leaf) == 1 and G.degree(other) >= 3:
                        L = len(p) - 1
                        check(sig[leaf] == Q + W(other) + L * (N - L), "Lemma 1(b)")
                        st["L1b"] += 1
            # Lemma 2 on every internal segment
            for p in segs:
                u, w = p[0], p[-1]
                if G.degree(u) < 3 or G.degree(w) < 3:
                    continue
                s = len(p) - 1
                H = G.copy()
                H.remove_nodes_from(p[1:-1])
                if s == 1:
                    H.remove_edge(u, w)
                Uside = nx.node_connected_component(H, u)
                Wside = nx.node_connected_component(H, w)
                mu_u, mu_w = len(Uside) - 1, len(Wside) - 1
                check(mu_u + mu_w + s == N, "mu count")
                # starring: contract u,w into u; re-attach a pendant path of length s at u
                T2 = nx.Graph(H)
                T2 = nx.contracted_nodes(T2, u, w, self_loops=False)
                prev = u
                for v in p[1:-1]:
                    T2.add_edge(prev, v)
                    prev = v
                z = ("z",)
                T2.add_edge(prev, z)
                check(nx.is_tree(T2) and T2.number_of_nodes() == n, "starred tree")
                sig2 = nx_trans_all(T2)
                for x in Uside:
                    if x != u:
                        check(sig[x] - sig2[x] == s * mu_w, "Lemma 2 loss (u side)")
                for x in Wside:
                    if x != w:
                        check(sig[x] - sig2[x] == s * mu_u, "Lemma 2 loss (w side)")
                check(sig[u] - sig2[u] == s * mu_w, "Lemma 2 loss (merged vertex)")
                check(sig2[z] == sig[u] + s * mu_u == sig[w] + s * mu_w, "Lemma 2 new leaf")
                M2 = max(sig2.values())
                check((M2 < M) == (sig[u] + s * mu_u < M), "Lemma 2 iff")
                st["L2"] += 1
                if M2 < M:
                    st["L2_decrease"] += 1
                # segment sequence preserved, branch count drops by one
                D2 = []
                seen2 = set()
                for x in T2:
                    if T2.degree(x) == 2:
                        continue
                    for y in T2[x]:
                        path = [x, y]
                        while T2.degree(path[-1]) == 2:
                            a, b = list(T2[path[-1]])
                            path.append(b if a == path[-2] else a)
                        key = frozenset([(path[0], path[1]), (path[-1], path[-2])])
                        if key not in seen2:
                            seen2.add(key)
                            D2.append(len(path) - 1)
                check(sorted(D2) == sorted(D), "starring changes D")
                # corollary: an end carrying only pendant segments with s*alpha < p(N-p)
                for end, other in ((u, w), (w, u)):
                    pend = [q for q in segs if end in (q[0], q[-1]) and q is not p]
                    if all(G.degree(q[0]) == 1 or G.degree(q[-1]) == 1 for q in pend):
                        alpha = sum(len(q) - 1 for q in pend)
                        pmax = max(len(q) - 1 for q in pend)
                        if s * alpha < pmax * (N - pmax):
                            st["L2_cor"] += 1
                            check(M2 < M, "Lemma 2 corollary")
                # paper's Lemma 4.1: an adjacent pendant segment at least as long
                adjp = [q for q in segs if q is not p and (u in (q[0], q[-1]) or w in (q[0], q[-1]))
                        and (G.degree(q[0]) == 1 or G.degree(q[-1]) == 1)]
                if any(len(q) - 1 >= s for q in adjp):
                    st["L4.1"] += 1
                    check(M2 < M, "paper Lemma 4.1")
            if k == 7 and h == 3:
                st["k7h3"] += 1
    say("  trees with a branch vertex: %d" % st["trees"])
    say("  Obs. 2.7 (outpost is a leaf) and k >= 2h+1 checked on all of them; own BFS = networkx BFS at every vertex")
    say("  Lemma 1(a) instances %d, Lemma 1(b) instances %d" % (st["L1a"], st["L1b"]))
    say("  Lemma 2 identities and iff-criterion on %d internal segments (%d starrings lower rho);"
        " corollary instances %d; paper's Lemma 4.1 instances %d" % (st["L2"], st["L2_decrease"], st["L2_cor"], st["L4.1"]))
    say("  trees with k = 7, h = 3 among them: %d (Theorem C is checked in part 4)" % st["k7h3"])
    say("  (%.0fs)" % (time.time() - t0))


def part6():
    say("=" * 78)
    nmax = 13 if QUICK else 19
    say("PART 6. All trees with <= %d vertices: is any remoteness minimiser of its segment sequence a tree with >= 3 branch vertices?" % nmax)
    t0 = time.time()
    for n in range(4, nmax + 1):
        best = {}
        out = subprocess.run([GENTREEG, "-q", str(n)], capture_output=True, check=True).stdout
        count = 0
        for line in out.split():
            G = nx.from_sparse6_bytes(line)
            adj = [list(G[v]) for v in range(n)]
            D, h = segments_exact(adj)
            if h == 0:
                continue
            count += 1
            M = maxsigma(adj)
            D = tuple(D)
            b = best.setdefault(D, [None, None])  # [min over h<=2, min over h>=3]
            i = 0 if h <= 2 else 1
            if b[i] is None or M < b[i]:
                b[i] = M
        bad = [D for D, (b2, b3) in best.items() if b3 is not None and (b2 is None or b3 <= b2)]
        check(not bad, "n=%d: sequences with a minimiser having >= 3 branch vertices: %r" % (n, bad[:5]))
        say("  n=%2d: %7d trees, %5d segment sequences, %4d with a tree having >= 3 branch vertices; "
            "none has such a minimiser" % (n, count, len(best), sum(1 for b in best.values() if b[1] is not None)))
    say("  (%.0fs)" % (time.time() - t0))


if __name__ == "__main__":
    T0 = time.time()
    say("verify.py  python %s  networkx %s  %s" % (sys.version.split()[0], nx.__version__, "QUICK" if QUICK else "full"))
    part0()
    part1()
    part2()
    part3()
    part4()
    part5()
    part6()
    say("=" * 78)
    say("FAILURES: %d" % len(FAILS))
    for f in FAILS[:50]:
        say("  ", f)
    say("total time %.0fs" % (time.time() - T0))
    sys.exit(1 if FAILS else 0)
