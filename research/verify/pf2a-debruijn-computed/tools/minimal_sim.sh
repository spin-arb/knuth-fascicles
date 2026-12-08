#!/bin/sh
# Simulation cross-check of Table 1 minimality for n = 3..20 with alg_a (every case-1 s < n, and
# case-2 pairs s < t, s + t < n, in lexicographic order, up to the first full run), and the eight
# n = 32 pairs found by prim.py run through Algorithm A itself.
# usage: sh minimal_sim.sh /path/to/alg_a
A=$1
echo "section	n	smallest_full_case1	smallest_full_case2"
for n in $(seq 3 20); do
  c1=-; for s in $(seq 1 $((n-1))); do r=$($A $n $s | cut -f6); if [ "$r" = 1 ]; then c1=$s; break; fi; done
  c2=-
  if [ "$c1" = - ]; then
    for s in $(seq 1 $((n-1))); do for t in $(seq $((s+1)) $((n-s-1))); do
      r=$($A $n $s $t | cut -f6); if [ "$r" = 1 ]; then c2="$s,$t"; break 2; fi; done; done
  fi
  echo "minimal	$n	$c1	$c2"
done
echo
echo "n	s	t	visits	distinct	full"
for p in "1 27" "3 13" "5 7" "5 18" "6 21" "7 10" "7 19" "13 15"; do echo $p; done | xargs -P 3 -L 1 $A 32
