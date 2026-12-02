#!/bin/sh
# Referee's independent checks (one core).  Needs python3 with mpmath, numpy, networkx; nauty (gentreeg).
set -e
cd "$(dirname "$0")"
OUT=../outputs/referee
mkdir -p $OUT
# 1. comet gaps by a second method (Schur functions, exact integer signs), all k, 20 <= n <= 199 (~5 min)
nice -n 10 python3 comet_indep.py $(seq 20 199) > $OUT/comet_indep_table.txt
# 2. steps 0, A, B re-implemented from the mathematics, using the table from 1 (~5 min)
nice -n 10 python3 thm67_indep.py $OUT/comet_indep_table.txt 24 199 > $OUT/thm67_indep_out.txt
grep " OK " $OUT/thm67_indep_out.txt | awk '{print $1}' | tr '\n' ' '; echo
# 3. where the original Step B needs its fallback (uses ../thm67_check.py unchanged; ~15 s)
nice -n 10 python3 rescue_count.py ../outputs/comet_table.txt ../outputs/feasible_out3.txt .. > $OUT/rescue_count_out.txt
# 4. stress tests of Lemmas J, M, R and Lemma 0 (exhaustive n <= 17 ~15 min; random ~25 min)
nice -n 10 python3 lemma_tests.py exhaustive 5 17 > $OUT/lemma_exhaustive_5_17.txt
nice -n 10 python3 lemma_tests.py random 20000 7 > $OUT/lemma_random_20000.txt
# 5. brute force over all trees, 4 <= n <= 23 (floating point, ~25 min); n = 24 takes about 1 h more
for n in $(seq 4 23); do nice -n 10 python3 bf_indep.py $n > $OUT/bf_indep_$n.txt; done
# nice -n 10 python3 bf_indep.py 24 > $OUT/bf_indep_24.txt
