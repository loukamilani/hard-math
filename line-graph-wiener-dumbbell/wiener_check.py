# Independent check: Conjecture 69 of Knor-Skrekovski-Tepeh (arXiv:2303.11405; Conj. 7.9 of arXiv:1510.00800):
# "Among all graphs G on n vertices, W(L(G)) attains maximum for some dumbbell graph on n vertices."
# Dumbbell D_c(a,b): path v1..vc (c >= 1), v1 joined to a vertex of K_a, vc to a vertex of K_b; order a+b+c.
import sys, itertools
from math import comb as _comb
def comb(x, y): return _comb(x, y) if x >= 0 else 0
import networkx as nx

def W_line_bfs(G):
    L = nx.line_graph(G)
    return sum(sum(d.values()) for _, d in nx.all_pairs_shortest_path_length(L)) // 2

def dumbbell(a, b, c):
    G = nx.Graph()
    A = [('a', i) for i in range(a)]; B = [('b', i) for i in range(b)]; P = [('p', i) for i in range(c)]
    G.add_nodes_from(A + B + P)
    G.add_edges_from(itertools.combinations(A, 2)); G.add_edges_from(itertools.combinations(B, 2))
    G.add_edges_from(zip(P, P[1:]))
    G.add_edge(A[0], P[0]); G.add_edge(P[-1], B[0])
    return G

def W_line_dumbbell(a, b, c):
    # Edge classes on a line of positions: non-attachment K_a vertices at -1, u_a at 0, v_i at i (1..c),
    # u_b at c+1, non-attachment K_b vertices at c+2.  d_L(e,f) = 1 + min vertex distance, and the vertex
    # distance is |x - y| except between distinct non-attachment vertices of the same clique (distance 1).
    cls = []   # (multiplicity, p, q, tag)
    cls.append((comb(a - 1, 2), -1, -1, 'A2')); cls.append((a - 1, -1, 0, 'A1'))
    for i in range(0, c + 1): cls.append((1, i, i + 1, 'S'))
    cls.append((b - 1, c + 1, c + 2, 'B1')); cls.append((comb(b - 1, 2), c + 2, c + 2, 'B2'))
    def gap(e, f):
        (_, p1, q1, _), (_, p2, q2, _) = e, f
        if q1 < p2: return p2 - q1
        if q2 < p1: return p1 - q2
        return 0
    W = 0
    # pairs within the same clique handled exactly
    for side, m in (('A', a), ('B', b)):
        k = m - 1                               # non-attachment vertices
        e2 = comb(k, 2); e1 = k
        share22 = k * comb(k - 1, 2)            # pairs of K_k edges sharing a vertex
        W += share22 * 1 + (comb(e2, 2) - share22) * 2
        W += comb(e1, 2) * 1                    # all edges at the attachment vertex share it
        share12 = 2 * e2
        W += share12 * 1 + (e1 * e2 - share12) * 2
    # all other pairs: by positions (vertex distance = position difference; never two distinct same-clique
    # non-attachment vertices at the minimum, except within one clique, handled above)
    for i in range(len(cls)):
        for j in range(i, len(cls)):
            mi, mj = cls[i][0], cls[j][0]
            ti, tj = cls[i][3], cls[j][3]
            if ti[0] == tj[0] and ti[0] in 'AB': continue          # within one clique: done above
            if i == j:
                continue                                           # S classes have multiplicity 1
            g = gap(cls[i], cls[j])
            # A2 vs S/B etc: min distance from a non-attachment vertex (pos -1) is position difference: fine
            W += mi * mj * (1 + g)
    return W

# 1) validate the class formula against BFS on actual line graphs
bad = 0; cnt = 0
for n in range(3, 19):
    for a in range(1, n):
        for b in range(1, n - a):
            c = n - a - b
            if c < 1: continue
            cnt += 1
            if W_line_dumbbell(a, b, c) != W_line_bfs(dumbbell(a, b, c)): bad += 1
print(f'class formula = BFS on the line graph for all {cnt} dumbbells with n <= 18: {bad == 0}')
WK = lambda n: 2 * comb(comb(n, 2), 2) - n * comb(n - 1, 2)
print('K_n closed form = BFS for n <= 12:', all(WK(n) == W_line_bfs(nx.complete_graph(n)) for n in range(3, 13)))
# 2) K_n against the best dumbbell
first_fail = None
for n in range(4, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 171):
    best = max((W_line_dumbbell(a, b, n - a - b), a, b, n - a - b) for a in range(1, n) for b in range(1, a + 1) if n - a - b >= 1)
    if n in (4, 5, 10, 50, 100, 150, 160, 161, 162, 163, 164, 170):
        print(f'n={n}: W(L(K_n))={WK(n)}  best dumbbell W={best[0]} at (a,b,c)={best[1:]}  K_n larger: {WK(n) > best[0]}')
    if WK(n) <= best[0] and first_fail is None: first_fail = n
print('first n where some dumbbell reaches W(L(K_n)):', first_fail)
