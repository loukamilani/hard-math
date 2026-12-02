# Independent re-implementation of the C6-free Halin automaton and the size-bounded optimisation.
# Branch type tau(u) = (A ∩ [0,3], B ∩ [0,3], D ∩ [0,4]); A, B, D = lengths of u-L, u-R, L-R paths in B_u.
# Fold state over the children c_1..c_j: (PA<=4, RB<=4, LN<=5, LV<=5, min(j,3)).
import sys, itertools
import numpy as np
CAP_PA, CAP_RB, CAP_LN, CAP_LV = 4, 4, 5, 5
def cap(s, c): return frozenset(x for x in s if x <= c)
def add(*sets_and_ints):
    res = {0}
    for s in sets_and_ints:
        if isinstance(s, int): res = {x + s for x in res}
        else: res = {x + y for x in res for y in s}
    return res
LEAF = (frozenset([0]), frozenset([0]), frozenset([0]))
def init(t):
    A, B, D = t
    return (cap(add(1, A), CAP_PA), cap(add(1, B), CAP_RB), cap(D, CAP_LN), frozenset(), 1)
def step(s, t):
    PA, RB, LN, LV, j = s; A, B, D = t
    if 4 in add(RB, A): return None                       # a 6-cycle u-c_i-...-c_new-u
    PA2 = cap(set(PA) | add(LN, 2, A), CAP_PA)
    RB2 = cap(add(RB, 1, D) | add(1, B), CAP_RB)
    LN2 = cap(add(LN, 1, D), CAP_LN)
    LV2 = cap(add(LV, 1, D) | add(PA, 1, B), CAP_LV)
    return (PA2, RB2, LN2, LV2, min(j + 1, 3))
def close(s):
    PA, RB, LN, LV, j = s
    if j < 2: return None
    return (cap(PA, 3), cap(RB, 3), cap(set(LN) | set(LV), 4))
def root_ok(s):
    PA, RB, LN, LV, j = s
    return j >= 3 and 5 not in (set(LN) | set(LV))
