# Lower bound for all n >= 73: in each base witness find a non-root vertex w and a proper descendant x with
# the same branch type (computed with the independent automaton), |T_w| - |T_x| = 12 and 8 more leaves.
# Replacing T_x by a copy of T_w keeps the graph C6-free (types determine every test), adds 12 vertices and
# 8 leaves (weight 0).  We also rebuild the k-fold pumps for k = 1..3 and check them directly.
import sys
from auto_lib import LEAF, init, step, close
from halin_lib import tree_from_preorder, halin, has_cycle_of_length
def types_of(children):
    n = len(children); tau = [None] * n; size = [1] * n; leaves = [0] * n
    def rec(v):
        if not children[v]:
            tau[v] = LEAF; leaves[v] = 1; return
        for c in children[v]: rec(c)
        st = init(tau[children[v][0]])
        for c in children[v][1:]:
            st = step(st, tau[c]); assert st is not None, 'C6 inside'
        tau[v] = close(st); size[v] = 1 + sum(size[c] for c in children[v]); leaves[v] = sum(leaves[c] for c in children[v])
    rec(0)
    return tau, size, leaves
def subtree(children, v):
    return [v] + [u for c in children[v] for u in subtree(children, c)]
def to_nested(children, v):
    return 'L' if not children[v] else [to_nested(children, c) for c in children[v]]
def preorder(t, out):
    if t == 'L': out.append(0); return
    out.append(len(t)); [preorder(c, out) for c in t]
def replace(t, path, new):
    if not path: return new
    t = list(t); t[path[0]] = replace(t[path[0]], path[1:], new); return t
def get(t, path):
    for i in path: t = t[i]
    return t
def paths(children, v, cur):
    yield v, cur
    for i, c in enumerate(children[v]): yield from paths(children, c, cur + [i])
bases = {43, 46, 49, 52, 56, 57, 62, 63, 65, 66, 71, 72}
seqs = {}
for line in open(sys.argv[1]):
    p = line.split()
    if len(p) >= 3 and int(p[0][2:]) in bases: seqs[int(p[0][2:])] = [int(x) for x in p[2].split('=')[1].split(',')]
residues = set()
for n0 in sorted(seqs):
    ch = tree_from_preorder(seqs[n0]); tau, size, leaves = types_of(ch)
    P = dict((v, path) for v, path in paths(ch, 0, []))
    found = None
    for w in range(1, len(ch)):
        for x in subtree(ch, w)[1:]:
            if tau[x] == tau[w] and size[w] - size[x] == 12 and leaves[w] - leaves[x] == 8:
                found = (w, x); break
        if found: break
    assert found, f'no pump in base {n0}'
    w, x = found
    t = to_nested(ch, 0)
    ok = True
    cur = t; inner = P[x]
    outer = get(t, P[w]); rel = P[x][len(P[w]):]      # position of x inside T_w
    for k in range(1, 4):
        # replace the subtree at the inner path by a copy of the outer subtree (of the ORIGINAL tree)
        cur = replace(cur, inner, outer)
        inner = inner + rel                      # next inner position inside the newly inserted copy
        seq = []; preorder(cur, seq)
        adj, L = halin(tree_from_preorder(seq)); n = len(adj)
        free = has_cycle_of_length(adj, 6) is None
        ok &= free and n == n0 + 12 * k and L == (2 * n - 8) // 3
    residues.add(n0 % 12)
    print(f'base n={n0} (r={n0 % 12}): pump w={w}, x={x}, common type found; pumps k=1..3 C6-free with L = floor((2n-8)/3): {ok}')
print('residues mod 12 covered:', sorted(residues), len(residues) == 12)
