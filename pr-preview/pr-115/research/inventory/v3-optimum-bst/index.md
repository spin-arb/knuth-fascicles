# Optimum binary search trees: bounded investigation

> Investigation research/inventory/v3-optimum-bst/ of the knuth-fascicles inventory: 5 recorded findings, 0 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/research/inventory/v3-optimum-bst/

Investigation `research/inventory/v3-optimum-bst/`.

# Optimum binary search trees: bounded investigation

- **Record**: [`research/inventory/v3-optimum-bst/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v3-optimum-bst/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v3-optimum-bst/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/README.md)
- **Data files**: 0

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Interval dynamic programming for optimum binary search trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/optimum-bst-dynamic-programming/), [Monotone roots and the quadratic optimum-search-tree bound](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/optimum-bst-monotone-roots/), [Weighted binary search tree optimization](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/optimum-binary-search-tree/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v3-optimum-bst/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Volume 3 p.711 replacement answer 29 supplies a primary-source maximum-cost counterpart to optimum BSTs: some worst tree is degenerate, with an O(n log n) construction cited via exercise 6.1-14. | sources/knuth/errata/err3.textxt p.711, dated 2023-11-11 — Assumes: The erratum does not identify answer 29's section or reproduce its original input. |
| [2](#finding-2) | operation | Retain successful-search empty intervals at zero, root-key removal in the recurrence, and a consistent largest-minimizer tie rule; the generic split recurrence in Knuth optimization is not an interchangeable implementation template. | [`inventory/concepts/optimum-bst-dynamic-programming.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/optimum-bst-dynamic-programming.toml); [`inventory/concepts/optimum-bst-monotone-roots.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/optimum-bst-monotone-roots.toml); source-pins.json — Assumes: Nonnegative static key weights; unsuccessful-search gaps excluded. |
| [3](#finding-3) | observation | Cubic and restricted interval DPs agree with exhaustive tree minima on 1093 small weight vectors; all 19956 interval roots obey monotonicity under the largest-minimizer convention. | [`research/inventory/v3-optimum-bst/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/check.py); [`research/inventory/v3-optimum-bst/check-results.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/check-results.json) — Assumes: n=0..6 and weights in {0,1,2}; finite evidence, not a general proof. |
| [4](#finding-4) | obstruction | Exact hardcover optimum-tree pages, Algorithm K identity and the full specialized root theorem proof were not established by admitted byte-pinned sources; the Knuth paper was web-readable but its original bytes could not be retrieved under current network grants. | [`research/inventory/v3-optimum-bst/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/README.md); [`inventory/units/v3/6.2.2.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v3/6.2.2.toml) — Assumes: No source digest invented; index-sheet item locators alone do not identify mathematics. |
| [5](#finding-5) | operation | An independently derived four-case interval-root proof supplies the successful-search quadrangle inequality including empty overlaps; largest-minimizer exchange comparisons then establish both monotone-root bounds. | [`research/inventory/v3-optimum-bst/monotonicity-proof.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/monotonicity-proof.md); check-results.json (163410 finite inequalities) — Assumes: Nonnegative key weights, exact arithmetic, successful searches only. Provisional independent derivation, not an identification of Knuth's printed proof. |
