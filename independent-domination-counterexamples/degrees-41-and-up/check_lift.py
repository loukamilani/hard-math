"""Check the hypothesis used to extend the t = 14 examples to every t >= 14: for t = 14 and s = -1, +1 there is a
maximal-matching pattern of the stated size in which every unmatched copy lies in a clause class (vertices 36..59
of H1, an independent set). Adding t - 14 matched pairs on each of the 18 variable edges and t - 14 unmatched
copies in each clause class then gives a maximal matching of G_{t,s} of size gamma_14 + 18 (t - 14)."""
import json, networkx as nx, numpy as np
from ortools.sat.python import cp_model
J = json.load(open("base_H1.json"))
H = nx.Graph(); H.add_nodes_from(range(60)); H.add_edges_from(map(tuple, J["edges"]))
eps = np.array([J["eps"][i] for i in range(60)])
clauses = set(range(36, 60)); assert all(not H.has_edge(a, b) for a in clauses for b in clauses)
var_edges = [(2*j, 2*j+1) for j in range(18)]; assert all(H.has_edge(*e) for e in var_edges)
for s in (-1, 1):
    w = 14 + s * eps
    m = cp_model.CpModel(); E = list(H.edges())
    mm = {e: m.NewIntVar(0, 20, f"m{e}") for e in E}
    for u in range(60):
        z = int(w[u]) - sum(mm[e] for e in E if u in e)
        m.Add(z >= 0)
        if u not in clauses: m.Add(z == 0)
    m.Minimize(sum(mm.values()))
    sol = cp_model.CpSolver(); sol.parameters.num_workers = 1; sol.parameters.max_time_in_seconds = 600
    r = sol.Solve(m)
    print(f"s={s:+d}: degree {42+s}: pattern with unmatched copies only in clause classes, minimum size {int(sol.ObjectiveValue())} ({sol.StatusName(r)})")
