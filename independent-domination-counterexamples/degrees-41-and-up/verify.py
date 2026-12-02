"""Counterexamples to i(G) <= gamma_e(G) for r-regular graphs with r = 3t + 1 and r = 3t - 1, t >= 14.

The base H1 (base_H1.json) is the cubic formula graph of an unsatisfiable 3-CNF with 18 variables and 24
clauses: two adjacent vertices per variable (x and not-x), one vertex per clause joined to its three literals.
eps is an integer vector with A eps = 1 (A = adjacency matrix of H1). For s = +1 or -1 and t >= 14,
G_{t,s} = H1[t + s*eps] replaces each vertex u by t + s*eps(u) pairwise non-adjacent copies and joins the
copies of u and v completely whenever uv is an edge of H1. G_{t,s} is (3t + s)-regular.

Checks, all exact (CP-SAT proves optimality):
 (1) H1 is cubic and connected and A eps = 1;
 (2) i(G_{t,s}) = minimum weight of a maximal independent set of H1 with weights t + s*eps
     (a maximal independent set of a blow-up is a union of whole classes, because copies of a vertex are
     non-adjacent twins);
 (3) gamma_e(G_{t,s}) <= the optimum of the "matching pattern" model on H1: m_uv >= 0 matched pairs on each
     edge uv, z_u = w_u - sum_v m_uv >= 0 unmatched copies in class u, and no edge uv of H1 with z_u > 0 and
     z_v > 0 (so the matching is maximal). Any pattern is realised by an actual matching of G, because the
     copies of adjacent classes are completely joined; the script builds it explicitly for t = 14 and checks
     it is a maximal matching of the explicit graph;
 (4) the comparison i > gamma_e.
Usage: python3 verify.py [tmax]     (needs networkx and ortools)
"""
import json, sys, networkx as nx, numpy as np
from ortools.sat.python import cp_model
J = json.load(open("base_H1.json"))
H = nx.Graph(); H.add_nodes_from(range(60)); H.add_edges_from(map(tuple, J["edges"]))
eps = np.array([J["eps"][i] if isinstance(J["eps"], list) else J["eps"][str(i)] for i in range(60)])
A = nx.to_numpy_array(H, nodelist=range(60)).astype(int)
assert all(d == 3 for _, d in H.degree()) and nx.is_connected(H) and (A @ eps == 1).all()
def solve(m):
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 600; s.parameters.num_workers = 1
    r = s.Solve(m); assert s.StatusName(r) == "OPTIMAL", s.StatusName(r); return s
def min_weight_mis(w):
    m = cp_model.CpModel(); x = [m.NewBoolVar(f"x{u}") for u in range(60)]
    for u, v in H.edges(): m.AddBoolOr([x[u].Not(), x[v].Not()])
    for u in range(60): m.AddBoolOr([x[u]] + [x[v] for v in H[u]])
    m.Minimize(sum(int(w[u]) * x[u] for u in range(60))); return int(solve(m).ObjectiveValue())
def min_pattern(w):
    m = cp_model.CpModel(); E = list(H.edges())
    mm = {e: m.NewIntVar(0, int(max(w)), f"m{e}") for e in E}
    z = [m.NewIntVar(0, int(w[u]), f"z{u}") for u in range(60)]; pos = [m.NewBoolVar(f"p{u}") for u in range(60)]
    for u in range(60):
        m.Add(z[u] == int(w[u]) - sum(mm[e] for e in E if u in e))
        m.Add(z[u] == 0).OnlyEnforceIf(pos[u].Not())
    for u, v in E: m.AddBoolOr([pos[u].Not(), pos[v].Not()])
    m.Minimize(sum(mm.values())); s = solve(m)
    return int(s.ObjectiveValue()), {e: s.Value(mm[e]) for e in E}
def blowup(w):
    cls = {}; k = 0
    for u in range(60): cls[u] = list(range(k, k + int(w[u]))); k += int(w[u])
    G = nx.Graph(); G.add_nodes_from(range(k))
    for u, v in H.edges(): G.add_edges_from((a, b) for a in cls[u] for b in cls[v])
    return G, cls
tmax = int(sys.argv[1]) if len(sys.argv) > 1 else 14   # larger t is covered by the proof in README.md; the pattern model gets slow
print("H1: 60 vertices, cubic, connected, A eps = 1; i(H1) =", min_weight_mis(np.ones(60, int)))
for t in range(14, tmax + 1):
    for s in (-1, 1):
        w = t + s * eps; assert (w >= 1).all()
        i_val = min_weight_mis(w); ge, pat = min_pattern(w)
        line = f"t={t:2d} s={s:+d}: degree {3*t+s}, {int(w.sum())} vertices, i = {i_val}, gamma_e <= {ge}, i - gamma_e >= {i_val - ge}"
        if t == 14:
            G, cls = blowup(w); used = {u: 0 for u in range(60)}; M = []
            for (u, v), c in pat.items():
                for _ in range(c): M.append((cls[u][used[u]], cls[v][used[v]])); used[u] += 1; used[v] += 1
            covered = {x for e in M for x in e}
            assert set(d for _, d in G.degree()) == {3*t+s} and nx.is_connected(G)
            assert all(G.has_edge(a, b) for a, b in M) and len(covered) == 2 * len(M)
            assert all(a in covered or b in covered for a, b in G.edges())
            line += f"; explicit maximal matching of size {len(M)} checked on the {G.number_of_edges()}-edge graph"
        print(line, flush=True)
