import sys
from wlp_check import degree, predicted, corrected
Lmax = int(sys.argv[1])
fails = []; total = 0; corr_ok = 0; eps_same = 0
for L in range(2, Lmax + 1):
    for K in range(1, L + 1):
        for a3 in range(1, L + 1):
            if not (K + a3 <= L <= 2 * K): continue
            total += 1
            d0, _ = degree(K, L, a3, 0)
            d1, _ = degree(K, L, a3, 1)
            eps_same += (d0 == d1)
            corr_ok += (d0 == corrected(K, L, a3))
            if d0 != predicted(K, L, a3) or d1 != predicted(K, L, a3):
                fails.append((K, L, a3, d0, d1, predicted(K, L, a3)))
                print(f'FAIL (K,L,a3)=({K},{L},{a3}): degree eps0={d0} eps1={d1}, conjectured {predicted(K, L, a3)}', flush=True)
print(f'scan L <= {Lmax}: {total} triples satisfying (12); {len(fails)} counterexamples; '
      f'smallest L with a failure: {min(f[1] for f in fails) if fails else None}; '
      f'eps=0 and eps=1 degrees agree in {eps_same}/{total}; corrected formula fits {corr_ok}/{total}')
# outside (12): L > 2K
for (K, L, a3) in [(1, 3, 1), (2, 5, 1)]:
    d0, v = degree(K, L, a3, 0)
    print(f'outside (12): (K,L,a3)=({K},{L},{a3}) eps=0: det identically zero: {d0 == -1}')
