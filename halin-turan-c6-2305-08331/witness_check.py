# Check lower-bound witnesses with the independent Halin checker from the C6 refutation note.
import sys

from halin_lib import tree_from_preorder, halin, has_cycle_of_length
import networkx as nx
def check_seq(seq):
    adj, L = halin(tree_from_preorder(seq))
    n = len(adj)
    assert has_cycle_of_length(adj, 6) is None, 'has a 6-cycle'
    G = nx.Graph([(u, v) for u in range(n) for v in adj[u] if u < v])
    assert nx.check_planarity(G)[0]
    return n, L
def formula(n): return (5 * n - 11) // 3
ok = True
for line in open(sys.argv[1]):
    p = line.split()
    if len(p) < 3: continue
    n = int(p[0][2:]); L = int(p[1].split('=')[1]); seq = [int(x) for x in p[2].split('=')[1].split(',')]
    n2, L2 = check_seq(seq)
    e = n2 - 1 + L2
    good = (n2 == n and L2 == L)
    tag = '' if n < 40 else ('  = floor((5n-11)/3)' if e == formula(n) else '  MISMATCH with formula')
    if n >= 40 and e != formula(n): ok = False
    if not good: ok = False
    print(f'n={n}: C6-free Halin graph with {L2} leaves, {e} edges{tag}')
# the explicit family G_m, rebuilt from its description as nested lists -> preorder child counts
def preorder(t, out):
    if t == 'L': out.append(0); return
    out.append(len(t))
    for c in t: preorder(c, out)
C2 = ['L', 'L']; S4 = ['L'] * 4; X = [[C2, 'L'], ['L', C2]]; Y = [C2, 'L']
def P(i): return [X, S4] if i == 1 else [[S4, P(i - 1)], S4]
for m in range(1, 7):
    seq = []; preorder([[[P(m), Y], 'L'], 'L', 'L'], seq)
    n, L = check_seq(seq)
    print(f'family G_{m}: n={n}, leaves={L}, edges={n-1+L}, (5n-11)/3={(5*n-11)/3}: {"OK" if 3*L == 2*n - 8 else "BAD"}')
    ok &= (3 * L == 2 * n - 8)
print('ALL OK' if ok else 'PROBLEM')
