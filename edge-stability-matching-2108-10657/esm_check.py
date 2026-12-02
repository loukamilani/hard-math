# Independent check: counterexample to Conjecture 1 of arXiv:2108.10657 (Akbari et al., EJC 2023):
# "For every graph G there exists a minimum mitigating set which is a matching."
# A mitigating set F: chi'(G \ F) < chi'(G) (edges deleted, vertices kept).
import itertools, networkx as nx
E = [('a1','s'),('s','b1'),('a2','t'),('t','b2'),('t','p'),('a3','x'),('x','y'),('y','z'),('z','b3'),
     ('a1','b2'),('a1','b3'),('a2','b1'),('a2','b3'),('a3','b1'),('a3','b2')]
G = nx.Graph(E)
print('vertices', G.number_of_nodes(), 'edges', G.number_of_edges(), 'max degree', max(d for _, d in G.degree()),
      'graph6', nx.to_graph6_bytes(G, header=False).decode().strip(), 'planar', nx.check_planarity(G)[0])
def chromatic_index(H):
    # exact edge-chromatic number by backtracking (small graphs)
    edges = list(H.edges())
    if not edges: return 0
    D = max(d for _, d in H.degree())
    for k in (D, D + 1):
        col = {}
        order = sorted(edges, key=lambda e: -(H.degree(e[0]) + H.degree(e[1])))
        def bt(i):
            if i == len(order): return True
            u, v = order[i]
            used = {col[e] for e in col if (u in e or v in e)}
            for c in range(k):
                if c not in used:
                    col[(u, v)] = c
                    if bt(i + 1): return True
                    del col[(u, v)]
            return False
        if bt(0): return k
    return D + 1
chi = chromatic_index(G)
print("chi'(G) =", chi)
def mitigating(F):
    H = G.copy(); H.remove_edges_from(F)
    return chromatic_index(H) < chi
mins = None
for size in range(1, 6):
    sets = [F for F in itertools.combinations(E, size) if mitigating(F)]
    if sets:
        mins = sets; print(f'es(G) = {size}; number of minimum mitigating sets: {len(sets)}')
        break
is_matching = lambda F: len({v for e in F for v in e}) == 2 * len(F)
print('some minimum mitigating set is a matching:', any(is_matching(F) for F in mins))
print('example minimum mitigating set:', mins[0], ' matching:', is_matching(mins[0]))
mm = min(k for k in range(1, 8) if any(mitigating(F) for F in itertools.combinations(E, k) if is_matching(F)))
print('smallest mitigating matching has size', mm)

# The family: attach a path of length k at the pendant vertex p (k = 1..3); the minimum mitigating sets
# still contain no matching.
for k in range(1, 4):
    G = nx.Graph(E + [(('p' if i == 0 else f'q{i}'), f'q{i+1}') for i in range(k)])
    Ek = list(G.edges())
    chi = chromatic_index(G)
    def mit(F):
        H = G.copy(); H.remove_edges_from(F); return chromatic_index(H) < chi
    for size in range(1, 6):
        ms = [F for F in itertools.combinations(Ek, size) if mit(F)]
        if ms: break
    print(f'path of length {k} at p: n={G.number_of_nodes()}, chi\'={chi}, es={size}, '
          f'some minimum mitigating set is a matching: {any(is_matching(F) for F in ms)}')
