Reproduce (from this investigation directory; PySAT 1.9.dev26 with CaDiCaL 1.5.3, gcc, 4 cores):

1. `python3 tools/driver.py data/printed-pf6a.tsv data/m2-results.tsv 300` — M2 for every entry: SAT at the claimed maximum (printed Z - 1, capped by the counting bound), UNSAT at one more, each split by column-size multisets (`tools/zcols.py`). Resumable. Stopped by hand after the 1 + 13 hardest entries had been reached; those went to steps 2-3.
2. `bash`: for the 13 remaining constructions, `python3 tools/zcols.py M N R 600 4 | grep ^total >> data/m2-constructions.tsv` (16 x 23 at 85 stayed OPEN here).
3. For the 14 UNSAT bounds, `python3 tools/ztypes.py M N R 1200 2 >> data/m2b-unsat.tsv` (M2b: split by column sizes and row types).
4. `gcc -O2 -o anneal tools/anneal.c -lm`, then `./anneal M N R SEED 4000000000` for every entry at R = printed Z - 1, seeds 1-8, 60 s each (M3; one extra row for 13 x 22 at 69) -> `data/m3-anneal.tsv`.
5. `python3 tools/e83_lemma.py > data/e83-lemma.txt` — the SAT-free half of the 13 x 22 argument.
6. `python3 tools/final.py` — re-checks every witness without SAT code and writes `data/results.tsv` and `data/witnesses.tsv`.

`tools/zsat.py` holds the counting bound and lexicographic clauses used by the others; its own `main` (plain SAT descending from the counting bound) was a smoke test only (8 x 8: 24; 13 x 13: 52; 13 x 22 timed out at 600 s). `tools/compare.py` supplies the witness checker and OEIS readers that `final.py` imports.
