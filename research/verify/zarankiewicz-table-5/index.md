# zarankiewicz-table-5

> Investigation research/verify/zarankiewicz-table-5/ of the knuth-fascicles inventory: 4 recorded findings, 9 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/research/verify/zarankiewicz-table-5/

Investigation `research/verify/zarankiewicz-table-5/`.

# zarankiewicz-table-5

- **Record**: [`research/verify/zarankiewicz-table-5/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/zarankiewicz-table-5/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/zarankiewicz-table-5/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/README.md)
- **Data files**: 9

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/zarankiewicz-table-5/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | All 390 entries of Section 7.2.2.2 Table 5 as printed in pf6a (p.107, draft of 23 Sep 2015; Z(m,n) = 1 + the maximum number of 1s in a quad-free m x n matrix, m = 2..16, n = 2..27) were recomputed exactly: 389 agree and the one exception is Z(13,22), printed 80, whose true value is 70, the value err4b.textxt:83 (26.03.17) gives for Volume 4B p.291. | [`research/verify/zarankiewicz-table-5/data/results.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/data/results.tsv); [`research/verify/zarankiewicz-table-5/data/witnesses.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/data/witnesses.tsv); fasc6a.ps.gz p.107 (sha256 a2004921...) — Assumes: symmetry breaking by lexicographic order inside row and column blocks (argument in tools/zcols.py and tools/ztypes.py); CaDiCaL 1.5.3 UNSAT verdicts trusted without proof certificates, except where the counting bound or tools/e83_lemma.py settles the entry |
| [2](#finding-2) | observation | Z(13,22) = 70 has a short hand proof: 70 ones force column sizes 4^4 3^18 with every pair of the 13 rows in exactly one column, so each row lies in an even number of 4-columns, and four 4-subsets of a 13-set pairwise meeting in at most one point cannot cover every point an even number of times. 80, the draft's and Volume 4B's original value, already exceeds the simple counting bound (at most 70 ones). | [`research/verify/zarankiewicz-table-5/tools/e83_lemma.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/e83_lemma.py); [`research/verify/zarankiewicz-table-5/data/e83-lemma.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/data/e83-lemma.txt) — Assumes: none beyond the definition |
| [3](#finding-3) | capability | Exact Zarankiewicz numbers z(m,n;2,2) up to 16 x 27 in seconds per entry: split by column-size multisets admitted by the pair count, then by row types (how many columns of each size contain the row), each case a small CaDiCaL instance with block-wise lexicographic symmetry breaking; constructions by simulated annealing when SAT stalls. | [`research/verify/zarankiewicz-table-5/tools/ztypes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/ztypes.py); [`research/verify/zarankiewicz-table-5/tools/anneal.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/anneal.c) — Assumes: enumeration of row types becomes slow (minutes) once the pair-count slack exceeds about 2; used here only for slack 0-1 |
| [4](#finding-4) | observation | No concept record covers Zarankiewicz numbers or quad-free matrices (v4b 7.2.2.2 Table 5; pf6a pp.106-107, exercises 448-449, 495-497), though OEIS A376167 (Knuth's convention, citing Table 5), A400558 and A001197 index them: a candidate for fascicle-inventory and classification-crosswalk. | [`research/verify/zarankiewicz-table-5/data/oeis-pin.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/data/oeis-pin.tsv); grep of inventory/ on 2026-12-08 — Assumes: the exercise numbers are the draft's (pf6a), as the text cites them |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/README.md)
- [`tools/anneal.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/anneal.c)
- [`tools/compare.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/compare.py)
- [`tools/driver.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/driver.py)
- [`tools/e83_lemma.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/e83_lemma.py)
- [`tools/final.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/final.py)
- [`tools/zcols.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/zcols.py)
- [`tools/zsat.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/zsat.py)
- [`tools/ztypes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/zarankiewicz-table-5/tools/ztypes.py)
