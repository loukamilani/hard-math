"""Finite verifications used in the proof of item 6(ii):  mu_2^2 >= 4*lambda_2 + 1."""
import itertools, math, numpy as np, networkx as nx
def lap_spec(G): return np.sort(nx.laplacian_spectrum(G))[::-1]
def adj_spec(G): return np.sort(nx.adjacency_spectrum(G).real)[::-1]
print("(A) two vertices of degree >= 3: every union of a 3-star at u and a 3-star at v has mu_2 >= 3")
worst = 9
for adjacent in (False, True):
    for t in range(0, 4):                 # number of common neighbours (other than u, v themselves)
        ku = 3 - (1 if adjacent else 0)   # neighbours of u other than v
        if t > ku: continue
        G = nx.Graph(); G.add_nodes_from(["u", "v"])
        if adjacent: G.add_edge("u", "v")
        for i in range(t): G.add_edge("u", ("c", i)); G.add_edge("v", ("c", i))
        for i in range(ku - t): G.add_edge("u", ("a", i)); G.add_edge("v", ("b", i))
        assert G.degree("u") == 3 and G.degree("v") == 3
        mu = lap_spec(G); worst = min(worst, mu[1])
        print(f"    u~v: {adjacent!s:5}  common neighbours: {t}  vertices: {G.number_of_nodes()}  mu_2 = {mu[1]:.6f}")
print("    smallest mu_2 over the cases:", round(worst, 9))
print("(B) blocks of the Laplacian with the hub deleted: second largest eigenvalue for L >= 6")
for L in (6, 7, 8, 20):
    leg = 2 * np.eye(L) - np.eye(L, k=1) - np.eye(L, k=-1); leg[-1, -1] = 1
    pet = 2 * np.eye(L) - np.eye(L, k=1) - np.eye(L, k=-1)
    e1 = np.sort(np.linalg.eigvalsh(leg))[::-1]; e2 = np.sort(np.linalg.eigvalsh(pet))[::-1]
    print(f"    L={L:2d}: leg {e1[1]:.6f} (formula {2 + 2*math.cos(4*math.pi/(2*L+1)):.6f})   petal {e2[1]:.6f} (formula {2 + 2*math.cos(2*math.pi/(L+1)):.6f})")
print("(C) minimal one-hub graphs for 2 <= L <= 5: need mu_2 >= sqrt(8 cos(pi/(L+1)) + 1)")
ok = True
for L in range(2, 6):
    need = math.sqrt(8 * math.cos(math.pi / (L + 1)) + 1)
    S = nx.Graph(); nx.add_path(S, ["h"] + [("p", i) for i in range(L)]); S.add_edge("h", "x"); S.add_edge("h", "y")
    P = nx.Graph(); nx.add_cycle(P, ["h"] + [("p", i) for i in range(L)]); P.add_edge("h", "x")
    ms, mp = lap_spec(S)[1], lap_spec(P)[1]; ok &= ms >= need and mp >= need
    print(f"    L={L}: need {need:.6f}   spider S(L,1,1): mu_2 = {ms:.6f}   cycle C_{L+1} with a pendant vertex: mu_2 = {mp:.6f}")
print("    all minimal graphs pass:", ok)
print("(D) paths and cycles")
w = 9e9
for n in range(3, 20001):
    mu2 = 2 + 2 * math.cos(2 * math.pi / n); l2 = 2 * math.cos(2 * math.pi / (n + 1)); w = min(w, mu2 ** 2 - 4 * l2 - 1)
    mu2c = 2 + 2 * math.cos(2 * math.pi / n) if n % 2 == 0 else 2 + 2 * math.cos(math.pi / n); l2c = 2 * math.cos(2 * math.pi / n); w = min(w, mu2c ** 2 - 4 * l2c - 1)
print("    smallest margin on paths and cycles with 3..20000 vertices:", w)
