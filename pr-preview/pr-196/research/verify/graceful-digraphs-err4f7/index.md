# Verify err4f7 heads 24-25: graceful digraphs (v4f7 pp.25-26)

> Investigation research/verify/graceful-digraphs-err4f7/ of the knuth-fascicles inventory: 6 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/verify/graceful-digraphs-err4f7/

Investigation `research/verify/graceful-digraphs-err4f7/`.

# Verify err4f7 heads 24-25: graceful digraphs (v4f7 pp.25-26)

- **Record**: [`research/verify/graceful-digraphs-err4f7/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/graceful-digraphs-err4f7/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/graceful-digraphs-err4f7/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/README.md)
- **Data files**: 32

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/graceful-digraphs-err4f7/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err4f7.textxt:24 (v4f7 p.25 line -6) agrees: the graceful labeling of Fig. 109(b) (set-inclusion digraph of a 3-element universe, 12 arcs, q = 13) has an equivalence class of exactly 1872 labelings, by closure under the generators (A1) and by partitioning all 7488 graceful labelings into 4 classes of 1872 (A2). The uncorrected 156 equals 13 x 12, the class under translation and unit multiplication alone, i.e. without the 12 automorphisms and antiautomorphisms (6 + 6). | [`research/verify/graceful-digraphs-err4f7/code/claim_a.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/code/claim_a.py); data_claim_a.txt; pf7a p.25-26 (fasc7a.ps.gz, display (44)) — Assumes: labeling (b) read from pf7a (44) LO and NAME arrays; equivalence as defined on pf7a p.25 (i)-(iv) |
| [2](#finding-2) | observation | The set-inclusion digraph of Fig. 109(a) has exactly 7488 graceful labelings mod 13, forming 4 equivalence classes of 1872 each. | [`research/verify/graceful-digraphs-err4f7/data_claim_a.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/data_claim_a.txt) — Assumes: equivalence as on pf7a p.25 |
| [3](#finding-3) | oracle | Per-arc-count numbers of graceful digraphs among the 1540944 nonisomorphic six-vertex digraphs (m = 0..30), under both readings of the definition, agreed by two independent methods (nauty geng\|directg plus backtracking; label-side generation plus own isomorphism-class marking): research/verify/graceful-digraphs-err4f7/data_b2.txt, data_b2_exempt.txt, data_b1/. | [`research/verify/graceful-digraphs-err4f7/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/README.md) (Results) — Assumes: pf7a p.24 definition; A000273(6) = 1540944 reproduced as a control (authorities/oeis-A000273.json) |
| [4](#finding-4) | operation | Graceful-digraph counting on n <= 6 vertices without nauty: generate labeled graceful digraphs from 0-containing label sets (one arc per difference), set bits in a 2^30 bitset, count classes by marking all 720 relabelings of each unmarked mask; about one CPU-minute and 256 MB. | [`research/verify/graceful-digraphs-err4f7/code/b2_count.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/code/b2_count.c) — Assumes: n = 6 only as written (30-bit masks) |
| [5](#finding-5) | observation | err4f7.textxt:25 (v4f7 p.26 line -11): among the 1540944 nonisomorphic six-vertex digraphs, 844164 are graceful when isolated vertices need no label (matching the corrected value exactly), and 844114 when all six vertices must carry distinct labels in 0..m as the pf7a p.24 definition literally requires; the 50 difference is exactly the digraphs with 0-4 arcs. Two independent methods agree for every arc count. | [`research/verify/graceful-digraphs-err4f7/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/README.md) (Results); data_b1/, data_b2.txt, data_b2_exempt.txt; SHA256SUMS — Assumes: pf7a p.24 definition and p.26 isolated-vertex convention; nauty for B1 only |
| [6](#finding-6) | observation | No OEIS sequence contains 844164, 844161 or 844114 (search 2026-12-04), so the graceful-digraph counts are not indexed there. | [`research/verify/graceful-digraphs-err4f7/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/README.md) — Assumes: OEIS search API at query time |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`code/b1_test.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/code/b1_test.c)
- [`code/b2_count.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/code/b2_count.c)
- [`code/claim_a.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/code/claim_a.py)
- [`code/run_b1.sh`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/graceful-digraphs-err4f7/code/run_b1.sh)
