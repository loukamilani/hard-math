# Independent check of Conjecture 4 of arXiv:2410.01217 (Ulam words): for a, b, k >= 1,
# 0^a 1^(2^k) 0^b (length n) is Ulam iff n = 1 (mod 2^k).
# Definition: 0 and 1 are Ulam; a longer word w is Ulam iff there is exactly one way to write w = u1 u2
# with u1, u2 Ulam and u1 != u2.  Implemented directly from the definition (memoised on the word).
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)
@lru_cache(maxsize=None)
def ulam(w):
    if w in ('0', '1'): return True
    if len(w) < 2: return False
    cnt = 0
    for i in range(1, len(w)):
        u1, u2 = w[:i], w[i:]
        if u1 != u2 and ulam(u1) and ulam(u2):
            cnt += 1
            if cnt > 1: return False
    return cnt == 1
# sanity: full list of Ulam words of small length, compared with brute force over all words
from itertools import product
counts = [sum(ulam(''.join(p)) for p in product('01', repeat=L)) for L in range(1, 13)]
print('number of Ulam words of length 1..12:', counts)
bad = []
for k in range(1, 6):
    C = 2 ** k
    for a in range(1, 70):
        for b in range(1, 70):
            n = a + C + b
            if n > 140: continue
            if ulam('0' * a + '1' * C + '0' * b) != (n % C == 1): bad.append((a, k, b))
print('conjecture checked for k = 1..5, a, b >= 1, n <= 140; failures:', bad[:10], len(bad))
