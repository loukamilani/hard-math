"""The finite checks behind the proof of item 6(iii),  mu_1^2 >= 4*lambda_2 + 8.

Let C10 be the set of connected graphs on 10 vertices with maximum degree <= 3 and mu_1 < sqrt(20).
(The list is built with a tolerance that can only make it larger, which is the safe direction.)
The proof in the README needs three facts about C10:
  (A) every graph in C10 has radius at least 4;
  (B) every graph in C10 with a vertex of degree 3 has mu_1^2 >= 179/10;
  (C) with the weights F below, indexed by the type of a vertex (its degree and the sorted degrees of
      its neighbours), every vertex v of every graph in C10 satisfies
          sum of F[type(u)] over the neighbours u of v  <=  (99/40) * F[type(v)].
(A) is combinatorial; (B) and (C) are checked in exact rational arithmetic.
Usage: python3 item6iii_local.py        (needs nauty-geng and networkx)
"""
import subprocess, numpy as np, networkx as nx
from fractions import Fraction as Fr
ELL = Fr(99, 40)
F = {(1, (2,)): Fr(1), (1, (3,)): Fr(1),
     (2, (1, 2)): Fr(261, 250), (2, (1, 3)): Fr(59, 50), (2, (2, 2)): Fr(1279, 1000),
     (2, (2, 3)): Fr(1581, 1000), (2, (3, 3)): Fr(1569, 1000),
     (3, (1, 1, 2)): Fr(181, 125), (3, (1, 2, 2)): Fr(1683, 1000), (3, (1, 2, 3)): Fr(1857, 1000),
     (3, (1, 3, 3)): Fr(493, 200), (3, (2, 2, 2)): Fr(959, 500), (3, (2, 2, 3)): Fr(81, 40),
     (3, (2, 3, 3)): Fr(2633, 1000)}
def c10():
    out = []
    p = subprocess.run(["nauty-geng", "-q", "-c", "-D3", "10"], capture_output=True)
    lines = p.stdout.split()
    for g6 in lines:
        G = nx.from_graph6_bytes(g6)
        L = nx.laplacian_matrix(G).toarray().astype(float)
        if np.linalg.eigvalsh(L)[-1] < 20 ** 0.5 + 1e-7: out.append((g6.decode(), G))
    return len(lines), out
def vtype(G, v): return (G.degree(v), tuple(sorted(G.degree(u) for u in G[v])))
def mu1_lower(G):
    """An exact rational lower bound for mu_1: the Rayleigh quotient of a rational vector."""
    nodes = list(G); L = nx.laplacian_matrix(G, nodelist=nodes).toarray().astype(float)
    x = np.linalg.eigh(L)[1][:, -1]; xr = [Fr(int(round(t * 10 ** 9))) for t in x]
    num = sum((xr[nodes.index(u)] - xr[nodes.index(v)]) ** 2 for u, v in G.edges())
    return num / sum(t * t for t in xr)
if __name__ == "__main__":
    total, graphs = c10()
    print(f"connected graphs on 10 vertices with maximum degree <= 3: {total}; with mu_1 < sqrt(20): {len(graphs)}")
    okA = all(nx.radius(G) >= 4 for _, G in graphs)
    print("(A) smallest radius:", min(nx.radius(G) for _, G in graphs), "->", "ok" if okA else "FAIL")
    okB = True; worstB = None
    for g6, G in graphs:
        if max(d for _, d in G.degree()) < 3: continue
        q = mu1_lower(G)
        if worstB is None or q < worstB[0]: worstB = (q, g6)
        if q * q < Fr(179, 10): okB = False
    print(f"(B) smallest certified mu_1: {float(worstB[0]):.6f} at {worstB[1]}; sqrt(17.9) = {17.9 ** 0.5:.6f} ->", "ok" if okB else "FAIL")
    okC = True; worstC = (Fr(0), None); configs = set()
    for g6, G in graphs:
        for v in G:
            tv = vtype(G, v); tus = tuple(sorted(vtype(G, u) for u in G[v]))
            if tv not in F or any(t not in F for t in tus): okC = False; print("   type without a weight:", g6, tv, tus); continue
            ratio = sum(F[t] for t in tus) / F[tv]; configs.add((tv, tus))
            if ratio > worstC[0]: worstC = (ratio, (tv, tus))
            if ratio > ELL: okC = False
    print(f"(C) {len(configs)} local configurations; largest ratio {worstC[0]} = {float(worstC[0]):.5f} at {worstC[1]}; 99/40 = {float(ELL)} ->", "ok" if okC else "FAIL")
    print("ALL CHECKS PASS" if okA and okB and okC else "SOME CHECK FAILED")
