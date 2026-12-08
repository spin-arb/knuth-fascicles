# pf0a-combinatorial-intro

> Investigation research/inventory/pf0a-combinatorial-intro/ of the knuth-fascicles inventory: 5 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/research/inventory/pf0a-combinatorial-intro/

Investigation `research/inventory/pf0a-combinatorial-intro/`.

# pf0a-combinatorial-intro

- **Record**: [`research/inventory/pf0a-combinatorial-intro/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/pf0a-combinatorial-intro/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/pf0a-combinatorial-intro/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-combinatorial-intro/LOG.md)
- **Data files**: 0

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf0a/7/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/pf0a-combinatorial-intro/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-combinatorial-intro/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Pre-fascicle 0a (revision 3, 30 Jan 2008) prints the Chapter 7 introduction on pp.1-35 with 16 bold run-in subsections, exercises 1-145 on pp.36-46, answers pp.47-66, Index and Glossary pp.67-74; front matter i-x includes a draft Preface to Volume 4 (pp.v-ix); printed page = PDF page - 10. | [`inventory/units/pf0a/7.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0a/7.toml); [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc0a-ps-gz) |
| [2](#finding-2) | observation | Named items: Algorithm B (bipartiteness testing, B1-B8) and Algorithm H (graph generator for specified degrees, H1-H4), Theorem B, Lemma M, Corollary H, Figs. 1-5, equations (1)-(66); no tables; an unlettered MMIX program for Algorithm B in answer 71. | [`inventory/units/pf0a/7.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0a/7.toml) |
| [3](#finding-3) | observation | All 145 exercises have answers printed; the earlier extractor count of 137 answer heads (research/errata/err4f0-draft-align/findings.tsv) is not reproduced (its cause not established). | [`inventory/units/pf0a/7.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0a/7.exercises.tsv); [`research/inventory/pf0a-combinatorial-intro/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-combinatorial-intro/LOG.md) |
| [4](#finding-4) | observation | The exercises rated 46 or more (15, 16, 67, 125) are exactly the preface's research problems, as in pf3a/pf3b. | [`inventory/units/pf0a/7.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0a/7.exercises.tsv) |
| [5](#finding-5) | observation | Langford pairs, the exact cover problem, Hamiltonian paths and majorization are defined in this draft, earlier in book order than their pf5b/pf5c/pf8a/pf3b sections. | [`inventory/units/pf0a/7.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0a/7.toml) — Assumes: reading of pp.1, 15, 30, 35 |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_unit.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-combinatorial-intro/tools/build_unit.py)
