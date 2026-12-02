# Independent check of the counterexamples to Conjecture 1 of arXiv:2305.08331 (Paulos):
#   for n >= 21, ex_H(n, C6) <= (8/5)(n-1).
# A Halin graph = plane tree with no vertex of degree 2 + a cycle through its leaves in planar (DFS) order.
import sys, itertools
from fractions import Fraction

def tree_from_preorder(counts):
    # counts[i] = number of children of the i-th vertex in preorder
    parent = [-1] * len(counts); children = [[] for _ in counts]
    stack = []; idx = 0
    def build():
        nonlocal idx
        v = idx; idx += 1
        for _ in range(counts[v]):
            c = idx; parent[c] = v; children[v].append(c); build()
        return v
    build()
    assert idx == len(counts)
    return children

def halin(children):
    n = len(children)
    adj = [set() for _ in range(n)]
    for v, cs in enumerate(children):
        for c in cs: adj[v].add(c); adj[c].add(v)
    # tree condition: no vertex of degree 2 (root degree = #children; others #children + 1)
    for v in range(n):
        assert len(adj[v]) != 2, f'degree-2 vertex {v}'
    leaves = []
    def dfs(v):
        if not children[v]: leaves.append(v)
        for c in children[v]: dfs(c)
    dfs(0)
    L = len(leaves)
    for a, b in zip(leaves, leaves[1:] + leaves[:1]):
        assert b not in adj[a]
        adj[a].add(b); adj[b].add(a)
    return adj, L

def has_cycle_of_length(adj, k):
    # search simple cycles of length k with smallest vertex as start (independent DFS)
    n = len(adj)
    for s in range(n):
        stack = [(s, [s])]
        while stack:
            v, path = stack.pop()
            if len(path) == k:
                if s in adj[v]: return path
                continue
            for w in adj[v]:
                if w > s and w not in path:
                    stack.append((w, path + [w]))
    return None

