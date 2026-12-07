# Volume 2 stable statistics

> Investigation research/inventory/v2-stable-statistics/ of the knuth-fascicles inventory: 4 recorded findings, 0 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/research/inventory/v2-stable-statistics/

Investigation `research/inventory/v2-stable-statistics/`.

# Volume 2 stable statistics

- **Record**: [`research/inventory/v2-stable-statistics/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v2-stable-statistics/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v2-stable-statistics/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/README.md)
- **Data files**: 0

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Floating-point rounding and relative error](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/floating-point-rounding/), [Online mean and variance](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/online-mean-and-variance/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v2-stable-statistics/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Knuth's 2024 p.232 correction uses both old and new mean in the product added to the running centered sum of squares. | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-err2-textxt) amendment 2.232 (2024-09-23) — Assumes: Floating-point operator order matters; the exact square form is not numerically identical. |
| [2](#finding-2) | observation | The p.234 correction bounds rounding error using min(abs(x),abs(round(x))), yielding both forward and inverse relative-error forms. | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-err2-textxt) bug 2.234 (2026-05-15); derivations.md §5-6 — Assumes: The source formula is observed; the explicit normalized-model proof and consequences are provisional derivations. |
| [3](#finding-3) | counterexample | For samples 10^12+1 through 10^12+4, binary64 raw-moment subtraction returns 0 instead of centered sum 5; the corrected online update returns 5. | [`research/inventory/v2-stable-statistics/check-results.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/check-results.json) — Assumes: One finite experiment, not a uniform numerical-stability theorem. |
| [4](#finding-4) | unknown | Compensated summation was not inventoried because a byte-pinned freely accessible source could not be retrieved in this environment. | [`research/inventory/v2-stable-statistics/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/README.md) — Assumes: Search snippets do not establish the complete theorem or substitute for a source pin. |
