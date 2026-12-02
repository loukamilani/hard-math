"""Finite checks behind the proofs in ARCHIVE_LEMMAS.md.

 (1) mined_6:  R^2 <= (m^2+2)/3 on every connected graph with at most 4 edges.
 (2) mined_19: lambda_2 <= (m-1)/3 on every connected graph with at most 10 edges.
 (3) mined_20: exact rational certificates  lambda_1 >= 20526/10000  (which exceeds x* = 2.052500...)
     for the graphs used in the structure lemma, via the Collatz-Wielandt bound
     lambda_1 >= min_i (A y)_i / y_i for a positive rational vector y;
     and the inequality sqrt(mu_2) <= 2*lambda_1 - c on the 38 small trees, at 40 digits.
Usage: python3 archive_lemma_checks.py        (needs nauty-geng, networkx, mpmath)
"""
import subprocess, itertools, numpy as np, networkx as nx
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 40
C = mp.sqrt(5) + 1 - mp.sqrt(2)
XSTAR = (2 * C + mp.sqrt(C * C + 3)) / 3
def geng(n, emin, emax):
    p = subprocess.run(["nauty-geng", "-q", "-c", str(n), f"{emin}:{emax}"], capture_output=True)
    return [nx.from_graph6_bytes(s) for s in p.stdout.split()]
def cw_lower(G):
    """Exact lower bound for lambda_1 from a rationalised Perron vector."""
    nodes = list(G); A = nx.to_numpy_array(G, nodelist=nodes)
    y = np.abs(np.linalg.eigh(A)[1][:, -1]); yr = [Fr(int(round(t * 10 ** 12)) + 1) for t in y]
    idx = {v: i for i, v in enumerate(nodes)}
    return min(sum(yr[idx[u]] for u in G[v]) / yr[idx[v]] for v in nodes)
def spider(*arms):
    G = nx.Graph(); G.add_node("o")
    for a, L in enumerate(arms):
        prev = "o"
        for k in range(L): G.add_edge(prev, (a, k)); prev = (a, k)
    return G
def cycle_pendant(j):
    G = nx.cycle_graph(j); G.add_edge(0, "p"); return G
def Y(p, L):
    """u with two leaves, a path of length p from u to v, one leaf at v, and a tail of L vertices beyond v."""
    G = nx.Graph(); G.add_edge("u", "l1"); G.add_edge("u", "l2"); prev = "u"
    for k in range(1, p + 1): G.add_edge(prev, ("s", k)); prev = ("s", k)
    v = prev; G.add_edge(v, "lv")
    for k in range(L): G.add_edge(prev, ("t", k)); prev = ("t", k)
    return G
def top_eigs(M, k):
    E = mp.eigsy(mp.matrix(M.tolist()), eigvals_only=True); vals = sorted([E[i] for i in range(len(E))], reverse=True)
    return vals[:k]
if __name__ == "__main__":
    ok = True
    # (1)
    worst = min(((G.number_of_edges() ** 2 + 2) / 3 - sum((G.degree(u) * G.degree(v)) ** -0.5 for u, v in G.edges()) ** 2, G.number_of_edges())
                for n in range(2, 6) for G in geng(n, n - 1, 4))
    print(f"(1) mined_6 on connected graphs with at most 4 edges: smallest (m^2+2)/3 - R^2 = {worst[0]:.2e}"); ok &= worst[0] > -1e-12
    # (2)
    cnt = 0; worst = 9.0
    for n in range(2, 12):
        for G in geng(n, n - 1, 10):
            cnt += 1; worst = min(worst, (G.number_of_edges() - 1) / 3 - np.linalg.eigvalsh(nx.to_numpy_array(G))[-2])
    print(f"(2) mined_19 on the {cnt} connected graphs with at most 10 edges: smallest (m-1)/3 - lambda_2 = {worst:.2e}"); ok &= worst > -1e-12
    # (3a)
    print(f"(3) x* = {mp.nstr(XSTAR, 12)};  threshold 2.0526 > x*: {mp.mpf(20526) / 10000 > XSTAR}"); ok &= bool(mp.mpf(20526) / 10000 > XSTAR)
    K14e = nx.star_graph(4); K14e.add_edge(1, 2)
    certs = {"K_{1,4} + edge": K14e, "spider 2,1,1,1": spider(2, 1, 1, 1), "T(1,7,7)": spider(1, 7, 7)}
    certs.update({f"C_{j} + pendant": cycle_pendant(j) for j in range(3, 15)})
    certs.update({f"Y({p},{L})": Y(p, L) for p, L in ((1, 2), (2, 3), (3, 3), (4, 4), (5, 4))})
    low = min((cw_lower(G), name) for name, G in certs.items())
    print(f"    {len(certs)} certificates; smallest certified lower bound for lambda_1: {float(low[0]):.6f} at {low[1]}"); ok &= low[0] >= Fr(20526, 10000)
    # (3b) the 38 small trees: paths P_2..P_9 and spiders T(a,b,c), a <= b <= c, b + c <= 8
    trees = {f"P_{n}": nx.path_graph(n) for n in range(2, 10)}
    trees.update({f"T({a},{b},{c})": spider(a, b, c) for a in range(1, 9) for b in range(a, 9) for c in range(b, 9) if b + c <= 8})
    res = []
    for name, G in trees.items():
        A = nx.to_numpy_array(G); L = np.diag(A.sum(1)) - A
        l1 = top_eigs(A.astype(int), 1)[0]; mu2 = top_eigs(L.astype(int), 2)[1]
        res.append((2 * l1 - C - mp.sqrt(max(mu2, mp.mpf(0))), name))   # mu_2 = 0 for P_2 up to rounding
    res.sort()
    print(f"    {len(trees)} small trees; smallest slack {mp.nstr(res[0][0], 5)} at {res[0][1]}, next {mp.nstr(res[1][0], 5)} at {res[1][1]}")
    ok &= len(trees) == 38 and res[0][1] == "P_4" and abs(res[0][0]) < mp.mpf(10) ** -30 and res[1][0] > 0.006
    print("ALL CHECKS PASS" if ok else "SOME CHECK FAILED")
