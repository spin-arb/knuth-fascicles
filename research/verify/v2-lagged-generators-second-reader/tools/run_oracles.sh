#!/bin/sh
# Builds three oracles in a scratch directory outside the repository and writes their output.
# Usage: run_oracles.sh CACHE_DIR OUT_DIR
#   CACHE_DIR holds uknuth.c (registry pin testu01-uknuth.c), rng.c and rng-double.c (Knuth's site),
#   whose digests are checked first. Knuth's code is compiled unmodified: lines are extracted, not edited.
set -eu
C=$1; O=$2; S=$(mktemp -d)
H=$(dirname "$0")
( cd "$C" && sha256sum -c - ) <<SUMS
f0d76a4b605674da145c66329b2335762bccc12cb2c4051fd0532bce203a8df2  uknuth.c
ea8943f0314125f6a7ec54cb98cf904105bd526cf13ec68f932e68f1fd6c6fd2  rng.c
e8bc0a86c3da0ad50479ced63125c004583459703e88ff276452dc1a48c46fed  rng-double.c
SUMS
sed -n '419,494p' "$C/uknuth.c" > "$S/int.inc"     # integer generator, verbatim
sed -n '605,681p' "$C/uknuth.c" > "$S/flt.inc"     # fractional generator, verbatim
cp "$H/harness_int.c" "$H/harness_flt.c" "$S/"
cc -O0 -std=gnu99 -o "$S/hi" "$S/harness_int.c"
cc -O0 -std=gnu99 -o "$S/hf" "$S/harness_flt.c"
cc -O0 -o "$S/rng" "$C/rng.c"; cc -O0 -o "$S/rngd" "$C/rng-double.c"
"$S/hi" > "$O/oracle_int.txt"; "$S/hf" > "$O/oracle_flt.txt"
"$S/rng" > "$O/rng_main.txt"; "$S/rngd" > "$O/rng_double_main.txt"
rm -rf "$S"
