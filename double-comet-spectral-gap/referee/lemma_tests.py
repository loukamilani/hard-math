"""Referee stress test of the new Lemmas J, M, R (and of the paper's (6.12)/(6.13) budgets
they rely on) on rooted trees.  Floating point (numpy eigh), tolerance 1e-9.

For each rooted tree (H, a) with r = rho(H) > 2 and for EVERY Perron maximum w nearest to a
(ties tested separately) we compute
  h, D = dist(a,w), N = floor(r^2), E = h - N - D, d = deg w, j = N - d,
  s = #{v : dist(w,v) = 2}, qc = #vertices outside (ball_2(w) u path(a,w)),
and test:
  L41   E >= 0
  CNT   s = j + E + 1 - qc  (D >= 2),  s = j + E + D - 1 - qc (D <= 1);  qc <= E
  J     0 <= j <= E + r/(r-1)  and  j <= E if D <= 1
  612   ||A(H-w)||^2 < Phi(E+j),  s <= E+j+1
  M     p_w^2 >= 1/(2 + 2 s*/(r^2-M*)^2)  when r^2 > M*   (J*, M*, s* as in the report)
  R     r^2 - d <= T'/(r^2-T') + r/(r-qq-eQ/r) - 1 under its hypotheses, plus its two
        intermediate claims (non-path sum and path-branch resolvent)
  613   if j = 0 and N > Phi(E):  r^2 - N < (E+1)/(N-Phi(E)) and p_w^2 >= 1/(2+2(E+1)/(N-Phi(E))^2)
  LOCK  the two j-exclusion criteria of thm67_check.py never fire on a real configuration
        (criterion A: j(r^2-Phi(E+j)) >= min(E+j+1, smax);  criterion B: max over splits < j)
Usage: python3 lemma_tests.py exhaustive NMIN NMAX | random COUNT SEED
"""
import sys, math, random, subprocess
import numpy as np
import networkx as nx

TOL = 1e-9
Phi = lambda m: 2 + math.sqrt(m * m + 4)
stats = {}
fails = {}

def rec(key, ok, info=None):
    stats[key] = stats.get(key, 0) + 1
    if not ok:
        fails[key] = fails.get(key, 0) + 1
        if fails[key] <= 5:
            print('FAIL', key, info, flush=True)

def test_tree(G):
    nodes = list(G.nodes()); h = len(nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    A = nx.to_numpy_array(G, nodelist=nodes)
    ev, V = np.linalg.eigh(A)
    r = ev[-1]
    if r <= 2 + 1e-7:
        return
    p = np.abs(V[:, -1]); p /= np.linalg.norm(p)
    r2 = r * r
    N = round(r2) if abs(r2 - round(r2)) < 1e-9 else math.floor(r2)
    pmax = p.max()
    maxima = [v for v in nodes if p[idx[v]] >= pmax * (1 - 1e-9)]
    dist = dict(nx.all_pairs_shortest_path_length(G))
    qq = (r - math.sqrt(r2 - 4)) / 2
    for a in nodes:
        dmin = min(dist[a][v] for v in maxima)
        for w in [v for v in maxima if dist[a][v] == dmin]:
            test_rooted(G, nodes, idx, p, r, r2, N, dist, a, w, qq, h)

def test_rooted(G, nodes, idx, p, r, r2, N, dist, a, w, qq, h):
    D = dist[a][w]; E = h - N - D
    rec('L41', E >= 0, (h, N, D))
    d = G.degree(w); j = N - d
    dw = dist[w]
    s = sum(1 for v in nodes if dw[v] == 2)
    path = nx.shortest_path(G, w, a)
    K = {v for v in nodes if dw[v] <= 2}
    qc = h - len(K | set(path))
    if D >= 2:
        rec('CNT', s == j + E + 1 - qc and qc <= E, (s, j, E, qc, D))
    else:
        rec('CNT', s == j + E + D - 1 - qc and qc <= E, (s, j, E, qc, D))
    # Lemma J
    okJ = (j >= 0) and (j <= E + r / (r - 1) + TOL) and (D >= 2 or j <= E)
    rec('J', okJ, (h, r, D, E, j))
    # (6.12)
    rest = [v for v in nodes if v != w]
    B = nx.to_numpy_array(G.subgraph(rest), nodelist=rest)
    nB2 = max(abs(np.linalg.eigvalsh(B))) ** 2 if len(rest) else 0.0
    rec('612', nB2 < Phi(E + j) + TOL and s <= E + j + 1, (nB2, E, j, s))
    pw2 = p[idx[w]] ** 2
    # Lemma M
    if E >= 0:
        Jst = math.floor(E + r / (r - 1)); Mst = Phi(E + Jst)
        sst = min(E + Jst + 1, math.floor((E + 1) * (2 * r - 1) / (r - 1)))
        if r2 > Mst:
            rec('M', pw2 >= 1 / (2 + 2 * sst / (r2 - Mst) ** 2) - TOL, (pw2, r, E, Jst))
    # Lemma R
    Hw = G.subgraph(rest)
    u1 = path[1] if D >= 1 else None
    Tp = 0; eQ = 0; nonpath_sum = 0.0
    for comp in nx.connected_components(Hw):
        if u1 is not None and u1 in comp:
            eQ = len(comp) - D
        else:
            Tp += len(comp) - 1
    for u in G.neighbors(w):
        if u != u1:
            nonpath_sum += r * (p[idx[u]] / p[idx[w]] - 1 / r)
    if D >= 1:
        rec('Rcount', Tp + eQ == E + j, (Tp, eQ, E, j))
    else:
        rec('Rcount', Tp == E + j - 1, (Tp, E, j))
    if Tp < r2 and eQ <= r * math.sqrt(r2 - 4) and r - qq - eQ / r > 0:
        rhs = Tp / (r2 - Tp) + r / (r - qq - eQ / r) - 1
        rec('R', r2 - d <= rhs + TOL, (r2 - d, rhs, Tp, eQ))
        rec('R_nonpath', nonpath_sum <= Tp / (r2 - Tp) + TOL, (nonpath_sum, Tp))
        if D >= 1:
            rec('R_path', p[idx[u1]] / p[idx[w]] <= 1 / (r - qq - eQ / r) + TOL, (eQ,))
    # (6.13)
    if j == 0 and N > Phi(E):
        dl = (E + 1) / (N - Phi(E))
        rec('613', r2 - N < dl + TOL and pw2 >= 1 / (2 + 2 * (E + 1) / (N - Phi(E)) ** 2) - TOL, (r2, N, E))
    # j-lock criteria never exclude a real configuration
    if j >= 1:
        smax = math.floor((E + 1) * (2 * r - 1) / (r - 1))
        P = Phi(E + j)
        if r2 > P:
            rec('LOCK_A', not (j * (r2 - P) >= min(E + j + 1, smax) - TOL), (r, E, j))
        X = E + j; worst = -1e300; applicable = True
        for e in range(0, X + 1):
            T = X - e
            if not (r2 - T > 0 and r - qq - e / r > 0 and e <= r * math.sqrt(r2 - 4)):
                applicable = False; break
            worst = max(worst, T / (r2 - T) + r / (r - qq - e / r) - 1)
        if applicable:
            rec('LOCK_B', worst >= j - TOL, (r, E, j, worst))

def exhaustive(n0, n1):
    for n in range(n0, n1 + 1):
        out = subprocess.run(['nauty-gentreeg', '-q', str(n)], capture_output=True, text=True).stdout.split()
        for line in out:
            test_tree(nx.from_sparse6_bytes(line.encode()))
        print('done n =', n, 'trees', len(out), flush=True)

def random_tree(rng):
    kind = rng.random()
    G = nx.Graph()
    if kind < 0.25:
        n = rng.randint(8, 60)
        prufer = [rng.randrange(n) for _ in range(n - 2)]
        return nx.from_prufer_sequence(prufer)
    # one or two hubs with many leaves, a path, and a few extra vertices anywhere
    d1 = rng.randint(4, 30); L = rng.randint(0, 25); two = kind < 0.6
    G.add_node(0); m = 1
    for _ in range(d1):
        G.add_edge(0, m); m += 1
    prev = 0
    for _ in range(L):
        G.add_edge(prev, m); prev = m; m += 1
    if two:
        d2 = max(2, d1 + rng.randint(-3, 3))
        for _ in range(d2):
            G.add_edge(prev, m); m += 1
    for _ in range(rng.choice([0, 1, 1, 2, 2, 3, 4, 6, 10])):
        v = rng.randrange(m); G.add_edge(v, m); m += 1
    return G

if __name__ == '__main__':
    if sys.argv[1] == 'exhaustive':
        exhaustive(int(sys.argv[2]), int(sys.argv[3]))
    else:
        rng = random.Random(int(sys.argv[3]))
        for it in range(int(sys.argv[2])):
            if it and it % 2000 == 0:
                print('progress', it, 'trees; failures so far:', fails if fails else 'none', flush=True)
            G = random_tree(rng)
            # test only a few roots per random tree to keep it fast
            nodes = list(G.nodes())
            sub = set(rng.sample(nodes, min(6, len(nodes))))
            A = nx.to_numpy_array(G, nodelist=nodes); ev, V = np.linalg.eigh(A); r = ev[-1]
            if r <= 2 + 1e-7: continue
            p = np.abs(V[:, -1]); p /= np.linalg.norm(p); r2 = r * r
            N = round(r2) if abs(r2 - round(r2)) < 1e-9 else math.floor(r2)
            idx = {v: i for i, v in enumerate(nodes)}
            pmax = p.max(); maxima = [v for v in nodes if p[idx[v]] >= pmax * (1 - 1e-9)]
            dist = dict(nx.all_pairs_shortest_path_length(G)); qq = (r - math.sqrt(r2 - 4)) / 2
            for a in sub:
                dmin = min(dist[a][v] for v in maxima)
                for w in [v for v in maxima if dist[a][v] == dmin]:
                    test_rooted(G, nodes, idx, p, r, r2, N, dist, a, w, qq, len(nodes))
    print('tests:', stats)
    print('failures:', fails if fails else 'none')
