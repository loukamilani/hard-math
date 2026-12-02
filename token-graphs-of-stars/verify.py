#!/usr/bin/env python3
"""Computer checks for the note "Domination in token graphs of stars".

Everything is built from the definitions:
  * S_n is the star with centre 0 and leaves 1..n.
  * F_k(S_n) has the k-subsets of {0,...,n} as vertices; A ~ B iff the
    symmetric difference of A and B is an edge of S_n, i.e. equals {0, i}.

Checks
  1. Exact domination number (and independent domination number) of F_3(S_n)
     with CP-SAT, compared with C(n,2) - floor((n+1)^2/8).
  2. The key inequality  e + m1 - 2t <= d(v) + sum_{u not adjacent to v} d(u)
     (the sum includes u = v) for every graph on at most 9 vertices (nauty geng)
     and every vertex v, plus its consequences
     Phi <= Delta (n+1-Delta) <= floor((n+1)^2/4).
  3. The book sets for F_3(S_n): dominating, independent, of the formula size.
  4. The independent dominating set of F_4(S_n) built from Turan's 3-graph,
     checked in the token graph itself.

Usage:  python3 verify.py [--cpsat-max N] [--cpsat-time SECONDS] [--geng-max N]
Requirements: Python 3.9+, ortools, nauty (nauty-geng or geng on PATH).
Uses one CPU core.
"""
import argparse
import itertools
import shutil
import subprocess
import sys
import time
from math import comb


def formula3(n):
    return comb(n, 2) - (n + 1) ** 2 // 8


# ---------------------------------------------------------------- token graphs
def token_graph(n, k):
    """Vertices: sorted k-tuples of {0..n}; adjacency from the definition."""
    verts = list(itertools.combinations(range(n + 1), k))
    index = {v: i for i, v in enumerate(verts)}
    adj = [[] for _ in verts]
    for i, A in enumerate(verts):
        sA = set(A)
        for x in A:
            for y in range(n + 1):
                if y in sA:
                    continue
                # symmetric difference is {x, y}; it is an edge of S_n iff 0 in {x, y}
                if 0 not in (x, y):
                    continue
                B = tuple(sorted((sA - {x}) | {y}))
                adj[i].append(index[B])
    return verts, index, adj


def check_dominating_independent(adj, D):
    Dset = set(D)
    dominating = all(i in Dset or any(j in Dset for j in adj[i]) for i in range(len(adj)))
    independent = all(j not in Dset for i in Dset for j in adj[i])
    return dominating, independent


# ---------------------------------------------------------------- 1. CP-SAT
def cpsat_domination(adj, independent, time_limit):
    from ortools.sat.python import cp_model
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(len(adj))]
    for i, nb in enumerate(adj):
        m.AddBoolOr([x[i]] + [x[j] for j in nb])
        if independent:
            for j in nb:
                if i < j:
                    m.AddBoolOr([x[i].Not(), x[j].Not()])
    m.Minimize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.num_search_workers = 1
    s.parameters.max_time_in_seconds = time_limit
    st = s.Solve(m)
    if st == cp_model.OPTIMAL:
        return int(round(s.ObjectiveValue())), int(round(s.ObjectiveValue())), "optimal"
    if st == cp_model.FEASIBLE:
        return int(round(s.BestObjectiveBound())), int(round(s.ObjectiveValue())), "not closed"
    return None, None, s.StatusName(st)


def part1(out, nmax, tlim):
    out("== 1. Exact gamma(F_3(S_n)) and i(F_3(S_n)) by CP-SAT on the token graph")
    out(f"{'n':>3} {'|V|':>5} {'formula':>8} {'gamma':>12} {'i':>12}")
    for n in range(3, nmax + 1):
        verts, index, adj = token_graph(n, 3)
        f = formula3(n)
        res = []
        for indep in (False, True):
            lb, ub, status = cpsat_domination(adj, indep, tlim)
            res.append(f"{ub}" if status == "optimal" else f"[{lb},{ub}]")
        out(f"{n:>3} {len(verts):>5} {f:>8} {res[0]:>12} {res[1]:>12}")
    out("   (a pair [lb,ub] means CP-SAT did not prove optimality in the time limit)")


# ---------------------------------------------------------------- 2. key inequality
def graph6_decode(line):
    data = [c - 63 for c in line]
    n = data[0]
    bits = []
    for d in data[1:]:
        for s in range(5, -1, -1):
            bits.append((d >> s) & 1)
    adj = [0] * n
    p = 0
    for j in range(1, n):
        for i in range(j):
            if bits[p]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            p += 1
    return n, adj


def graph_stats(n, adj):
    deg = [bin(a).count("1") for a in adj]
    e = sum(deg) // 2
    tri3 = 0
    m1 = 0
    for u in range(n):
        for v in range(u + 1, n):
            if adj[u] >> v & 1:
                c = bin(adj[u] & adj[v]).count("1")
                tri3 += c
                if c:
                    m1 += 1
    return deg, e, tri3 // 3, m1


def part2(out, nmax):
    out("")
    out("== 2. Key inequality on all graphs with at most %d vertices (nauty geng)" % nmax)
    geng = shutil.which("nauty-geng") or shutil.which("geng")
    if geng is None:
        out("   geng not found; skipped")
        return
    out(f"{'n':>3} {'graphs':>9} {'(graph,v) pairs':>16} {'viol. key':>10} {'viol. Delta':>12} "
        f"{'max Phi':>8} {'floor((n+1)^2/4)':>17} {'#Phi=Delta(n+1-Delta)':>22}")
    for n in range(1, nmax + 1):
        p = subprocess.run([geng, "-q", str(n)], stdout=subprocess.PIPE, check=True)
        lines = p.stdout.split()
        pairs = bad_key = bad_delta = eq_delta = 0
        max_phi = 0
        full = (1 << n) - 1
        for ln in lines:
            nn, adj = graph6_decode(ln)
            deg, e, t, m1 = graph_stats(nn, adj)
            phi = e + m1 - 2 * t
            max_phi = max(max_phi, phi)
            for v in range(nn):
                R = full & ~adj[v]  # contains v itself
                rhs = deg[v] + sum(deg[u] for u in range(nn) if R >> u & 1)
                pairs += 1
                if phi > rhs:
                    bad_key += 1
            D = max(deg) if deg else 0
            if phi > D * (nn + 1 - D) or D * (nn + 1 - D) > (nn + 1) ** 2 // 4:
                bad_delta += 1
            if phi == D * (nn + 1 - D):
                eq_delta += 1
        out(f"{n:>3} {len(lines):>9} {pairs:>16} {bad_key:>10} {bad_delta:>12} "
            f"{max_phi:>8} {(n + 1) ** 2 // 4:>17} {eq_delta:>22}")


# ---------------------------------------------------------------- 3. book sets
def book_set(n):
    s = (n + 2) // 4
    p = n - 2 * s
    spine = list(range(1, 2 * s + 1))
    P = list(range(2 * s + 1, n + 1))
    E = set()
    for i in range(s):
        E.add(frozenset((spine[2 * i], spine[2 * i + 1])))
    for u in spine:
        for q in P:
            E.add(frozenset((u, q)))
    D = []
    for X in itertools.combinations(range(1, n + 1), 2):
        if frozenset(X) not in E:
            D.append((0,) + X)
    for B in itertools.combinations(range(1, n + 1), 3):
        if all(frozenset(Y) in E for Y in itertools.combinations(B, 2)):
            D.append(B)
    return s, p, D


def part3(out, nmax):
    out("")
    out("== 3. Book sets in F_3(S_n), built from the definition")
    ok = True
    for n in range(3, nmax + 1):
        s, p, D = book_set(n)
        verts, index, adj = token_graph(n, 3)
        dom, ind = check_dominating_independent(adj, [index[v] for v in D])
        good = dom and ind and len(D) == formula3(n) and s * (n + 1 - 2 * s) == (n + 1) ** 2 // 8
        ok &= good
        out(f"   n={n:>2} s={s:>2} p={p:>2} |D|={len(D):>4} formula={formula3(n):>4} "
            f"dominating={dom} independent={ind}")
    out(f"   all book checks passed: {ok}")


# ---------------------------------------------------------------- 4. F_4 construction
def steiner_triple_system(q):
    if q == 1:
        return []
    if q == 3:
        return [frozenset((0, 1, 2))]
    if q == 7:
        return [frozenset(((0 + i) % 7, (1 + i) % 7, (3 + i) % 7)) for i in range(7)]
    if q == 9:  # lines of the affine plane AG(2,3); point (x,y) -> 3x+y
        pts = [(x, y) for x in range(3) for y in range(3)]
        lines = set()
        for a, b in itertools.combinations(pts, 2):
            d = ((b[0] - a[0]) % 3, (b[1] - a[1]) % 3)
            c = ((b[0] + d[0]) % 3, (b[1] + d[1]) % 3)
            lines.add(frozenset(3 * x + y for x, y in (a, b, c)))
        return list(lines)
    if q == 13:  # Netto: base blocks {0,1,4}, {0,2,7} mod 13
        return [frozenset(((a + i) % 13, (b + i) % 13, (c + i) % 13))
                for (a, b, c) in ((0, 1, 4), (0, 2, 7)) for i in range(13)]
    raise ValueError(q)


def is_sts(q, blocks):
    cnt = {}
    for T in blocks:
        for pr in itertools.combinations(sorted(T), 2):
            cnt[pr] = cnt.get(pr, 0) + 1
    return len(cnt) == comb(q, 2) and all(v == 1 for v in cnt.values())


def turan_construction(n, q):
    """Edges of H* on leaves 1..3q (leaves 3q+1..n are in no edge)."""
    def pt(j, z):  # element z of Z_q in part V_j
        return 1 + j * q + (z % q)
    E = set()
    # Turan's 3-graph minus X: rainbow triples {a,b,c} with c != 2a ...
    for a in range(q):
        for b in range(q):
            for c in range(q):
                if c != (2 * a) % q:
                    E.add(frozenset((pt(0, a), pt(1, b), pt(2, c))))
    # ... and triples with two points in V_j and one in V_{j+1}
    for j in range(3):
        for x, x2 in itertools.combinations(range(q), 2):
            for y in range(q):
                E.add(frozenset((pt(j, x), pt(j, x2), pt((j + 1) % 3, y))))
    # spines {a, a', a+a'} with a, a' in V_0 and a+a' in V_2
    for a, a2 in itertools.combinations(range(q), 2):
        E.add(frozenset((pt(0, a), pt(0, a2), pt(2, a + a2))))
    # Steiner triple systems on V_1 and V_2
    sts = steiner_triple_system(q)
    assert is_sts(q, sts)
    for j in (1, 2):
        for T in sts:
            E.add(frozenset(pt(j, z) for z in T))
    return E, pt, sts


def admissible_q(n):
    best = None
    for q in range(1, n // 3 + 1):
        if q % 6 in (1, 3) and q in (1, 3, 7, 9, 13):
            best = q
    return best


def part4(out, ns):
    out("")
    out("== 4. Independent dominating sets of F_4(S_n) from Turan's 3-graph")
    out("   claimed size for n = 3q: C(3q,3) - (5q/6)(2q+1)(q-1); for n > 3q the extra")
    out("   n - 3q points lie in no edge of H*")
    all_ok = True
    for n in ns:
        q = admissible_q(n)
        E, pt, sts = turan_construction(n, q)
        leaves = range(1, n + 1)
        complete = []
        for Q in itertools.combinations(leaves, 4):
            if all(frozenset(F) in E for F in itertools.combinations(Q, 3)):
                complete.append(frozenset(Q))
        # claimed list of complete 4-sets
        claimed = set()
        for a, a2 in itertools.combinations(range(q), 2):
            for b in range(q):
                claimed.add(frozenset((pt(0, a), pt(0, a2), pt(1, b), pt(2, a + a2))))
        for j in (1, 2):
            for T in sts:
                for y in range(q):
                    claimed.add(frozenset([pt(j, z) for z in T] + [pt((j + 1) % 3, y)]))
        list_ok = set(complete) == claimed
        covered = set()
        for Q in complete:
            for F in itertools.combinations(sorted(Q), 3):
                covered.add(frozenset(F))
        well_covered = covered == E
        # the set in the token graph: {0} u X for non-edges X, and the complete 4-sets
        D = [(0,) + X for X in itertools.combinations(leaves, 3) if frozenset(X) not in E]
        D += [tuple(sorted(Q)) for Q in complete]
        verts, index, adj = token_graph(n, 4)
        dom, ind = check_dominating_independent(adj, [index[v] for v in D])
        size_formula = comb(3 * q, 3) - (5 * q * (2 * q + 1) * (q - 1)) // 6 + (comb(n, 3) - comb(3 * q, 3))
        ok = list_ok and well_covered and dom and ind and len(D) == size_formula
        all_ok &= ok
        out(f"   n={n:>2} q={q:>2} |V(F_4)|={len(verts):>6} e(H*)={len(E):>5} c(H*)={len(complete):>4} "
            f"|D|={len(D):>5} formula={size_formula:>5} ratio={len(D) / comb(n, 3):.4f} "
            f"complete-list={list_ok} well-covered={well_covered} dominating={dom} independent={ind}")
    out(f"   all F_4 checks passed: {all_ok}   (17/27 = {17 / 27:.4f})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cpsat-max", type=int, default=7)
    ap.add_argument("--cpsat-time", type=float, default=600.0)
    ap.add_argument("--geng-max", type=int, default=9)
    ap.add_argument("--book-max", type=int, default=30)
    ap.add_argument("--f4", type=str, default="9,10,11,12,21,22,27,39")
    a = ap.parse_args()
    t0 = time.time()

    def out(s):
        print(s, flush=True)

    out(f"verify.py  python {sys.version.split()[0]}")
    part1(out, a.cpsat_max, a.cpsat_time)
    part2(out, a.geng_max)
    part3(out, a.book_max)
    part4(out, [int(x) for x in a.f4.split(",")])
    out(f"\ntotal time {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
