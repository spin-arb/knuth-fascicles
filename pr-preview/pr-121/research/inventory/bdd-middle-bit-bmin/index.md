# bdd-middle-bit-bmin

> Investigation research/inventory/bdd-middle-bit-bmin/ of the knuth-fascicles inventory: 7 recorded findings, 7 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/research/inventory/bdd-middle-bit-bmin/

Investigation `research/inventory/bdd-middle-bit-bmin/`.

# bdd-middle-bit-bmin

- **Record**: [`research/inventory/bdd-middle-bit-bmin/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/bdd-middle-bit-bmin/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/bdd-middle-bit-bmin/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/LOG.md)
- **Data files**: 7

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Master profile chart](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/concepts/master-profile-chart/), [Theorem X (Woelfel: the middle bit of multiplication needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/concepts/theorem-7-1-4x/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/bdd-middle-bit-bmin/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | pf1b p.47's Bmin(Z_n) row is exact for n = 1..11 (4 ... 9654), recomputed over all (2n)! orderings by an exact subset dynamic programme on the master profile chart; n = 12 was stopped unfinished after 3 h (printed value attained by Table 1's ordering only). | data/bmin-results.tsv; tools/bmin.c; data/brute-check.txt (programme = exhaustive enumeration on 11 small cases) — Assumes: B counts both sinks, as Knuth's B(Z_1) = 4 |
| [2](#finding-2) | observation | Orderings printed as (pi_1..pi_n) or as operand subscripts (pf1b p.38, Tables 1-2) give the rank of each variable, not a root-first list: under this reading h25's 2090/35441 and 8 of 10 table entries are attained exactly; the other reading misses every one. | data/eval-printed.txt; data/verify-tables.txt — Assumes: operands printed most significant bit first |
| [3](#finding-3) | counterexample | pf1b Table 2 (p.46): the printed 8x8 best ordering has 9944 nodes, not 9700; reversing the second operand's row gives 9700 (one of exactly 4 optimal orderings); no single transposition does. | data/eval-printed.txt; data/transpositions-8x8-best.txt; 400 dpi render of PDF p.54 — Assumes: no err4f1/err4a entry; printed-fascicle state unknown |
| [4](#finding-4) | counterexample | pf1b Table 2 (p.46): the printed 12x12 worst ordering has 4209095 nodes, not 4224195; exchanging the adjacent printed entries x11 x23 (ranks of y5, y4) gives exactly 4224195, the only one of 276 transpositions that does. | data/transpositions-12x12-worst.txt; data/eval-printed.txt — Assumes: whether 4224195 is the true Bmax of the 12x12 base is not checked (48-hour-class computation) |
| [5](#finding-5) | observation | Exact n x n product base, n <= 9: Bmax/Bmin rises 1.00 -> 3.56 by about 1.2 per step (printed 12x12: 6.51), so p.47's suggestion that all orderings might be roughly equivalent fits the tabulated sizes but not the growth; Bmin tracks about 2.4 x 2^(3n/2), the exponent of Corollary Y. | data/bmin-results.tsv — Assumes: small n only; no asymptotic claim |
| [6](#finding-6) | operation | Exact Bmin/Bmax/number-of-optima for any function of up to about 24 variables with modest subfunction counts: DFS over the binomial tree of variable subsets carrying deduplicated compact subfunction tables (memory = one root-to-leaf path), edge weights c(A,v) stored, min/max/count DP over subsets; EVAL mode gives B of a given ordering in seconds for 24 variables. | tools/bmin.c — Assumes: N <= 25 (2^N x N x 4 bytes of weights) |
| [7](#finding-7) | next | Exact Bmin and Bmax of Z_12 and h25 over all orderings (to confirm 21931, 866283, 2090, 35441 are the optima, not only attained; both runs exceeded this session, Z_12 > 3 h on 4 cores); exact 12x12 and 16x8 base optima are out of reach of this programme (projected days) and would need Knuth's QDD-based chart (exercise 138) or symmetry reduction. | tools/bmin.c timings in LOG |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/bmin.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/bmin.c)
- [`tools/brute_check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/brute_check.py)
- [`tools/collect_results.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/collect_results.py)
- [`tools/eval_printed.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/eval_printed.py)
- [`tools/theorem_a.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/theorem_a.py)
- [`tools/transpositions.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/transpositions.py)
- [`tools/verify_tables.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/verify_tables.py)
