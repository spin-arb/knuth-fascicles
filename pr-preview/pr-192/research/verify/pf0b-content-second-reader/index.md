# pf0b-content-second-reader

> Investigation research/verify/pf0b-content-second-reader/ of the knuth-fascicles inventory: 3 recorded findings, 5 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/verify/pf0b-content-second-reader/

Investigation `research/verify/pf0b-content-second-reader/`.

# pf0b-content-second-reader

- **Record**: [`research/verify/pf0b-content-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/pf0b-content-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/pf0b-content-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/README.md)
- **Data files**: 11

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Counting Boolean functions by class (Tables 3-5)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/boolean-function-classification/), [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/boolean-normal-forms/), [Horn clauses and Horn functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/horn-function/), [Krom clauses and Krom functions (2CNF)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/krom-function/), [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/median-algebra/), [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/monotone-boolean-function/), [Self-dual Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/self-dual-boolean-function/), [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/symmetric-boolean-function/), [Theorem C (convex hulls in a median graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-1-1c/), [Theorem H (Horn functions are the AND-closed functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-1-1h/), [Theorem K (2SAT via strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-1-1k/), [Theorem P (Post: monotone self-dual functions are median compositions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-1-1p/), [Theorem S (Schaefer: 2CNF functions are median-closed)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-1-1s/), [Theorem T (Chow: threshold functions are determined by N and Sigma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-1-1t/), [Threshold functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/threshold-function/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/pf0b-content-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | An independent recomputation of pf0b Tables 3-5 (Section 7.1.1 draft, p.33), sharing no code with the first reading, reproduces every printed value for n <= 5 and, at n = 6, the arbitrary, self-dual and canalizing entries of all three tables, Table 3's monotone (7,828,354) and both (2,646), and Table 5's both (21). Horn and Krom rows were built by splitting on the top variable rather than by testing all 2^32 functions; classes by explicit orbits and by Burnside with a signed union-find. | [`research/verify/pf0b-content-second-reader/data/tables-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/tables-output.txt); tools/tables.c — Assumes: the text layer of fasc0b.ps.gz p.33 renders Tables 3-5 digits faithfully |
| [2](#finding-2) | observation | At n = 6 the 2646 monotone self-dual functions lie in 30 permutation classes, and the 1684 threshold ones among them in 21 permutation classes and 21 NPN classes, so Table 5's 'both' row (21) counts self-dual threshold classes while Table 4's (30) counts monotone self-dual ones; this confirms the first reading's interpretation by a second computation. | [`research/verify/pf0b-content-second-reader/data/extras-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/extras-output.txt); data/orb6-classes-both6-output.txt; data/orb6-classes-thr6-output.txt — Assumes: scipy HiGHS LP feasibility with margin 1 decides threshold exactly at this size |
| [3](#finding-3) | observation | Integer weights \|w_j\| <= B reach 812, 8332, 32812, 62572 and 94572 five-variable threshold functions for B = 1..5 (and 56, 104 at n = 3; 218, 986, 1882 at n = 4), so the least sufficient bound is 1, 1, 2, 3, 5 for n = 1..5 and 32,000 functions of 5 variables need weight 5. | [`research/verify/pf0b-content-second-reader/data/orb6-reach-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/orb6-reach-output.txt); tools/orb6.c — Assumes: 94572 is the complete count (Table 3, p.33) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/tools/apply.py)
- [`tools/extras.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/tools/extras.py)
- [`tools/orb6.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/tools/orb6.c)
- [`tools/readback2.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/tools/readback2.py)
- [`tools/tables.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/tools/tables.c)
