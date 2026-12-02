"""Counterexamples to eleven statements that the archive of arXiv:2611.03879 lists as open ("ouverte").

For each graph, the invariants are recomputed from scratch: the rank of the adjacency matrix exactly
(sympy), adjacency and Laplacian eigenvalues to 50 digits (mpmath), the Randic index and the radius
(networkx). Each archive statement is then evaluated literally, as written in the archive's index.
Usage: python3 archive_refutations.py        (needs networkx, sympy, mpmath)
"""
import networkx as nx, sympy as sp, mpmath as mp
mp.mp.dps = 50
sqrt, log, pw = mp.sqrt, mp.log, mp.power

def invariants(g6):
    G = nx.from_graph6_bytes(g6.encode()); nodes = list(G)
    assert nx.is_connected(G)
    A = sp.Matrix(nx.to_numpy_array(G, nodelist=nodes).astype(int))
    L = sp.diag(*[G.degree(v) for v in nodes]) - A
    ev = sorted(mp.eigsy(mp.matrix(A.tolist()), eigvals_only=True), reverse=True)
    mu = sorted(mp.eigsy(mp.matrix(L.tolist()), eigvals_only=True), reverse=True)
    R = mp.fsum(1 / sqrt(G.degree(u) * G.degree(v)) for u, v in G.edges())
    return G, dict(rk=A.rank(), l1=ev[0], l2=ev[1], mu1=mu[0], mu2=mu[1], R=R, rad=nx.radius(G))

# archive id: (statement as in the archive index, graph6 of the counterexample, lhs, rhs)
CASES = [
 ("720695", "λ2 ≤ (sqrt(sqrt(sqrt(rank(A)))) ^ Randić)", "I?ouPzMLo", lambda x: (x['l2'], pw(sqrt(sqrt(sqrt(x['rk']))), x['R']))),
 ("732667", "λ2 ≤ sqrt((sqrt(sqrt(rank(A))) ^ Randić))", "I?ouPzMLo", lambda x: (x['l2'], sqrt(pw(sqrt(sqrt(x['rk'])), x['R'])))),
 ("736731", "λ2 ≤ sqrt(sqrt((sqrt(rank(A)) ^ Randić)))", "I?ouPzMLo", lambda x: (x['l2'], sqrt(sqrt(pw(sqrt(x['rk']), x['R']))))),
 ("738071", "λ2 ≤ sqrt(sqrt(sqrt((rank(A) ^ Randić))))", "I?ouPzMLo", lambda x: (x['l2'], sqrt(sqrt(sqrt(pw(x['rk'], x['R'])))))),
 ("861166", "rad ≤ (2 * (Randić - λ2))", "ICdcrHdu?", lambda x: (mp.mpf(x['rad']), 2 * (x['R'] - x['l2']))),
 ("1053490", "λ2 ≤ (Randić - (rad / 2))", "ICdcrHdu?", lambda x: (x['l2'], x['R'] - mp.mpf(x['rad']) / 2)),
 ("121183", "λ2 ≤ (sqrt(log(rank(A))) ^ Randić)", "JiPC?CA?_C?", lambda x: (x['l2'], pw(sqrt(log(x['rk'])), x['R']))),
 ("123215", "λ2 ≤ sqrt((log(rank(A)) ^ Randić))", "JiPC?CA?_C?", lambda x: (x['l2'], sqrt(pw(log(x['rk']), x['R'])))),
 ("715458", "λ2 ≤ (log(rank(A)) ^ (Randić / 2))", "JiPC?CA?_C?", lambda x: (x['l2'], pw(log(x['rk']), x['R'] / 2))),
 ("753029", "μ2 ≤ (1 + (2 ^ λ1))", "MhG`@A??G@?C?G?G?", lambda x: (x['mu2'], 1 + pw(2, x['l1']))),
 ("120595", "λ2 ≤ (log(rank(A)) ^ λ1)", "RiPAA@?OC??@?A?A?@??O?A??G??O?", lambda x: (x['l2'], pw(log(x['rk']), x['l1']))),
]
if __name__ == "__main__":
    cache = {}; allok = True
    for cid, text, g6, f in CASES:
        if g6 not in cache: cache[g6] = invariants(g6)
        G, x = cache[g6]; lhs, rhs = f(x); bad = lhs > rhs
        allok &= bool(bad)
        print(f"id {cid}: {text}")
        print(f"   graph {g6}: {G.number_of_nodes()} vertices, {G.number_of_edges()} edges, tree={nx.is_tree(G)}, rank={x['rk']}, radius={x['rad']}, "
              f"Randic={mp.nstr(x['R'], 12)}, lambda1={mp.nstr(x['l1'], 12)}, lambda2={mp.nstr(x['l2'], 12)}, mu1={mp.nstr(x['mu1'], 12)}, mu2={mp.nstr(x['mu2'], 12)}")
        print(f"   left side {mp.nstr(lhs, 15)} > right side {mp.nstr(rhs, 15)}: {bad} (difference {mp.nstr(lhs - rhs, 8)})")
    print("ALL ELEVEN STATEMENTS VIOLATED" if allok else "SOME STATEMENT NOT VIOLATED")
