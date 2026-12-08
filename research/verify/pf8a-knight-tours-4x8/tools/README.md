Reproduce: `gcc -O2 -o tours tools/tours.c && ./tours > data/m1-output.txt` (about 75 s);
`python3 -I tools/tours_m2.py > data/m2-output.tsv` (4 processes, about 7 s);
`python3 -I tools/compare.py data/m2-output.tsv > data/m2-compare.txt`.
