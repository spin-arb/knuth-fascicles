# Functional (Ashenhurst-Curtis) decomposition

> Writing f(x) = g(y, h(z)) for a partition (Y, Z) of the variables; it exists iff the 2^|Y| x 2^|Z| truth-table array has at most two distinct columns, and random probes yielding Horn-clause implications find candidate partitions in about O(n^2) steps.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/concepts/functional-decomposition/

Concept `functional-decomposition`, type technique.

# Functional (Ashenhurst-Curtis) decomposition

Writing f(x) = g(y, h(z)) for a partition (Y, Z) of the variables; it exists iff the 2^|Y| x 2^|Z| truth-table array has at most two distinct columns, and random probes yielding Horn-clause implications find candidate partitions in about O(n^2) steps.

- **Record**: `functional-decomposition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/functional-decomposition.toml))
- **Type**: technique
- **Aliases**: disjoint decomposition, Shen-McKellar-Weiner test

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf0c/7.1.2/), p. 22 (draft pagination); observed): Shen, McKellar and Weiner (IEEE Trans. C-20, 1971): for x_i, x_j in Z and x_m in Y, evaluate f at x xor delta_l for the 8 settings of (i, j, m) (eq. (58)); bad pairs (three or more distinct column values) prove the implication x_i, x_j in Z =\> x_m in Z (eq. (59)). Only 88 of 256 patterns are good, so a random f shows bad pairs after about 1.5 probes; the implications are Horn clauses (exercise 74).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-fasc0c-ps-gz) p.22
- **construction** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf0c/7.1.2/), p. 24 (draft pagination); observed): Partial functions: a decomposition exists iff the incompatibility graph of the columns is bipartite (Hight 1973; Boros, Gurvich, Hammer, Ibaraki, Kogan 1995), or (2^r-)colorable for Curtis's form; Ashenhurst's theorem no longer applies, so all decompositions must be explored.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-fasc0c-ps-gz) p.24

### Results

- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf0c/7.1.2/), p. 21 (draft pagination); observed): Ashenhurst (1952; Annals Comp. Lab. Harvard 29 (1957)): f = g(x1..xk, h(x(k+1)..xn)) iff the columns of the 2^k x 2^(n-k) array have at most two distinct values; once a nontrivial decomposition is found f may be reduced at once. Curtis (JACM 1961): f = g(y, h1(z), ..., hr(z)) iff at most 2^r distinct columns.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-fasc0c-ps-gz) p.21,24

### Examples

- **example** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf0c/7.1.2/), p. 22 (draft pagination); observed): The 9-variable pi function is indecomposable (170 of 252 cases decided at once); (det X) mod 2 for a 3 x 3 Boolean matrix gives 198 implications (60), with 8 distinct columns when Z = {x4..x9}, i.e. cofactor expansion; \[per X \> 0\] gives 180; the comparison (x1x2x3x4)_2 \>= (x5x6x7x8)_2 + x9 has three decompositions.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-fasc0c-ps-gz) p.22-24

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf0c/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/concepts/boolean-chain/) | (observed) | pf0c p.21 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (provisional) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20..., re-fetched and digest-matched 2026-12-06); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (provisional) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20..., re-fetched and digest-matched 2026-12-06); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/wikidata/) | [`Q5215396`](https://www.wikidata.org/wiki/Q5215396) | related | (provisional) | Wikidata Query Service 2026-12-06: the English Wikipedia article 'Functional decomposition' is about Q5215396 ('functional decomposition') ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/wikipedia/) | [`en:Functional_decomposition`](https://en.wikipedia.org/wiki/Functional_decomposition) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
