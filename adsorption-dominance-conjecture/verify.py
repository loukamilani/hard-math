"""Exact check of the 15-vertex counterexamples to Conjecture 5.2 of arXiv:2611.14718.

Sequential model: repeatedly occupy a uniformly random available vertex and block its neighbours
(random sequential adsorption); N_seq is the number of occupied vertices at the end.
Static model: a maximal independent set chosen uniformly at random; N_stat is its size.
The conjecture says P(N_stat <= k) >= P(N_seq <= k) for every k when the maximum degree is at most 3.
Everything is computed with exact fractions; the static law by brute force over all vertex subsets.
Usage: python3 verify.py
"""
from fractions import Fraction as Fr
from functools import lru_cache

GRAPHS = {
    "tree": [(0, 7), (0, 12), (1, 8), (1, 12), (2, 9), (2, 13), (3, 10), (3, 13), (4, 11), (4, 14),
             (5, 12), (6, 13), (7, 14), (9, 14)],
    "unicyclic, 5-cycle": [(0, 7), (0, 11), (0, 14), (1, 8), (1, 12), (1, 14), (2, 9), (2, 12), (3, 10),
                           (3, 13), (4, 11), (5, 12), (6, 13), (6, 14), (8, 13)],
    "unicyclic, triangle": [(0, 7), (0, 11), (0, 14), (1, 8), (1, 12), (1, 14), (2, 9), (2, 12), (3, 10),
                            (3, 13), (4, 11), (5, 12), (6, 13), (8, 13), (8, 14)],
}

def laws(n, edges):
    adj = [0] * n
    for u, v in edges: adj[u] |= 1 << v; adj[v] |= 1 << u
    closed = [adj[v] | (1 << v) for v in range(n)]
    @lru_cache(None)
    def seq(avail):
        if avail == 0: return {0: Fr(1)}
        vs = [v for v in range(n) if avail >> v & 1]; out = {}
        for v in vs:
            for k, p in seq(avail & ~closed[v]).items(): out[k + 1] = out.get(k + 1, Fr(0)) + p / len(vs)
        return out
    count = {}
    for S in range(1 << n):
        dom = 0; ok = True
        for v in range(n):
            if S >> v & 1:
                if adj[v] & S: ok = False; break
                dom |= closed[v]
        if ok and dom == (1 << n) - 1:
            k = bin(S).count("1"); count[k] = count.get(k, 0) + 1
    total = sum(count.values())
    return seq((1 << n) - 1), {k: Fr(c, total) for k, c in count.items()}, total

if __name__ == "__main__":
    for name, edges in GRAPHS.items():
        n = 15; deg = [0] * n
        for u, v in edges: deg[u] += 1; deg[v] += 1
        s, st, total = laws(n, edges)
        print(f"{name}: {n} vertices, {len(edges)} edges, maximum degree {max(deg)}, {total} maximal independent sets")
        cs = ct = Fr(0)
        for k in sorted(set(s) | set(st)):
            cs += s.get(k, Fr(0)); ct += st.get(k, Fr(0))
            note = "   <-- the conjectured inequality fails" if ct < cs else ""
            print(f"   k={k}:  P(N_stat<=k) = {ct}   P(N_seq<=k) = {cs}{note}")
