#!/usr/bin/env python3
"""
verify_cubic_isolation.py

Computer checks for the note "3-path isolation in cubic graphs with
triangles: a max-cut bound" (Theorems A and B, Proposition C, Conjecture M).

  iota_1(G) = least |S| such that G - N[S] has maximum degree <= 1.

Part A  (exhaustive, all connected cubic graphs with n <= NMAX, from nauty-geng)
  A1  block structure facts, w(G), exact iota_1, the bound floor((n+w)/4)
  A2  lemmas L1-L5 on EVERY maximum cut
  A3  the proof of Theorem A on EVERY maximum cut that minimises the number of
      3-vertex components of F[L]: rotations, merges, HY penalty count,
      exact gamma_t of the merged graph, explicit LC lift, isolating set
  A4  Conjecture M: some maximum cut has gamma_t(F) <= n/2
  A5  Proposition C on every diamond whose tips have distinct, non-adjacent
      outer neighbours, with the explicit lift of every minimum isolating set
Part B  merge lemma LC, exhaustive on small graphs
Part C  the explicit family (triangle blow-ups of cubic graphs of girth >= 5),
        exact values with OR-Tools CP-SAT

Usage:  python3 verify_cubic_isolation.py [--nmin 4] [--nmax 16] [--lcmax 7]
                                         [--skip-lc] [--skip-family]
Needs:  python3 >= 3.10, numpy, nauty-geng on PATH; ortools and networkx for Part C.
Exit status 0 iff every check passed.
"""
import sys, itertools, subprocess, argparse, time
from collections import Counter, deque

import numpy as np

FAILS = []


def fail(msg):
    FAILS.append(msg)
    print("FAIL:", msg, flush=True)


def check(cond, msg):
    if not cond:
        fail(msg)
    return cond


# ----------------------------------------------------------------- graphs
class Graph:
    def __init__(self, n, edges, name=""):
        self.n = n
        self.name = name
        self.adj = [set() for _ in range(n)]
        for u, v in edges:
            if u == v or v in self.adj[u]:
                raise ValueError("not simple")
            self.adj[u].add(v)
            self.adj[v].add(u)
        self.edges = sorted((min(u, v), max(u, v)) for u, v in edges)
        self.nbm = [sum(1 << u for u in self.adj[v]) for v in range(n)]
        self.full = (1 << n) - 1

    def is_cubic(self):
        return all(len(a) == 3 for a in self.adj)

    def connected(self):
        return is_connected({v: self.adj[v] for v in range(self.n)})

    def dist(self):
        if not hasattr(self, "_dist"):
            D = []
            for s in range(self.n):
                d = [-1] * self.n
                d[s] = 0
                q = deque([s])
                while q:
                    x = q.popleft()
                    for y in self.adj[x]:
                        if d[y] < 0:
                            d[y] = d[x] + 1
                            q.append(y)
                D.append(d)
            self._dist = D
        return self._dist


def parse_g6(s):
    s = s.strip()
    data = [ord(c) - 63 for c in s]
    n = data[0]
    bits = []
    for x in data[1:]:
        for k in range(5, -1, -1):
            bits.append((x >> k) & 1)
    edges, p = [], 0
    for j in range(1, n):
        for i in range(j):
            if bits[p]:
                edges.append((i, j))
            p += 1
    return Graph(n, edges, s)


def geng_cubic(n):
    out = subprocess.run(["nauty-geng", "-c", "-d3", "-D3", "-q", str(n)],
                         capture_output=True, text=True, check=True).stdout
    return [parse_g6(l) for l in out.split() if l]


def is_connected(adj):
    vs = list(adj)
    if not vs:
        return True
    seen = {vs[0]}
    st = [vs[0]]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                st.append(y)
    return len(seen) == len(vs)


def popc(x):
    return x.bit_count()


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x ^= low


# ----------------------------------------------------------------- isolation
def is_isolating(G, S):
    cov = 0
    for s in S:
        cov |= G.nbm[s] | (1 << s)
    U = G.full & ~cov
    return all(popc(G.nbm[u] & U) <= 1 for u in bits(U))


def iota1_exact(G, want_all=False):
    """Exact iota_1 by brute force; optionally all minimum isolating sets."""
    closed = [G.nbm[v] | (1 << v) for v in range(G.n)]
    for k in range(G.n + 1):
        found = []
        for S in itertools.combinations(range(G.n), k):
            cov = 0
            for s in S:
                cov |= closed[s]
            U = G.full & ~cov
            if all(popc(G.nbm[u] & U) <= 1 for u in bits(U)):
                if not want_all:
                    return k, [S]
                found.append(S)
        if found:
            return k, found


# ----------------------------------------------------------------- total domination
def min_tds(adj):
    """adj: dict vertex -> set of neighbours (no isolated vertex).
    Returns (gamma_t, a minimum total dominating set)."""
    vs = sorted(adj)
    idx = {v: i for i, v in enumerate(vs)}
    m = len(vs)
    nl = [[idx[u] for u in adj[v]] for v in vs]
    nbm = [sum(1 << u for u in nl[i]) for i in range(m)]
    full = (1 << m) - 1
    maxdeg = max(len(x) for x in nl)

    def rec(dom, chosen, k):
        need = full & ~dom
        if not need:
            return chosen
        if k == 0 or popc(need) > k * maxdeg:
            return None
        best, bc = -1, 99
        for v in bits(need):
            c = len(nl[v])
            if c < bc:
                best, bc = v, c
        for w in nl[best]:
            r = rec(dom | nbm[w], chosen | (1 << w), k - 1)
            if r is not None:
                return r
        return None

    for k in range(1, m + 1):
        r = rec(0, 0, k)
        if r is not None:
            return k, {vs[i] for i in bits(r)}


def is_tds(adj, D):
    return all(any(u in D for u in adj[v]) for v in adj)


# ----------------------------------------------------------------- blocks
def blocks(G):
    """Triangles, diamonds, isolated triangles, the notions free/tame/good and w."""
    n, A = G.n, G.adj
    tris = set()
    for v in range(n):
        for a, b in itertools.combinations(sorted(A[v]), 2):
            if b in A[a]:
                tris.add(frozenset((v, a, b)))
    tris = sorted(tris, key=sorted)
    # two triangles share 0 or 2 vertices
    for T1, T2 in itertools.combinations(tris, 2):
        check(len(T1 & T2) in (0, 2), f"{G.name}: triangles share one vertex")
    diamonds, in_diamond = [], set()
    for T1, T2 in itertools.combinations(tris, 2):
        if len(T1 & T2) == 2:
            mid = sorted(T1 & T2)
            tips = sorted(T1 ^ T2)
            check(tips[1] not in A[tips[0]], f"{G.name}: K4")
            outs = [next(iter(A[t] - set(mid))) for t in tips]
            check(T1 not in in_diamond and T2 not in in_diamond,
                  f"{G.name}: triangle in two diamonds")
            in_diamond |= {T1, T2}
            tame = outs[0] == outs[1] or outs[1] not in A[outs[0]]
            diamonds.append(dict(kind="D", verts=frozenset(T1 | T2), mid=mid,
                                 tips=tips, outs=outs, tame=tame))
    isotri = []
    for T in tris:
        if T in in_diamond:
            continue
        vs = sorted(T)
        out = {x: next(iter(A[x] - T)) for x in vs}
        check(len(set(out.values())) == 3, f"{G.name}: isolated triangle outer nbrs not distinct")
        pairs = list(itertools.combinations(vs, 2))
        free = any(out[b] in A[out[a]] for a, b in pairs)
        nocommon = [(a, b) for a, b in pairs if not (A[out[a]] & A[out[b]])]
        isotri.append(dict(kind="T", verts=T, vs=vs, out=out, free=free,
                           tame=bool(nocommon), nocommon=nocommon))
    blks = diamonds + isotri
    for B1, B2 in itertools.combinations(blks, 2):
        check(not (B1["verts"] & B2["verts"]), f"{G.name}: blocks not disjoint")
    D = G.dist() if blks else None

    def bdist(B1, B2):
        return min(D[a][b] for a in B1["verts"] for b in B2["verts"])

    for B in blks:
        if B["kind"] == "D":
            B["good"] = B["tame"]
        elif B["free"]:
            B["good"] = True
        else:
            B["good"] = B["tame"] and all(
                bdist(B, C) >= 4 for C in blks
                if C is not B and not (C["kind"] == "T" and C["free"]))
    w = sum(1 for B in blks if not B["good"])
    return dict(tris=tris, diamonds=diamonds, isotri=isotri, blocks=blks, w=w)


def has_induced_claw(G):
    return any(all(b not in G.adj[a] for a, b in itertools.combinations(G.adj[v], 2))
               for v in range(G.n))


def has_induced_c6(G):
    A = G.adj
    for s in range(G.n):
        stack = [[s]]
        while stack:
            p = stack.pop()
            if len(p) == 6:
                if s in A[p[-1]] and p[1] < p[-1]:
                    cyc = set(p)
                    if all(len(A[x] & cyc) == 2 for x in p):
                        return p
                continue
            for y in A[p[-1]]:
                if y > s and y not in p:
                    stack.append(p + [y])
    return None


# ----------------------------------------------------------------- cuts
def all_max_cuts(G):
    n = G.n
    masks = np.arange(1 << (n - 1), dtype=np.int64) << 1      # vertex 0 on side 0
    cut = np.zeros(len(masks), dtype=np.int16)
    for u, v in G.edges:
        cut += (((masks >> u) ^ (masks >> v)) & 1).astype(np.int16)
    mx = int(cut.max())
    return mx, [int(m) for m in masks[cut == mx]]


def cutsize(G, mask):
    return sum(((mask >> u) ^ (mask >> v)) & 1 for u, v in G.edges)


class Cut:
    """F = cut edges, R = the others, L = vertices with an R-edge."""

    def __init__(self, G, mask):
        self.G, self.mask = G, mask
        n = G.n
        self.side = [(mask >> v) & 1 for v in range(n)]
        self.Fadj = {v: {u for u in G.adj[v] if self.side[u] != self.side[v]} for v in range(n)}
        self.Radj = {v: G.adj[v] - self.Fadj[v] for v in range(n)}
        self.L = {v for v in range(n) if self.Radj[v]}
        seen, comps = set(), []
        for v in sorted(self.L):
            if v in seen:
                continue
            comp, st = [], [v]
            seen.add(v)
            while st:
                x = st.pop()
                comp.append(x)
                for y in self.Fadj[x]:
                    if y in self.L and y not in seen:
                        seen.add(y)
                        st.append(y)
            comps.append(comp)
        self.comps = comps
        self.compof = {v: i for i, c in enumerate(comps) for v in c}
        self.n3 = sum(1 for c in comps if len(c) == 3)

    def isR(self, u, v):
        return v in self.Radj[u]

    def partner(self, v):
        return next(iter(self.Radj[v])) if self.Radj[v] else None

    def path_order(self, comp):
        """vertices of a path component in path order"""
        cs = set(comp)
        ends = [v for v in comp if len(self.Fadj[v] & cs) <= 1]
        p = [ends[0]]
        while len(p) < len(comp):
            nxt = [y for y in self.Fadj[p[-1]] & cs if y not in p]
            p.append(nxt[0])
        return p

    def tri_state(self, T):
        """isolated triangle: ('one-R', apex, P3?)"""
        x, y, z = T["vs"]
        Redges = [(a, b) for a, b in ((x, y), (x, z), (y, z)) if self.isR(a, b)]
        if len(Redges) != 1:
            return None
        a, b = Redges[0]
        apex = ({x, y, z} - {a, b}).pop()
        return apex, bool(self.Radj[apex])

    def diamond_state(self, Dm):
        m1, m2 = Dm["mid"]
        return "alpha" if self.isR(m1, m2) else "beta"


def flip(mask, *vs):
    for v in vs:
        mask ^= 1 << v
    return mask


# ----------------------------------------------------------------- lemma checks (A2)
def check_lemmas(G, BL, mask, mx):
    C = Cut(G, mask)
    nm = G.name
    A = G.adj
    # L1
    check(all(len(C.Radj[v]) <= 1 for v in range(G.n)), f"{nm}: L1 R not matching")
    check(all(len(C.Fadj[v]) >= 2 for v in range(G.n)), f"{nm}: L1 delta(F)<2")
    check(is_connected(C.Fadj), f"{nm}: L1 F disconnected")
    # L2(a)
    for v in C.L:
        nl = [u for u in C.Fadj[v] if u in C.L]
        for u, x in itertools.combinations(nl, 2):
            check(C.isR(u, x), f"{nm}: L2a fails")
    # L2(b)
    for comp in C.comps:
        cs = set(comp)
        e = sum(len(C.Fadj[v] & cs) for v in comp) // 2
        check(len(comp) <= 4 and e == len(comp) - 1, f"{nm}: L2b component not a short path")
    check(max(len(C.Fadj[v]) for v in range(G.n)) == 3, f"{nm}: L2 Delta(F) != 3")
    for comp in C.comps:
        p = C.path_order(comp)
        if len(p) == 3:            # L2(c)
            x, z, y = p
            check(C.isR(x, y), f"{nm}: L2c xy not in R")
            zp = C.partner(z)
            check(zp is not None and zp not in comp, f"{nm}: L2c partner of z")
            for e_ in (x, y):
                o = (C.Fadj[e_] - {z}).pop()
                check(o not in C.L, f"{nm}: L2c outer nbr in L")
        if len(p) == 4:            # L2(d)
            v1, v2, v3, v4 = p
            check(C.isR(v1, v3) and C.isR(v2, v4), f"{nm}: L2d R-edges")
            ds = [Dm for Dm in BL["diamonds"] if Dm["verts"] == frozenset(p)]
            check(len(ds) == 1 and set(ds[0]["tips"]) == {v1, v4}, f"{nm}: L2d not a diamond")
            o1, o4 = (C.Fadj[v1] - {v2}).pop(), (C.Fadj[v4] - {v3}).pop()
            check(o1 not in C.L and o4 not in C.L and C.side[o1] != C.side[o4],
                  f"{nm}: L2d tips' outer nbrs")
    # every 3-vertex component is a triangle
    for comp in C.comps:
        if len(comp) == 3:
            check(all(b in A[a] for a, b in itertools.combinations(comp, 2)), f"{nm}: 3-comp not triangle")
    # L3(i)
    for T in BL["isotri"]:
        st = C.tri_state(T)
        if not check(st is not None, f"{nm}: L3 triangle without exactly one R-edge"):
            continue
        z, p3 = st
        x, y = [v for v in T["vs"] if v != z]
        if not p3:
            check(all(len(C.comps[C.compof[v]]) <= 2 for v in (x, y)), f"{nm}: L3 non-P3 comps")
        else:
            check(set(C.comps[C.compof[z]]) == {x, y, z}, f"{nm}: L3 P3 component")
            xo, yo, zo = T["out"][x], T["out"][y], T["out"][z]
            check(xo not in C.L and yo not in C.L, f"{nm}: L3 outer in L")
            check(C.side[xo] == C.side[yo] == C.side[zo] == C.side[z] != C.side[x],
                  f"{nm}: L3 sides")
            check(all(C.side[u] != C.side[xo] for u in A[xo]) and
                  all(C.side[u] != C.side[yo] for u in A[yo]), f"{nm}: L3 x',y' have same-side nbr")
            check(yo not in A[xo] and zo not in A[xo] and zo not in A[yo], f"{nm}: L3 not independent")
            check(not T["free"], f"{nm}: L3 free triangle in P3-state")
    # L3(ii)
    for Dm in BL["diamonds"]:
        s = C.diamond_state(Dm)
        m1, m2 = Dm["mid"]
        if s == "beta":
            check(set(C.comps[C.compof[m1]]) == Dm["verts"], f"{nm}: L3 beta not a 4-comp")
        else:
            tl = [t for t in Dm["tips"] if t in C.L]
            check(len(tl) <= 1, f"{nm}: L3 alpha with two tips in L")
            for t in tl:
                check(set(C.comps[C.compof[t]]) == {m1, t, m2}, f"{nm}: L3 alpha tip comp")
            # L4
            for t in tl:
                tp = C.partner(t)
                t2 = [u for u in Dm["tips"] if u != t][0]
                for m in (m1, m2):
                    nmask = flip(mask, t, m)
                    check(cutsize(G, nmask) == mx, f"{nm}: L4 change != 0")
                    C2 = Cut(G, nmask)
                    check(C2.diamond_state(Dm) == "beta" and
                          set(C2.comps[C2.compof[m1]]) == Dm["verts"], f"{nm}: L4 not beta")
                    check(C2.L == (C.L - {tp}) | {t2}, f"{nm}: L4 L change")
                    check(C2.n3 < C.n3, f"{nm}: L4 3-comps did not drop")
    # L5
    for T in BL["isotri"]:
        st = C.tri_state(T)
        if st and st[1]:
            z = st[0]
            for x in T["vs"]:
                if x == z:
                    continue
                nmask = flip(mask, x, z)
                check(cutsize(G, nmask) == mx, f"{nm}: L5 change != 0")
                C2 = Cut(G, nmask)
                st2 = C2.tri_state(T)
                check(st2 == (x, True), f"{nm}: L5 new apex")
                check(C2.L == (C.L - {T["out"][z]}) | {T["out"][x]}, f"{nm}: L5 L change")
    return C


# ----------------------------------------------------------------- merges and LC
def merge(H, u, a, b, c, v, m):
    """H: dict adjacency. Delete a,b,c (path u-a-b-c-v) and identify u,v into new vertex m."""
    new = {}
    for x, nb in H.items():
        if x in (a, b, c, u, v):
            continue
        new[x] = {m if y in (u, v) else y for y in nb if y not in (a, b, c)}
    new[m] = (H[u] | H[v]) - {a, c}
    return new


def lc_lift(H, Hs, u, a, b, c, v, m, Ds):
    """Lemma LC: TDS Ds of Hs = merge(H,...) -> TDS of H with |Ds|+2 vertices."""
    if m in Ds:
        rest = Ds - {m}
        D = rest | {u, v}
        D.add(c if (H[u] & rest) else a)
    else:
        y = next(iter(Hs[m] & Ds))
        D = Ds | ({a, b} if y in H[v] else {b, c})
    return D


def hy_penalty(H):
    """p0, p1, p3 exactly as defined by Henning and Yeo (EJC 14 (2007) R65)."""
    small = {x for x in H if len(H[x]) == 2}
    seen = set()
    p0 = p1 = p3 = 0
    sizes = []
    for s in small:
        if s in seen:
            continue
        comp, st = [], [s]
        seen.add(s)
        while st:
            x = st.pop()
            comp.append(x)
            for y in H[x]:
                if y in small and y not in seen:
                    seen.add(y)
                    st.append(y)
        cs = set(comp)
        k = len(comp)
        sizes.append(k)
        ends = [x for x in comp if len(H[x] & cs) <= 1]
        assert ends, "small cycle component"
        if k % 4 == 3:
            p3 += 1
        elif k % 4 == 0 or (k % 4 == 1 and k >= 5):
            e1, e2 = ends
            l1 = (H[e1] - cs).pop()
            l2 = (H[e2] - cs).pop()
            if k % 4 == 0 and (l1 == l2 or l2 in H[l1]):
                p0 += 1
            if k % 4 == 1 and l1 == l2:
                p1 += 1
    return p0, p1, p3, sizes


# ----------------------------------------------------------------- the proof of Theorem A (A3)
def theorem_A_pipeline(G, BL, mask, mx, stats):
    """Steps 2-6 of the proof applied to a max cut minimising the number of 3-components."""
    nm, A, n, w = G.name, G.adj, G.n, BL["w"]
    C = Cut(G, mask)
    # step 1 consequence: no alpha diamond with a tip in L
    for Dm in BL["diamonds"]:
        if C.diamond_state(Dm) == "alpha":
            check(not any(t in C.L for t in Dm["tips"]), f"{nm}: step1 alpha diamond with tip in L")
    # step 2: orient the good P3-triangles
    calG = []
    for T in BL["isotri"]:
        st = C.tri_state(T)
        if T["good"] and st[1]:
            check(not T["free"] and T["tame"], f"{nm}: step2 member of calG not tame/non-free")
            a, c = T["nocommon"][0]
            want = ({*T["vs"]} - {a, c}).pop()
            calG.append((T, st[0], want))
    before = {}
    for B in BL["blocks"]:
        if any(B is T for T, _, _ in calG) or (B["kind"] == "T" and B["free"]):
            continue
        before[id(B)] =sorted((min(x, y), max(x, y)) for x in B["verts"] for y in C.Radj[x])
    for T, z, want in calG:
        if z != want:
            mask = flip(mask, z, want)
            stats["rotations"] += 1
    check(cutsize(G, mask) == mx, f"{nm}: step2 cut not maximum after rotations")
    C = Cut(G, mask)
    for T, z, want in calG:
        check(C.tri_state(T) == (want, True), f"{nm}: step2 rotation failed")
    for B in BL["blocks"]:
        if id(B) in before:
            now = sorted((min(x, y), max(x, y)) for x in B["verts"] for y in C.Radj[x])
            check(now == before[id(B)], f"{nm}: step2 rotation changed another block")
    for Dm in BL["diamonds"]:
        if C.diamond_state(Dm) == "alpha":
            check(not any(t in C.L for t in Dm["tips"]), f"{nm}: step2 alpha diamond tip in L")
    # step 3: merges
    H = {v: set(C.Fadj[v]) for v in range(n)}
    chain = []
    nxt = n
    for T, _, apex in calG:
        a, c = [x for x in T["vs"] if x != apex]
        u, v = T["out"][a], T["out"][c]
        b = apex
        ok = (len(H[a]) == len(H[b]) == len(H[c]) == 2 and H[a] == {u, b} and H[c] == {b, v}
              and u != v and v not in H[u] and not (H[u] & H[v]))
        check(ok, f"{nm}: step3 LC hypotheses / no common neighbour")
        Hs = merge(H, u, a, b, c, v, nxt)
        check(len(Hs[nxt]) == 4, f"{nm}: step3 merged vertex degree != 4")
        chain.append((H, Hs, u, a, b, c, v, nxt))
        H = Hs
        nxt += 1
    k = len(chain)
    stats["merges"][k] += 1
    # step 4: hypotheses of HY on F-hat
    degs = [len(H[x]) for x in H]
    check(is_connected(H) and min(degs) >= 2 and max(degs) >= 3 and len(H) == n - 4 * k,
          f"{nm}: step4 HY hypotheses on F-hat")
    # step 5: penalties
    p0, p1, p3, sizes = hy_penalty(H)
    ph = p0 + p1 + p3
    check(ph <= w, f"{nm}: step5 penalty {ph} > w={w}")
    stats["pen_minus_w"][ph - w] += 1
    # step 6: HY instance + LC lift + T0
    gt_hat, Dh = min_tds(H)
    check(2 * gt_hat <= len(H) + ph, f"{nm}: HY bound fails on F-hat")
    D = set(Dh)
    for (Hp, Hs, u, a, b, c, v, m) in reversed(chain):
        check(is_tds(Hs, D), f"{nm}: lift input not TDS")
        D2 = lc_lift(Hp, Hs, u, a, b, c, v, m, D)
        check(len(D2) == len(D) + 2 and is_tds(Hp, D2), f"{nm}: LC lift failed")
        D = D2
    check(is_tds(C.Fadj, D) and 2 * len(D) <= n + w, f"{nm}: lifted TDS of F too big / not TDS")
    gtF, _ = min_tds(C.Fadj)
    check(2 * gtF <= n + w, f"{nm}: gamma_t(F)={gtF} > (n+w)/2")
    SA = [x for x in D if C.side[x] == 0]
    SB = [x for x in D if C.side[x] == 1]
    S = SA if len(SA) <= len(SB) else SB
    check(is_isolating(G, SA) and is_isolating(G, SB), f"{nm}: T0 halves not isolating")
    check(len(S) <= (n + w) // 4, f"{nm}: isolating set larger than floor((n+w)/4)")
    return gtF, len(S)


# ----------------------------------------------------------------- Proposition C (A5)
def prop_C(G, BL, iota_G, stats):
    nm, A = G.name, G.adj
    for Dm in BL["diamonds"]:
        o1, o2 = Dm["outs"]
        if o1 == o2 or o2 in A[o1]:
            continue
        t1, t2 = Dm["tips"]
        m1, m2 = Dm["mid"]
        keep = [v for v in range(G.n) if v not in Dm["verts"]]
        idx = {v: i for i, v in enumerate(keep)}
        E = [(idx[u], idx[v]) for u, v in G.edges if u in idx and v in idx] + [(idx[o1], idx[o2])]
        Gp = Graph(len(keep), E, nm + "-red")
        check(Gp.is_cubic() and Gp.connected(), f"{nm}: PropC G' not connected cubic")
        ip, Ss = iota1_exact(Gp, want_all=True)
        check(iota_G <= ip + 1, f"{nm}: PropC iota(G)={iota_G} > iota(G')+1={ip + 1}")
        stats["propC_red"] += 1
        for Sp in Ss:
            S = {keep[i] for i in Sp}
            h1, h2 = o1 in S, o2 in S
            if h1 == h2:
                S2 = S | {m1}
            elif h1:
                S2 = S | {t2}
            else:
                S2 = S | {t1}
            check(is_isolating(G, S2), f"{nm}: PropC lift not isolating")
            stats["propC_lifts"] += 1


# ----------------------------------------------------------------- Part A driver
def part_A(nmax, nmin=4):
    print("=" * 78)
    print(f"PART A: all connected cubic graphs with {nmin} <= n <= {nmax} (nauty-geng -c -d3 -D3)")
    print("=" * 78)
    print("columns: graphs = connected cubic graphs of order n; blocks = those with a triangle;")
    print("  tight = iota_1 = n/4; maxcuts = maximum cuts (A2 checked on each); minP3 = max cuts")
    print("  minimising the number of 3-vertex components (A3 run on each); conjM = graphs with a")
    print("  max cut with gamma_t(F) <= n/2; badcut = graphs with a max cut with gamma_t(F) > n/2;")
    print("  propC = diamond reductions; lifts = lifted minimum isolating sets; cov = graphs with")
    print("  blocks and floor((n+w)/4) = floor(n/4); new = graphs with a triangle, an induced claw")
    print("  and an induced C6, and how many of them Theorem A covers")
    hdr = ("n", "graphs", "blocks", "tight", "maxcuts", "minP3", "conjM", "badcut",
           "propC", "lifts", "cov/blocks", "cov/new")
    print(" ".join(f"{h:>8}" for h in hdr))
    for n in range(nmin, nmax + 1, 2):
        t0 = time.time()
        graphs = geng_cubic(n)
        st = Counter()
        stats = dict(rotations=0, merges=Counter(), pen_minus_w=Counter(),
                     propC_red=0, propC_lifts=0)
        wdist = Counter()
        badex = []
        for G in graphs:
            if n == 4:
                # K4: iota_1 = 1 = n/4; Theorem A excludes K4
                i1, _ = iota1_exact(G)
                check(i1 == 1, "K4")
                st["tight"] += 1
                continue
            BL = blocks(G)
            w = BL["w"]
            wdist[w] += 1
            i1, _ = iota1_exact(G)
            check(i1 <= (n + w) // 4, f"{G.name}: iota_1={i1} > floor((n+w)/4)")
            check(i1 <= n // 4, f"{G.name}: CONJECTURE FAILS")
            st["tight"] += (4 * i1 == n)
            hasb = bool(BL["blocks"])
            st["withblocks"] += hasb
            cov = (n + w) // 4 == n // 4
            st["covered"] += hasb and cov
            if hasb and has_induced_claw(G) and has_induced_c6(G):
                st["newclass"] += 1
                st["newclass_cov"] += cov
            mx, cuts = all_max_cuts(G)
            st["maxcuts"] += len(cuts)
            Cs = [check_lemmas(G, BL, m, mx) for m in cuts]
            mn = min(C.n3 for C in Cs)
            for C in Cs:
                if C.n3 == mn:
                    st["minP3"] += 1
                    theorem_A_pipeline(G, BL, C.mask, mx, stats)
            # Conjecture M: gamma_t(F) on every maximum cut
            gts = [min_tds(C.Fadj)[0] for C in Cs]
            ok = 2 * min(gts) <= n
            check(ok, f"{G.name}: Conjecture M fails")
            st["conjM"] += ok
            if 2 * max(gts) > n:
                st["somebad"] += 1
                if len(badex) < 3:
                    badex.append(f"{G.name} (gamma_t(F) over max cuts: min {min(gts)}, max {max(gts)})")
            prop_C(G, BL, i1, stats)
        print(" ".join(f"{x:>8}" for x in (
            n, len(graphs), st["withblocks"], st["tight"], st["maxcuts"], st["minP3"],
            st["conjM"], st["somebad"], stats["propC_red"], stats["propC_lifts"],
            f'{st["covered"]}/{st["withblocks"]}', f'{st["newclass_cov"]}/{st["newclass"]}')),
            flush=True)
        for b in badex:
            print(f"      max cut with gamma_t(F) > n/2: {b}")
        if n > 4:
            print(f"      w distribution {dict(sorted(wdist.items()))}; merges per cut "
                  f"{dict(sorted(stats['merges'].items()))}; rotations {stats['rotations']}; "
                  f"(p-hat - w) distribution {dict(sorted(stats['pen_minus_w'].items()))}; "
                  f"{time.time() - t0:.1f}s", flush=True)


# ----------------------------------------------------------------- Part B: LC exhaustive
def part_B(smax):
    print("=" * 78)
    print(f"PART B: merge lemma LC on every graph B with <= {smax} vertices, every non-adjacent")
    print("        pair u,v, H = B + path u-a-b-c-v, every TDS of H* = H - {a,b,c} / (u=v)")
    print("=" * 78)
    cases = lifts = 0
    for s in range(2, smax + 1):
        out = subprocess.run(["nauty-geng", "-q", str(s)], capture_output=True, text=True,
                             check=True).stdout
        for line in out.split():
            Bg = parse_g6(line)
            for u, v in itertools.combinations(range(s), 2):
                if v in Bg.adj[u]:
                    continue
                a, b, c = s, s + 1, s + 2
                H = {x: set(Bg.adj[x]) for x in range(s)}
                H[a], H[b], H[c] = {u, b}, {a, c}, {b, v}
                H[u].add(a)
                H[v].add(c)
                m = s + 3
                Hs = merge(H, u, a, b, c, v, m)
                if any(not Hs[x] for x in Hs):
                    continue
                cases += 1
                vs = sorted(Hs)
                gts = None
                for r in range(1, len(vs) + 1):
                    for Ds in itertools.combinations(vs, r):
                        Ds = set(Ds)
                        if not is_tds(Hs, Ds):
                            continue
                        gts = r if gts is None else gts
                        D = lc_lift(H, Hs, u, a, b, c, v, m, Ds)
                        check(len(D) == r + 2 and is_tds(H, D), f"LC fails on {line} {u} {v} {Ds}")
                        lifts += 1
                gtH, _ = min_tds(H)
                check(gtH <= gts + 2, f"LC inequality fails on {line}")
    print(f"LC: {cases} (graph, pair) cases, {lifts} lifts of total dominating sets, all valid")


# ----------------------------------------------------------------- Part C: the family
def cpsat_solve(build, maximize=False):
    from ortools.sat.python import cp_model
    md = cp_model.CpModel()
    xs, obj = build(md)
    (md.Maximize if maximize else md.Minimize)(obj)
    sol = cp_model.CpSolver()
    sol.parameters.num_workers = 1
    sol.parameters.max_time_in_seconds = 600
    r = sol.Solve(md)
    if r != cp_model.OPTIMAL:
        raise RuntimeError("CP-SAT did not prove optimality")
    return int(round(sol.ObjectiveValue())), {k: sol.Value(x) for k, x in xs.items()}


def cpsat_iota1(G):
    def build(md):
        x = {v: md.NewBoolVar(f"x{v}") for v in range(G.n)}
        c = {v: md.NewBoolVar(f"c{v}") for v in range(G.n)}
        for v in range(G.n):
            md.Add(c[v] <= sum(x[u] for u in G.adj[v] | {v}))
        for v in range(G.n):
            for a, b in itertools.combinations(sorted(G.adj[v]), 2):
                md.AddBoolOr([c[a], c[v], c[b]])
        return x, sum(x.values())
    val, sol = cpsat_solve(build)
    S = [v for v in range(G.n) if sol[v]]
    check(len(S) == val and is_isolating(G, S), f"{G.name}: CP-SAT iota set invalid")
    return val, S


def cpsat_maxcut(G):
    def build(md):
        s = {v: md.NewBoolVar(f"s{v}") for v in range(G.n)}
        e = []
        for u, v in G.edges:
            y = md.NewBoolVar("")
            md.Add(y <= s[u] + s[v])
            md.Add(y <= 2 - s[u] - s[v])
            e.append(y)
        md.Add(s[0] == 0)
        return s, sum(e)
    val, sol = cpsat_solve(build, maximize=True)
    mask = sum(1 << v for v in range(G.n) if sol[v])
    check(cutsize(G, mask) == val, "maxcut value")
    return val, mask


def cpsat_tds(H):
    def build(md):
        x = {v: md.NewBoolVar("") for v in H}
        for v in H:
            md.AddBoolOr([x[u] for u in H[v]])
        return x, sum(x.values())
    val, sol = cpsat_solve(build)
    return val, {v for v in H if sol[v]}


def blow_up(H, X):
    """replace every vertex of X (pairwise at distance >= 4 in H) by a triangle"""
    n = H.n
    newid = {}
    nxt = n
    for x in X:
        for a in sorted(H.adj[x]):
            newid[(x, a)] = nxt
            nxt += 1
    keep = [v for v in range(n) if v not in X]
    E = []
    for u, v in H.edges:
        uu = newid[(u, v)] if u in X else u
        vv = newid[(v, u)] if v in X else v
        E.append((uu, vv))
    for x in X:
        t = [newid[(x, a)] for a in sorted(H.adj[x])]
        E += [(t[0], t[1]), (t[0], t[2]), (t[1], t[2])]
    ids = sorted(set(keep) | set(newid.values()))
    re = {v: i for i, v in enumerate(ids)}
    return Graph(len(ids), [(re[a], re[b]) for a, b in E])


def girth(G):
    best = 10 ** 9
    for s in range(G.n):
        d = [-1] * G.n
        par = [-1] * G.n
        d[s] = 0
        q = deque([s])
        while q:
            x = q.popleft()
            for y in G.adj[x]:
                if d[y] < 0:
                    d[y] = d[x] + 1
                    par[y] = x
                    q.append(y)
                elif par[x] != y:
                    best = min(best, d[x] + d[y] + 1)
    return best


def far_set(H, start, maxsize=None):
    D = H.dist()
    X = [start]
    for v in range(H.n):
        if maxsize and len(X) >= maxsize:
            break
        if all(D[v][x] >= 4 for x in X):
            X.append(v)
    return X


def family_pipeline(G, BL):
    """Theorem A on one max cut (no diamonds, so any max cut is allowed in step 1)."""
    n, w = G.n, BL["w"]
    mx, mask = cpsat_maxcut(G)
    C = Cut(G, mask)
    calG = []
    for T in BL["isotri"]:
        z, p3 = C.tri_state(T)
        if p3:
            a, c = T["nocommon"][0]
            want = ({*T["vs"]} - {a, c}).pop()
            if z != want:
                mask = flip(mask, z, want)
            calG.append((T, want))
    check(cutsize(G, mask) == mx, f"{G.name}: rotation lost maximality")
    C = Cut(G, mask)
    H = {v: set(C.Fadj[v]) for v in range(n)}
    chain, nxt = [], n
    for T, apex in calG:
        check(C.tri_state(T) == (apex, True), f"{G.name}: rotation")
        a, c = [x for x in T["vs"] if x != apex]
        u, v = T["out"][a], T["out"][c]
        check(H[a] == {u, apex} and H[c] == {apex, v} and v not in H[u] and not (H[u] & H[v]),
              f"{G.name}: LC hypotheses")
        Hs = merge(H, u, a, apex, c, v, nxt)
        chain.append((H, Hs, u, a, apex, c, v, nxt))
        H, nxt = Hs, nxt + 1
    p0, p1, p3, _ = hy_penalty(H)
    check(p0 + p1 + p3 <= w, f"{G.name}: penalty")
    g, D = cpsat_tds(H)
    check(2 * g <= len(H) + p0 + p1 + p3, f"{G.name}: HY bound")
    for (Hp, Hs, u, a, b, c, v, m) in reversed(chain):
        D = lc_lift(Hp, Hs, u, a, b, c, v, m, D)
    check(is_tds(C.Fadj, D) and 2 * len(D) <= n + w, f"{G.name}: lifted TDS")
    SA = [x for x in D if C.side[x] == 0]
    SB = [x for x in D if C.side[x] == 1]
    S = min(SA, SB, key=len)
    check(is_isolating(G, S) and len(S) <= (n + w) // 4, f"{G.name}: final isolating set")
    return len(calG), len(D), len(S)


def gp2(k):
    import networkx as nx
    g = nx.Graph()
    for i in range(k):
        g.add_edge(("u", i), ("u", (i + 1) % k))
        g.add_edge(("u", i), ("v", i))
        g.add_edge(("v", i), ("v", (i + 2) % k))
    return g


def part_C():
    import networkx as nx
    print("=" * 78)
    print("PART C: the family G = H with the vertices of X replaced by triangles,")
    print("        H cubic of girth >= 5, X pairwise at distance >= 4 in H")
    print("=" * 78)
    bases = [
        ("Petersen", nx.petersen_graph()),
        ("Heawood", nx.heawood_graph()),
        ("dodecahedron", nx.dodecahedral_graph()),
        ("Pappus", nx.pappus_graph()),
        ("Desargues", nx.desargues_graph()),
        ("McGee", nx.LCF_graph(24, [12, 7, -7], 8)),
        ("Tutte-Coxeter", nx.LCF_graph(30, [-13, -9, 7, -7, 9, 13], 5)),
    ] + [(f"GP({k},2)", gp2(k)) for k in (7, 9, 10, 11, 12, 13)]
    print(f"{'base H':>14} {'girth':>5} {'|X|':>4} {'n':>4} {'w':>2} {'tri':>4} {'claw':>4} "
          f"{'iC6':>4} {'iota1':>5} {'n/4':>5} {'merged':>6} {'|D|':>4} {'|S|':>4}")
    for name, g in bases:
        g = nx.convert_node_labels_to_integers(g)
        H = Graph(g.number_of_nodes(), list(g.edges()), name)
        check(H.is_cubic() and H.connected() and girth(H) >= 5, f"{name}: base")
        gH = girth(H)
        Xs = [[0], far_set(H, 0)]
        if Xs[1] == Xs[0]:
            Xs = Xs[:1]
        for X in Xs:
            G = blow_up(H, X)
            G.name = f"{name}+{len(X)}"
            BL = blocks(G)
            check(BL["w"] == 0 and len(BL["isotri"]) == len(X) and not BL["diamonds"],
                  f"{G.name}: w != 0")
            check(all(not T["free"] and T["tame"] and len(T["nocommon"]) == 3 for T in BL["isotri"]),
                  f"{G.name}: triangles not tame")
            claw = has_induced_claw(G)
            c6 = has_induced_c6(G) is not None
            i1, _ = cpsat_iota1(G)
            check(i1 <= G.n // 4, f"{G.name}: conjecture")
            if G.n <= 16:
                ib, _ = iota1_exact(G)
                check(ib == i1, f"{G.name}: brute force disagrees with CP-SAT")
            k, d, s = family_pipeline(G, BL)
            print(f"{name:>14} {gH:>5} {len(X):>4} {G.n:>4} {BL['w']:>2} {len(BL['tris']):>4} "
                  f"{'yes' if claw else 'no':>4} {'yes' if c6 else 'no':>4} {i1:>5} "
                  f"{G.n // 4:>5} {k:>6} {d:>4} {s:>4}", flush=True)


# ----------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=16)
    ap.add_argument("--nmin", type=int, default=4)
    ap.add_argument("--skip-lc", action="store_true")
    ap.add_argument("--lcmax", type=int, default=7)
    ap.add_argument("--skip-family", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    part_A(args.nmax, args.nmin)
    if not args.skip_lc:
        part_B(args.lcmax)
    if not args.skip_family:
        part_C()
    print("=" * 78)
    print(f"total time {time.time() - t0:.0f}s; failures: {len(FAILS)}")
    print("ALL CHECKS PASSED" if not FAILS else "SOME CHECKS FAILED")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
