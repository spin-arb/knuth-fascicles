# prefascicles-2a-2b

> Investigation research/inventory/prefascicles-2a-2b/ of the knuth-fascicles inventory: 6 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/research/inventory/prefascicles-2a-2b/

Investigation `research/inventory/prefascicles-2a-2b/`.

# prefascicles-2a-2b

- **Record**: [`research/inventory/prefascicles-2a-2b/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/prefascicles-2a-2b/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/prefascicles-2a-2b/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Algorithm 7.2.1.1D (Doubly recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1d/), [Algorithm 7.2.1.1F (Prime and preprime string generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1f/), [Algorithm 7.2.1.1G (Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1g/), [Algorithm 7.2.1.1H (Loopless reflected mixed-radix Gray generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1h/), [Algorithm 7.2.1.1K (Loopless reflected subforest generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1k/), [Algorithm 7.2.1.1L (Loopless Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1l/), [Algorithm 7.2.1.2G (General permutation generator)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-2g/), [Algorithm 7.2.1.2H (Dual permutation generator)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-2h/), [Algorithm 7.2.1.2P (Plain changes)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-2p/), [Algorithm 7.2.1.2T (Plain change transitions)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-2t/), [Algorithm 7.2.1.2X (Lexicographic permutations with restricted prefixes)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-2x/), [Balanced Gray cycle](https://spin-arb.github.io/knuth-fascicles/concepts/balanced-gray-code/), [Focus pointers](https://spin-arb.github.io/knuth-fascicles/concepts/focus-pointers/), [Gray binary code](https://spin-arb.github.io/knuth-fascicles/concepts/gray-binary-code/), [Gray cycle (binary)](https://spin-arb.github.io/knuth-fascicles/concepts/gray-cycle/), [Gray path (binary)](https://spin-arb.github.io/knuth-fascicles/concepts/gray-path/), [Monotonic Gray path](https://spin-arb.github.io/knuth-fascicles/concepts/monotonic-gray-code/), [Plain changes](https://spin-arb.github.io/knuth-fascicles/concepts/plain-changes/), [Prime string](https://spin-arb.github.io/knuth-fascicles/concepts/prime-string/), [Reflected mixed-radix Gray code](https://spin-arb.github.io/knuth-fascicles/concepts/mixed-radix-gray-code/), [Universal cycle of permutations](https://spin-arb.github.io/knuth-fascicles/concepts/universal-cycle-of-permutations/), [Walsh functions](https://spin-arb.github.io/knuth-fascicles/concepts/walsh-function/).

Sections: pf2a [§7.2 Generating all possibilities](https://spin-arb.github.io/knuth-fascicles/works/pf2a/7.2/), pf2a [§7.2.1 Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/works/pf2a/7.2.1/), pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/works/pf2a/7.2.1.1/), pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/works/pf2b/7.2.1.2/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/prefascicles-2a-2b/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Pre-fascicle 2a (rev. 14, 10 Dec 2004) holds 7.2, 7.2.1 and 7.2.1.1 Generating all n-tuples (pp.1-39; 10 algorithms M, G, L, H, K, S, A, R, D, F; Theorems D, P, Q, Corollary B, Definitions P, Q; Table 1; Figs. 10-17; 112 exercises); pre-fascicle 2b (rev. 12, 10 Dec 2004) holds 7.2.1.2 Generating all permutations (pp.1-37; 9 algorithms L, P, T, G, X, H, C, E, V; Lemma S, Theorem R; Figs. 18-25; 112 exercises) | [`inventory/units/pf2a/*.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf2a/*.toml); [`inventory/units/pf2b/7.2.1.2.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf2b/7.2.1.2.toml) — Assumes: pages are the drafts' |
| [2](#finding-2) | observation | The 2004 drafts' pages map onto the printed Fascicle 2 (2005) with one constant offset per zone: 7.2.1.1 text and exercises +0, 7.2.1.2 text and exercises +38, 7.2.1.1 answers +36, 7.2.1.2 answers +63; 93 of 102 err4f2 locators land exactly, 7 within two pages (mostly items continuing onto the next page), 2 name an algorithm absent from the draft | [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv) — Assumes: agreement on tested items; untested pages can differ |
| [3](#finding-3) | observation | The printed Fascicle 2's page 11 has an algorithm with steps W1 and W2 (err4f2 heads 4f2.11) for which pre-fascicle 2a has no algorithm head; pf2a's p.10-11 hold Algorithm L | [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv); [`inventory/units/pf2a/7.2.1.1.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf2a/7.2.1.1.toml) — Assumes: the draft predates the algorithm or it is labelled differently; which is unknown |
| [4](#finding-4) | observation | Knuth's preface lists of research problems (rated 46 or higher) agree exactly with the exercises' printed ratings in both drafts: pf2a 43, 46, 47, 53, 55, 62; pf2b 71, 109 | [`inventory/units/pf2a/7.2.1.1.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf2a/7.2.1.1.exercises.tsv); [`inventory/units/pf2b/7.2.1.2.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf2b/7.2.1.2.exercises.tsv) |
| [5](#finding-5) | operation | errata_align.py: offsets between a draft's pagination and a printed fascicle from the heads of Knuth's errata (exercise, answer, step locators), reusable for pre-fascicles 0a-4b against err4f0-err4f4 | [`research/inventory/prefascicles-2a-2b/tools/errata_align.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/tools/errata_align.py) — Assumes: heads parsed by research/inventory/initial-research-surface/tools/errata_heads.py |
| [6](#finding-6) | conjecture | Lead (not verified): with the zone offsets, every err4f2 row that names only a page and line can be placed in a draft page of pf2a/pf2b (and so in a section and usually an item), which starts errata-resolution for v4f2 without the printed book | [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv) — Assumes: offsets hold on untested pages within one page |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/errata_align.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/tools/errata_align.py)
- [`tools/records_2.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/tools/records_2.py)
- [`tools/structure_pages.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/tools/structure_pages.py)
