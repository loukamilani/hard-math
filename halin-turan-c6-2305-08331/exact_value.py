# Exact value of ex_H(n, C6): closure of the C6-free Halin automaton (auto_lib.py) and the size-capped
# max-plus fixpoint for w = 3L - 2n.  Usage: python3 exact_value.py [K]  (K = 39: exact for n <= 39, bound for n >= 40)
import sys
import numpy as np
from auto_lib import *
# closure of types and states
types = {LEAF}; states = set()
changed = True
while changed:
    changed = False
    frontier = {init(t) for t in types} | states
    new_states = set(frontier)
    stack = list(new_states - states)
    states |= new_states
    while stack:
        s = stack.pop()
        for t in list(types):
            s2 = step(s, t)
            if s2 is not None and s2 not in states:
                states.add(s2); stack.append(s2)
    for s in list(states):
        t = close(s)
        if t is not None and t not in types:
            types.add(t); changed = True
    # new types require re-stepping all states
    if changed:
        for s in list(states):
            for t in types:
                s2 = step(s, t)
                if s2 is not None and s2 not in states: states.add(s2)
types = sorted(types, key=lambda t: (sorted(t[0]), sorted(t[1]), sorted(t[2])))
states = sorted(states, key=lambda s: (sorted(s[0]), sorted(s[1]), sorted(s[2]), sorted(s[3]), s[4]))
T = {t: i for i, t in enumerate(types)}; S = {s: i for i, s in enumerate(states)}
valid = [(S[s], T[t], S[step(s, t)]) for s in states for t in types if step(s, t) is not None]
print(f'types: {len(types)}, states: {len(states)}, (state,type) pairs: {len(states)*len(types)}, C6-free transitions: {len(valid)}')
# size-bounded optimisation of w = 3L - 2n (leaf +1, internal vertex -2); size class min(size, K)
K = int(sys.argv[1]) if len(sys.argv) > 1 else 39
NEG = -10**9
M = np.full((len(types), K + 1), NEG, dtype=np.int64)        # branches
V = np.full((len(states), K + 1), NEG, dtype=np.int64)       # folded children sequences
M[T[LEAF], 1] = 1
initmap = [(T[t], S[init(t)]) for t in types]
closemap = [(S[s], T[close(s)]) for s in states if close(s) is not None]
# sum index tables: c1 + c2 capped at K
cap_idx = np.minimum(np.add.outer(np.arange(K + 1), np.arange(K + 1)), K)
def capped_maxplus(v, m):
    tot = v[:, None] + m[None, :]
    out = np.full(K + 1, NEG, dtype=np.int64)
    np.maximum.at(out, cap_idx.ravel(), tot.ravel())
    return out
for it in range(10000):
    changed = False
    for ti, si in initmap:
        new = np.maximum(V[si], M[ti])
        if (new != V[si]).any(): V[si] = new; changed = True
    for si, ti, si2 in valid:
        if V[si].max() <= NEG // 2 or M[ti].max() <= NEG // 2: continue
        cand = capped_maxplus(V[si], M[ti]); cand[cand < NEG // 2] = NEG
        new = np.maximum(V[si2], cand)
        if (new != V[si2]).any(): V[si2] = new; changed = True
    for si, ti in closemap:
        cand = np.full(K + 1, NEG, dtype=np.int64)
        src = V[si]
        for c in range(K + 1):
            if src[c] > NEG // 2:
                c2 = min(c + 1, K); cand[c2] = max(cand[c2], src[c] - 2)
        new = np.maximum(M[ti], cand)
        if (new != M[ti]).any(): M[ti] = new; changed = True
    if not changed: break
    if it > 500: print('no convergence'); break
print('fixpoint reached after', it, 'sweeps')
rootstates = [S[s] for s in states if root_ok(s)]
res = {}
for n in range(4, K + 2):
    c = min(n - 1, K)
    best = max(V[si, c] for si in rootstates)
    res[n] = best - 2 if best > NEG // 2 else None
for n in range(4, K + 2):
    w = res[n]
    if w is None: print(f'n={n}: no C6-free Halin graph')
    else:
        L = (w + 2 * n) // 3 if (w + 2 * n) % 3 == 0 else None
        print(f'n={n}{"+" if n == K + 1 else ""}: max 3L-2n = {w}' + (f'  -> max leaves {(w + 2*n)//3}, edges {(w + 2*n)//3 + n - 1}' if n <= K else '  (bound valid for all n >= %d)' % (K + 1)))
