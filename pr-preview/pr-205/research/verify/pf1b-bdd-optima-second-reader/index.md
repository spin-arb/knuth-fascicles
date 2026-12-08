# pf1b-bdd-optima-second-reader

> Investigation research/verify/pf1b-bdd-optima-second-reader/ of the knuth-fascicles inventory: 6 recorded findings, 6 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/verify/pf1b-bdd-optima-second-reader/

Investigation `research/verify/pf1b-bdd-optima-second-reader/`.

# pf1b-bdd-optima-second-reader

- **Record**: [`research/verify/pf1b-bdd-optima-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/pf1b-bdd-optima-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/pf1b-bdd-optima-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader/README.md)
- **Data files**: 7

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/pf1b-bdd-optima-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Second reading of pf1b's printed multiplication BDD data: under apply-built ROBDDs and, separately, a truth-table subfunction count (neither sharing code or method with the first reading's profile-chart programme), Table 1's four sizes, h25's 2090 and 35441 and four of Table 2's six sizes are attained; Table 2's 8x8 best ordering gives 9944 (printed 9700) and its 12x12 worst 4209095 (printed 4224195), so the first reading's two counterexamples stand on three independent evaluators. | data/eval-printed.tsv; data/profile-eval.tsv; tools/robdd.c; tools/profile_eval.py — Assumes: orderings typed from 220 dpi renders of the pinned draft; B counts both sinks |
| [2](#finding-2) | observation | The rank reading of pf1b's ordering notation (subscript at an operand bit = that bit's rank, rank 1 at the root, operands printed most significant bit first; (1pi..npi) likewise) is the only one of six readings tried that attains any printed size. | data/eval-printed.tsv |
| [3](#finding-3) | observation | Both repairs inferred by the first reading reproduce: the 8x8 best row with the second operand's ranks reversed gives 9700; the 12x12 worst row with adjacent printed entries x11 x23 exchanged gives 4224195. | data/profile-eval.tsv; data/repairs.txt — Assumes: repairs remain inferences about what Knuth intended |
| [4](#finding-4) | observation | Exact Bmin(Z_n), Bmax(Z_n) and optimal-ordering counts for n = 1..9 (Bmin = p.47's 4 ... 1717) and exact n x n product-base Bmin and Bmax for n = 1..8 (8x8: 9700 and 28678, 4 optimal orderings) reproduce the first reading's values under an independent numpy subset programme checked against every ordering's BDD for n <= 4. | data/dp-mid.txt; data/dp-base.txt; data/dp-check.txt; tools/fs_dp.py |
| [5](#finding-5) | operation | A 150-line apply-based ROBDD package (unique table, lossy computed table, no GC) builds any m x n product base or the hidden weighted bit in a given order; 24-variable bases of 4 million nodes take about 5 s and under 2 GB. | tools/robdd.c — Assumes: one job per fresh table |
| [6](#finding-6) | next | Exact Bmin(Z_10), Bmin(Z_11) by a second programme (about 3.5 h and 50 h projected for tools/fs_dp.py; a C port would bring n = 10 within a session) and anyone's exact Bmin(Z_12), Bmax(h25), Bmin(h25); the 12x12 and 16x8 base optima remain out of reach of subset programmes. | data/dp-mid.txt timings |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/add_notes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader/tools/add_notes.py)
- [`tools/eval_printed.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader/tools/eval_printed.py)
- [`tools/fs_dp.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader/tools/fs_dp.py)
- [`tools/profile_eval.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader/tools/profile_eval.py)
- [`tools/repairs.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader/tools/repairs.py)
- [`tools/robdd.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader/tools/robdd.c)
