#!/bin/sh
# B1 driver: one directg run per arc count e (0..30), outputs in data_b1/e<e>.txt
# usage: code/run_b1.sh /path/to/b1-binary   (run from the investigation directory)
seq 0 30 | xargs -P4 -I{} sh -c "nauty-geng -q 6 | nauty-directg -T -q -e{} | $1 > data_b1/e{}.txt"
