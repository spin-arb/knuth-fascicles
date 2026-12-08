# err1: every entry of Knuth's Volume 1 errata (after 2021), resolved

> Investigation research/errata/err1/ of the knuth-fascicles inventory: 4 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/errata/err1/

Investigation `research/errata/err1/`.

# err1: every entry of Knuth's Volume 1 errata (after 2021), resolved

- **Record**: [`research/errata/err1/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err1/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err1/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1/README.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: v1 [§answers Answers to Exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/answers/), v1 [§app-b Index to Notations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/app-b/), v1 [§app-c Index to Algorithms and Theorems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/app-c/), v1 [§index Index and Glossary](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/index/), v1 [§1.2.3 Sums and Products](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/1.2.3/), v1 [§1.2.5 Permutations and Factorials](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/1.2.5/), v1 [§1.2.6 Binomial Coefficients](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/1.2.6/), v1 [§1.2.9 Generating Functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/1.2.9/), v1 [§1.2.11.1 The O-notation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/1.2.11.1/), v1 [§1.2.11.2 Euler's summation formula](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/1.2.11.2/), v1 [§1.3.1 Description of MIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/1.3.1/), v1 [§1.4.3.1 A MIX simulator](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/1.4.3.1/), v1 [§1.4.5 History and Bibliography](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/1.4.5/), v1 [§2.2.1 Stacks, Queues, and Deques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/2.2.1/), v1 [§2.3 Trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/2.3/), v1 [§2.3.4.6 History and bibliography](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/2.3.4.6/), v1 [§2.6 History and Bibliography](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v1/2.6/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err1/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err1.textxt has 190 heads: 4 page-0.666 worked examples and 186 errata (93 amendments, 67 bugs, 26 improvements); page span 1 to 630; 26 heads sit in the answers and 4 in appendices and index | [`inventory/errata/err1.textxt/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err1.textxt/); [`research/errata/err1/tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1/tools/build_rows.py) — Assumes: heads parsed as in err4f2 (entries.py) |
| [2](#finding-2) | operation | A text change and the answer or reference it forces are separate heads on separate pages (renumbered equations 22-26 and 469-470; exercise 22/25 on p.70 and answers 24-26 on p.485; exercises 21-23 on pp.106-107 and answers on p.502); pairing them fixes the section of the later page when the earlier is anchored | [`research/errata/err1/data/annotations.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1/data/annotations.tsv) rows 14/124, 29-30/135-136, 56-58/153-156, 81/165 — Assumes: pairs read from the entries' own wording |
| [3](#finding-3) | obstruction | Volume 1's section page spans are not available from free sources (the index sheet gives algorithm/theorem pages only; the publisher list gives titles without pages), so most units are topic-and-order inferences and 7 are unknown | [`research/errata/err1/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1/README.md) — Assumes: next lever is the printed contents or a library copy |
| [4](#finding-4) | counterexample | Page 0.666 holds one worked example per macro (4 heads), not one | sources/knuth/errata/err1.textxt — Assumes: as for err4f2 |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1/tools/build_rows.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1/tools/entries.py)
