#!/bin/sh
# Rebuild every reproduction of this investigation from scratch. Needs gcc, python3 and python-sat.
# Usage: run_all.sh WORKDIR   (scratch directory; prints the run log on stdout)
set -e
W=$1; T=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$W"
for p in chains4 footprint table3 sbox58 chains5; do gcc -O3 -o "$W/$p" "$T/$p.c"; done
echo "== chains4 (exact costs <= 6, full and canalizing operator sets)"
"$W/chains4" "$W/c4.bin" 2>&1; "$W/chains4" "$W/c4canal.bin" 4 2>&1
echo "== footprint (Algorithm U of answer 11)"
"$W/footprint" full "$W/U-full.txt"; "$W/footprint" canal "$W/U-canal.txt"
echo "== analyse_n4 (Table 1, Cm, answer 20)"
python3 "$T/analyse_n4.py" "$W"
echo "== table3 (Table 3, d = 0..16 by c = 0..7)"
"$W/table3" "$W/c4exact.bin"
echo "== mixed_n4 (top-down + bottom-up versus exact)"
python3 "$T/mixed_n4.py" "$W"
echo "== checks_text (printed chains, formulas and small tables)"
python3 "$T/checks_text.py" "$W"
echo "== sat_depth (least depth of cost-7 chains)"
python3 "$T/sat_depth.py" "$W"
echo "== cost_depth (independent cost-depth table)"
python3 "$T/cost_depth.py" "$W" "$T/../data/cost-depth-n4.tsv"
echo "== sbox58 (exercise 58), then the restricted-group variants"
"$W/sbox58" "$W/c4exact.bin"; "$W/sbox58" "$W/c4exact.bin" perm | tail -1; "$W/sbox58" "$W/c4exact.bin" compl | tail -1
echo "== chains5 (Table 2: C <= 5 and D <= 4 function counts)"
"$W/chains5"
