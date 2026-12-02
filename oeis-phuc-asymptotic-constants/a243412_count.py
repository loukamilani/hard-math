# Independent check of the A243412 generating function: count Dyck paths of semilength n avoiding the
# factor UDUUDU with a height x KMP-automaton dynamic programme, and compare with the series of
#   P(x, L) = (L - 1 - x L^2)(1 + x^2 (1+x) L) + x^4 L^3 = 0   (Goulden-Jackson cluster method).
import sympy as sp
from collections import defaultdict
pat = 'UDUUDU'
def kmp_next(state, ch):
    s = pat[:state] + ch
    while s and not pat.startswith(s): s = s[1:]
    return len(s)
N = 40
cur = defaultdict(int); cur[(0, 0)] = 1
counts = [1] + [0] * N
for step in range(2 * N):
    nxt = defaultdict(int)
    for (h, st), c in cur.items():
        for ch, dh in (('U', 1), ('D', -1)):
            if h + dh < 0: continue
            st2 = kmp_next(st, ch)
            if st2 < len(pat): nxt[(h + dh, st2)] += c
    cur = nxt
    if step % 2 == 1: counts[(step + 1) // 2] = sum(c for (h, st), c in cur.items() if h == 0)
x, y, t = sp.symbols('x y t')
P = sp.expand((y - 1 - x*y**2)*(1 + x**2*(1 + x)*y) + x**4*y**3)
A = [sp.Integer(1)]
for n in range(1, N + 1):
    val = sp.expand(P.subs(y, sum(A[i]*x**i for i in range(n)) + t*x**n)).coeff(x, n)
    A.append(sp.solve(val, t)[0])
print('automaton counts:', counts[:12], '...')
print('A243412: automaton count = series of the cluster-method g.f. for n <=', N, ':', [int(a) for a in A] == counts)
