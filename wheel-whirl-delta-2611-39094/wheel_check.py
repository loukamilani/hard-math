# Independent check of Questions 6.4/6.5 of arXiv:2611.39094 (wheel W_r and whirl).
# Delta_{B1,B2} = number of unordered pairs {J1,J2} of independent sets, |J1| = |J2|, with
# J1 u J2 = B1 u B2 as multisets.  Since |J1| = |J2| = r, J1 and J2 are bases containing C = B1 & B2.
import sys, itertools
from collections import defaultdict
def wheel(r):
    h = r  # hub; rim vertices 0..r-1
    rim = [(i, (i + 1) % r) for i in range(r)]
    spokes = [(i, h) for i in range(r)]
    return rim + spokes, frozenset(range(r))   # edge list, indices of rim edges
def is_forest(edges, idx, nv):
    p = list(range(nv))
    def f(a):
        while p[a] != a: p[a] = p[p[a]]; a = p[a]
        return a
    for i in idx:
        a, b = f(edges[i][0]), f(edges[i][1])
        if a == b: return False
        p[a] = b
    return True
def bases(r, whirl):
    E, R = wheel(r)
    B = [frozenset(c) for c in itertools.combinations(range(2 * r), r) if is_forest(E, c, r + 1)]
    if whirl: B.append(R)
    return set(B), E, R
def delta(B1, B2, Bset):
    C = B1 & B2; S = sorted(B1 ^ B2); d = len(S) // 2
    cnt = 0
    for X in itertools.combinations(S, d):
        X = frozenset(X)
        if (C | X) in Bset and (C | (frozenset(S) - X)) in Bset: cnt += 1
    return cnt // 2
def printed(whirl, r, d):
    if not whirl:
        return {2**r - 2} if d == r else ({2**(d-2), 2**(d-1) - 2} if 2 < d < r else ({2} if d == 2 else {1}))
    return {2**r - 1} if d == r else ({2**(d-2), 2**(d-1) - 1} if 1 < d < r else {1})
def corrected(whirl, r, d):
    if not whirl:
        return {2**r - 2} if d == r else ({2**(d-1), 2**d - 2} if 2 < d < r else ({2} if d == 2 else {1}))
    return {2**r - 1} if d == r else ({2**(d-1), 2**d - 1} if 1 < d < r else {1})
for whirl in (False, True):
    for r in range(3, int(sys.argv[1]) + 1):
        Bset, E, R = bases(r, whirl)
        vals = defaultdict(set)
        Bl = sorted(Bset, key=sorted)
        for B1, B2 in itertools.combinations(Bl, 2):
            vals[len(B1 - B2)].add(delta(B1, B2, Bset))
        name = 'whirl' if whirl else 'wheel'
        for d in sorted(vals):
            ok_p = vals[d] <= printed(whirl, r, d); ok_c = vals[d] == corrected(whirl, r, d)
            print(f'{name} r={r} d={d}: values {sorted(vals[d])}; printed formula allows {sorted(printed(whirl, r, d))} -> {"ok" if ok_p else "VIOLATED"}; corrected set {sorted(corrected(whirl, r, d))} -> {"equal" if ok_c else "DIFFERENT"}')
# the specific examples (rim vertices 1..r -> 0..r-1, hub r+1 -> r)
def eid(E, a, b):
    a, b = a - 1, b - 1
    return E.index((a, b)) if (a, b) in E else E.index((b, a))
Bset, E, R = bases(4, False)
B1 = frozenset(eid(E, *e) for e in [(1,2),(2,3),(3,4),(1,5)]); B2 = frozenset(eid(E, *e) for e in [(1,2),(2,5),(3,5),(4,5)])
print('W_4 example: d =', len(B1 - B2), ' Delta =', delta(B1, B2, Bset))
Bset, E, R = bases(3, True)
B1 = frozenset(eid(E, *e) for e in [(1,2),(2,3),(1,3)]); B2 = frozenset(eid(E, *e) for e in [(1,2),(1,4),(3,4)])
print('whirl_3 example 1: d =', len(B1 - B2), ' Delta =', delta(B1, B2, Bset))
B1 = frozenset(eid(E, *e) for e in [(1,2),(2,3),(1,4)]); B2 = frozenset(eid(E, *e) for e in [(1,2),(1,3),(2,4)])
print('whirl_3 example 2: d =', len(B1 - B2), ' Delta =', delta(B1, B2, Bset))
