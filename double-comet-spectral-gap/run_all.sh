#!/bin/sh
# Certified pipeline for Theorem A (52 <= n <= 199), one core, about 10 minutes.
# Requires python3 with mpmath and numpy.
set -e
cd "$(dirname "$0")"
mkdir -p outputs
nice -n 10 python3 comet_cert.py 20 199 > outputs/comet_table.txt                    # Sturm-certified comet gaps
nice -n 10 python3 feasible3.py outputs/comet_table.txt 24 199 > outputs/feasible_out3.txt   # step A (with Lemma M)
NOMASS=1 nice -n 10 python3 feasible3.py outputs/comet_table.txt 24 199 > outputs/feasible_paperonly.txt
nice -n 10 python3 thm67_check.py outputs/comet_table.txt outputs/feasible_out3.txt > outputs/thm67_out3.txt  # step B
echo "n passing:"; grep OK outputs/thm67_out3.txt | awk '{print $1}' | tr '\n' ' '; echo

# Theorem B at n = 24 (floating point, about 1.5 h on one core; needs nauty and networkx):
#   for r in 0 1 2 3; do nice -n 10 python3 comet_bf.py 24 4 $r > outputs/bf24_part$r.txt; done
