# Independent check: Fang's half-length conjecture (arXiv:2406.02971): every word w with |w| >= 2 has
# at least one most frequent subword (scattered subsequence) of length <= ceil(|w|/2).
from collections import Counter
from math import ceil, comb
def occ_table(w):
    n = len(w); cnt = Counter()
    for mask in range(1 << n):
        cnt[''.join(w[i] for i in range(n) if mask >> i & 1)] += 1
    return cnt
def check(w):
    cnt = occ_table(w); n = len(w)
    M = max(cnt.values()); best = sorted(u for u, c in cnt.items() if c == M)
    short = max(c for u, c in cnt.items() if len(u) <= ceil(n / 2))
    by_len = [max(c for u, c in cnt.items() if len(u) == L) for L in range(n + 1)]
    print(f'w={w} (n={n}): max occ {M} by {best}; best short (len <= {ceil(n/2)}) {short}; counterexample: {short < M}')
    print('   max occurrences by subword length:', by_len)
    return short < M
def occ(w, u):
    # standard DP count of occurrences of u as a subsequence of w
    dp = [1] + [0] * len(u)
    for ch in w:
        for j in range(len(u), 0, -1):
            if u[j - 1] == ch: dp[j] += dp[j - 1]
    return dp[len(u)]
r1 = check('0123012301'); r2 = check('01010001110101'); r3 = check('01110101010001')
print('second method (subsequence DP): occ(0123012301, 012301) =', occ('0123012301', '012301'),
      '; occ(01010001110101, 01001101) =', occ('01010001110101', '01001101'), '; occ(01010001110101, 010101) =', occ('01010001110101', '010101'))
# the family 0101 0^(2t+1) 1^(2t+1) 0101 for small t
for t in range(1, 4):
    w = '0101' + '0' * (2 * t + 1) + '1' * (2 * t + 1) + '0101'
    if len(w) <= 22: check(w)
