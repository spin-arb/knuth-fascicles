# pf6a-sat-applications

> Investigation research/inventory/pf6a-sat-applications/ of the knuth-fascicles inventory: 5 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf6a-sat-applications/

Investigation `research/inventory/pf6a-sat-applications/`.

# pf6a-sat-applications

- **Record**: [`research/inventory/pf6a-sat-applications/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/pf6a-sat-applications/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/pf6a-sat-applications/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/LOG.md)
- **Data files**: 5

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/cellular-automaton-3x3/), [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/boolean-chain/), [Bounded model checking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bounded-model-checking/), [Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/cardinality-constraint-clauses/), [Conway's Game of Life](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/game-of-life/), [Digital tomography (binary image reconstruction from projections)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/digital-tomography/), [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/boolean-normal-forms/), [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/exact-cover-problem/), [Factoring as SAT (factor_fifo, factor_lifo, factor_rand)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/factoring-clauses/), [Graph colouring as SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph-coloring-clauses/), [Langford clauses langford(n) and langford'(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/langford-clauses/), [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/langford-pairs/), [Learning a short DNF from examples by SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/dnf-learning-clauses/), [McGregor graph (map of Gardner's 1975 April Fool hoax)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mcgregor-graph/), [Mutual exclusion protocols (Alice and Bob; Dijkstra, Peterson)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mutual-exclusion-protocol/), [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/n-queens-problem/), [Rivest's clauses R and R' (SAT test cases)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/rivest-clauses/), [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/satisfiability-problem/), [Single-stuck-at fault testing by SAT (ATPG)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/stuck-at-fault-testing/), [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/symmetric-boolean-function/), [Tseytin encoding of a Boolean chain](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/tseytin-encoding/), [Van der Waerden numbers W(j,k) and the clauses waerden(j,k;n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/van-der-waerden-number/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/pf6a-sat-applications/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | unknown | unknown | [`research/inventory/pf6a-sat-applications/data/recompute.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/recompute.tsv) |
| [2](#finding-2) | unknown | unknown | pf6a p.5 page image |
| [3](#finding-3) | unknown | unknown | [`research/inventory/pf6a-sat-applications/data/oeis-search-w3k-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/oeis-search-w3k-20261208.json) |
| [4](#finding-4) | unknown | unknown | recompute.tsv (derived, not printed) |
| [5](#finding-5) | unknown | unknown | [`research/inventory/pf6a-sat-applications/data/locators.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/locators.tsv) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/recompute.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/tools/recompute.py)
- [`tools/sample.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/tools/sample.py)
- [`tools/write_records.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/tools/write_records.py)
