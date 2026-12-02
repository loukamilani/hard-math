#!/bin/bash
# Re-checks every certificate with the independent checker vchk, then checks with
# nauty-labelg that the root and every generated child are isomorphic to certificate states.
# Requires gcc and nauty (nauty-labelg, nauty-geng). Usage: ./verify.sh [skip9]
set -e
cd "$(dirname "$0")"
gcc -O2 -o vchk vchk.c
gcc -O2 -o lem4 lem4.c
tmp=$(mktemp -d)
check() { # name PMAX K FULLPATHCHECK root_g6 [anchor_g6]
  name=$1; P=$2; K=$3; F=$4; root=$5; shift 5
  cert=certificates/$name.txt
  ./vchk $P $K $F $cert "$@" > $tmp/children.g6 2> $tmp/vchk.err
  awk '{print $1}' $cert | nauty-labelg -q 2>/dev/null | sort -u > $tmp/states.canon
  nauty-labelg -q < $tmp/children.g6 2>/dev/null | sort -u > $tmp/children.canon
  echo "$root" | nauty-labelg -q 2>/dev/null > $tmp/root.canon
  echo "$name (no induced P$((P+1)), bound suma <= ${K}n): $(tail -1 $tmp/vchk.err)"
  echo "   other messages: $(grep -v SUMMARY $tmp/vchk.err | tr '\n' ';')"
  echo "   distinct states $(wc -l < $tmp/states.canon) / lines $(wc -l < $cert); children not isomorphic to a state: $(comm -23 $tmp/children.canon $tmp/states.canon | wc -l); root is a state: $(comm -12 $tmp/root.canon $tmp/states.canon | wc -l)"
}
C61='KhEKA?_C?O?_'   # C6 with a pendant edge at every vertex
C8='GhCGKC'
check X5_noP5_K2     4 2 1 '@'
check X7_noP7_K3     6 3 1 '@'
check X8_noP8_K4     7 4 1 'FhCGG'          # root P7 (valid by X7)
check Q1_noP8_C61_K3 7 3 1 "$C61" "$C61"
check Q3_noP8_C8_K3  7 3 1 "$C8" "$C8"      # the one exception is G13 = L?a?_`IIQICo{?
if [ "$1" != "skip9" ]; then
check X9_noP9_K4     8 4 0 'GhCGKA'         # root P8 (valid by X8); path check of states skipped (not needed)
fi
echo "--- radius lemma for G13:"; python3 radius_lemma.py
echo "--- Lemma A sanity check: connected C4-free graphs, n <= 10, with radius >= 3 and no induced P6:"
for n in $(seq 4 10); do nauty-geng -cfq $n | ./lem4 | grep -E "RAD3P5|graphs=" | sed "s/^/   n=$n: /"; done
rm -rf $tmp
