# §7.1.2 Boolean evaluation · pf0c

> Section 7.1.2, Boolean evaluation, in Pre-fascicle 0c (pf0c) of The Art of Computer Programming: 4 algorithms, 2 theorems, 2 figures, 3 tables, 88 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 0c (draft), §7.1.2, pp. 0-28. Inventory record pf0c:7.1.2: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/

- **Record**: `pf0c:7.1.2` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0c/7.1.2.toml))
- **Pages**: pp. 0–28 (draft pagination)
- **Exercises**: pp. 29–37 (draft pagination)
- **Answers**: pp. 38–57 (draft pagination)
- **Edition**: pf0c pre-fascicle 0c, zeroth printing (revision 8), 30 January 2008 (copyright page; copyright 2006)
- **Parent**: `pf0c:7.1` (no unit record yet)
- **Incorporated into**: `v4a:7.1.2` (no unit record yet); same section number recorded in [v4f0 §7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f0/7.1.2/) — provisional; basis: title page 'A draft of Section 7.1.2: Boolean evaluation' and section-number match; Fascicle 0 (2008) and Volume 4A (2011) pagination not established
- **Standing**: (observed)
- **Evidence**: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz); [`research/inventory/pf0c-boolean-evaluation/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/LOG.md)

Pre-fascicle 0c (2008 draft) of Section 7.1.2: Boolean chains and their cost, length and depth; normal chains and Algorithm L; footprints; minimum-memory evaluation and the backward principle; exact costs of all 4- and 5-variable functions (Tables 1-2, Figs. 9-10) via top-down, bottom-up and special chains; multiple outputs (adders, sideways sums, decoders, multiplexers); Theorems S and L (Shannon-Lupanov); greedy-footprint synthesis (seven-segment display), partial functions (Table 3), tic-tac-toe, functional decomposition, local improvement, lower bounds (Red'kin, Blum, Stockmeyer-Meyer, Razborov). Page 0 holds the section heading; the 2008 pages differ from the printed Fascicle 0 and from Volume 4A, so err4f0 entries are aligned only where a concept record says so.

Same section number in other works: v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f0/7.1.2/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 0 | Section heading 7.1.2, epigraphs (Curtis 1962, Thoreau 1854) and Boolean chains  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) p.0 |
| 3 | Optimum chains for n = 4  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.3 |
| 5 | ‡ Evaluation with minimum memory  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.5 |
| 7 | ‡ Determining the minimum cost  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.7 |
| 8 | Historical notes  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) italic run-in p.8 |
| 9 | The case n = 5  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.9 |
| 11 | Multiple outputs  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.11 |
| 13 | Asymptotic facts  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.13 |
| 16 | Synthesizing a good chain  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.16 |
| 17 | Partial functions  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.17 |
| 18 | Tic-tac-toe  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.18 |
| 21 | ‡ Functional decomposition  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.21 |
| 24 | ‡ Decomposition of partial functions  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.24 |
| 25 | Larger values of n  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.25 |
| 26 | Lower bounds  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.26 |
| 28 | ‡ For further reading  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) run-in heading p.28 |
| 29 | Exercises  | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) p.29 |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/#alg-L) | Find normal lengths | 4 | L1–L6 (6 steps) | (observed) | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) p.4 |
| [Algorithm U](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/#alg-U) | – (in the answers; untitled, stated in the answer; Algorithm L modified to compute upper bounds U(f) and footprints (the footprint heuristic)) | 38–39 | U1–U6 (6 steps) | (observed) | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) pp.38-39 (answer 11) |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/#alg-S) | – (in the exercises; untitled, stated in exercise 37 (Snir, 1986); a prefix-computation algorithm with upward, downward and extension loops) | 31 | S1–S3 (3 steps) | (observed) | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) p.31 (exercise 37) |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/#alg-T) | – (in the exercises; untitled, stated in exercise 43; the operation of a finite state transducer) | 32 | T1–T4 (4 steps) | (observed) | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) p.32 (exercise 43) |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/#thm-S) | – | 13 | (observed) | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) p.13 |
| [Theorem L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/#thm-L) | – | 15 | (observed) | [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0c-ps-gz) p.15 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/#fig-9) | – (in the main) | 3 | – | – |
| [Fig. 10](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/#fig-10) | – (in the main) | 10 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/#table-1) | – | 5 | – | – |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/#table-2) | – | 9 | – | – |
| [Table 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/#table-3) | – | 19 | – | – |

## Exercises

- **Count**: 88
- **Ranges**: 1-88
- **Recommended (Knuth's ▸ marks)**: 28
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [20](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/exercises/#ex-20) [40], [21](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/exercises/#ex-21) [46], [24](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/exercises/#ex-24) [47], [67](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/exercises/#ex-67) [40], [88](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/exercises/#ex-88) [40]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/exercises/).

## Concepts

- **Defines**: [Algorithm L (Find normal lengths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/algorithm-7-1-2l/), [n-to-2^n binary decoder (all minterms)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/binary-decoder/), [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/boolean-chain/), [Lower bounds on combinational complexity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/boolean-complexity-lower-bounds/), [4 x 4-bit S-boxes whose coordinates all have cost 7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/cost-seven-s-box/), [Footprint heuristic (upper bounds U(f) and footprints phi(f))](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/footprint-heuristic/), [Full adder, half adder and sideways addition chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/full-adder/), [Functional (Ashenhurst-Curtis) decomposition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/functional-decomposition/), [Minimum-memory evaluation Cm(f)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/minimum-memory-computation/), [Partial Boolean function (don't-cares)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/partial-boolean-function/), [Theorem L (Shannon-Lupanov: C(n) ~ 2^n/n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/theorem-7-1-2l/), [Theorem S (almost every Boolean function costs more than 2^n/n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/theorem-7-1-2s/), [Tic-tac-toe as a Boolean chain](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/tic-tac-toe-boolean-player/), [Exact minimum cost via top-down, bottom-up and special chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/top-down-bottom-up-chain-search/)
- **Uses**: [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/bitwise-boolean-operations/), [2^m-way multiplexer M_m](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/multiplexer-function/), [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/sideways-addition/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| section 4.6.4 | v2 [§4.6.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v2/4.6.4/) |
| section 7.1.1 | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/), v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f0/7.1.1/) |
| section 7.1.4 | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf1b/7.1.4/), v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f1/7.1.4/) |
| section 7.4.1 | pf12a [§7.4.1 Components and traversal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf12a/7.4.1/) |
| section 7.5.1 | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf14a/7.5.1/), pf7a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf7a/7.5.1/), v4f7 [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f7/7.5.1/) |
| section 7.10 | not inventoried |
| section 5.3.4 | v3 [§5.3.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v3/5.3.4/) |
| exercise 7.2.1.2-20 | pf2b [Exercise 20](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf2b/7.2.1.2/exercises/#ex-20) in §7.2.1.2, v4f2 [Exercise 20](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f2/7.2.1.2/exercises/#ex-20) in §7.2.1.2 |
| exercise 7.1.1-125 | pf0b [Exercise 125](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/exercises/#ex-125) in §7.1.1 |
| exercise 7.1.1-132 | pf0b [Exercise 132](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/exercises/#ex-132) in §7.1.1 |
| exercise 7.1.1-32 | pf0b [Exercise 32](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/exercises/#ex-32) in §7.1.1 |
| exercise 4.3.1-39 | not inventoried |
| exercise 2.3.4.4-7 | not inventoried |
| table 7.1.1-1 | not inventoried |
| table 7.1.1-5 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/) | section 7.1.2 |
| pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf1a/7.1.3/) | section 7.1.2 |
| pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf1b/7.1.4/) | section 7.1.2 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf6a/7.2.2.2/) | section 7.1.2 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f6/7.2.2.2/) | section 7.1.2 |

## Errata

Errata to the printed [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f0/) whose locators fall in this section, as matched against this draft by an inventory investigation (6 of 8 exact). These are heads only (locator and date); the corrections themselves are in Knuth's errata file. Investigation evidence: [`research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0.tsv).

| Erratum | Printed head | Locator | In this draft | Page offset | Verdict |
|---|---|---|---|---|---|
| `err4f0.textxt:47` | 4f0.102 line $-17$ (09.02.14) | page | – | 96 | exact (page reading) |
| `err4f0.textxt:48` | 4f0.104 replacement for lines 18--34 (10.08.09) | page | – | 96 | page-only |
| `err4f0.textxt:49` | 4f0.113 replacement for {\eq(43)} and the preceding line (10.07.05) | equation 43 | – | 96 | exact |
| `err4f0.textxt:50` | 4f0.127 in exercise 37 (09.05.15) | exercise 37 | [Exercise 37](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/exercises/#ex-37) | 96 | exact |
| `err4f0.textxt:51` | 4f0.128 line 3 of exercise 42 (10.04.06) | exercise 42 | [Exercise 42](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/exercises/#ex-42) | 96 | exact |
| `err4f0.textxt:52` | 4f0.128 in exercise 43 (10.03.08) | exercise 43 | [Exercise 43](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/exercises/#ex-43) | 96 | exact |
| `err4f0.textxt:53` | 4f0.130 line 4 of exercise 67 (10.03.07) | exercise 67 | [Exercise 67](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/exercises/#ex-67) | 96 | exact |
| `err4f0.textxt:54` | 4f0.131 line 1 of exercise 76{(c)} (10.05.08) | exercise 76 | [Exercise 76](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/exercises/#ex-76) | 96 | exact |

[pf0c contents](@works/pf0c/#contents)
