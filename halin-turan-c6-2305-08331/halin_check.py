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

def report(name, children):
    adj, L = halin(children)
    n = len(adj); e = sum(len(a) for a in adj) // 2
    c6 = has_cycle_of_length(adj, 6)
    bound = Fraction(8, 5) * (n - 1)
    print(f'{name}: n={n} leaves={L} e={e} (= n-1+leaves: {e == n - 1 + L}); 6-cycle: {c6 is not None}; '
          f'conjectured bound 8(n-1)/5 = {float(bound)}; violated: {c6 is None and e > bound}')
    return adj

# sanity: 4- and 5-cycles exist in wheels, and a 6-cycle exists in the wheel W_6
w6 = [[1, 2, 3, 4, 5, 6]] + [[] for _ in range(6)]
adj, L = halin(w6); print('wheel W6 has a 6-cycle:', has_cycle_of_length(adj, 6) is not None)
counts32 = [3,0,0,2,0,2,2,0,2,0,0,3,3,0,0,0,2,2,2,0,0,0,2,0,2,0,0,4,0,0,0,0]
report('n=32 witness', tree_from_preorder(counts32))

def H_m(m):
    # root with 2m children alternating S4 (a vertex with 4 leaf children) and X (11-vertex branch)
    children = [[]]
    def new(): children.append([]); return len(children) - 1
    for t in range(2 * m):
        if t % 2 == 0:
            s = new(); children[0].append(s)
            for _ in range(4): children[s].append(new())
        else:
            x = new(); children[0].append(x)
            y = new(); z = new(); children[x] += [y, z]
            y1 = new(); children[y].append(y1)
            p1 = new(); p2 = new(); children[y1] += [p1, p2]
            p3 = new(); children[y].append(p3)
            p4 = new(); children[z].append(p4)
            z1 = new(); children[z].append(z1)
            p5 = new(); p6 = new(); children[z1] += [p5, p6]
    return children
for m in range(2, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 6):
    report(f'H_{m}', H_m(m))

# second, independent 6-cycle test with networkx (simple_cycles with a length bound)
import networkx as nx
for name, ch in [('n=32 witness', tree_from_preorder(counts32)), ('H_2', H_m(2)), ('H_3', H_m(3))]:
    adj, L = halin(ch)
    G = nx.Graph([(u, v) for u in range(len(adj)) for v in adj[u] if u < v])
    lens = sorted({len(c) for c in nx.simple_cycles(G, length_bound=8)})
    print(f'networkx: {name}: planar={nx.check_planarity(G)[0]}, cycle lengths <= 8 present: {lens}; has 6-cycle: {6 in lens}')
