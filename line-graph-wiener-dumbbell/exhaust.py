# For small n, the maximum of W(L(G)) over all connected graphs on n vertices (nauty-geng -c), compared with K_n.
import sys, subprocess, networkx as nx
def W_line(G):
    L = nx.line_graph(G)
    return sum(sum(d.values()) for _, d in nx.all_pairs_shortest_path_length(L)) // 2
for n in range(4, int(sys.argv[1]) + 1):
    out = subprocess.run(['nauty-geng', '-cq', str(n)], capture_output=True, text=True).stdout.split()
    vals = [(W_line(nx.from_graph6_bytes(s.encode())), s) for s in out]
    best = max(v for v, _ in vals); arg = [s for v, s in vals if v == best]
    Kn = nx.to_graph6_bytes(nx.complete_graph(n), header=False).decode().strip()
    print(f'n={n}: {len(out)} connected graphs; max W(L(G)) = {best}, attained by {arg} ; K_n = {Kn}; unique maximiser is K_n: {arg == [Kn]}')
