# Algorithm 7H (Graph generator for specified degrees)

> Given d1 >= ... >= dn, builds a graph on {1..n} with those degrees, or stops if the sequence is not graphical, by repeatedly joining the last vertex to the highest-degree vertices; column counts of the degree tableau let each edge be chosen in constant time.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7h/

Concept `algorithm-7h`, type algorithm.

# Algorithm 7H (Graph generator for specified degrees)

Given d1 >= ... >= dn, builds a graph on {1..n} with those degrees, or stops if the sequence is not graphical, by repeatedly joining the last vertex to the highest-degree vertices; column counts of the degree tableau let each edge be chosen in constant time.

- **Record**: `algorithm-7h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7h.toml))
- **Type**: algorithm
- **Aliases**: Algorithm H (Section 7), Havel's algorithm, Havel-Hakimi construction

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 30 (draft pagination); observed): Input d1 \>= ... \>= dn \>= d_{n+1} = 0. Output: edges giving vertex k exactly dk neighbours, or unsuccessful termination exactly when the sequence is not graphical (Corollary H). Auxiliary array c1 ... c_{d1}.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.30

### How it works

- **method** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 30 (draft pagination); observed): H1 builds the column counts c_j; H2 takes n = c1 as the last vertex with positive degree, succeeding if none remain and failing if d1 \>= n; H3-H4 run j from dn down to 1, each time taking the bottom row k of the current top-degree block, creating k -- n, lowering dk and the block's column count, and moving to the next block when the current one is exhausted.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.30

### Cost and measurements

- **cost** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 31 (draft pagination); observed): Time roughly proportional to the number of edges, up to order n^2 (p.31).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.31
- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 30 (draft pagination); observed): Implemented from steps H1-H4: reproduces the printed edges for 55544322 and agrees with the Erdos-Gallai test on all 33,089 sequences with n \<= 9; one guard was needed when the block pointer reaches a row of degree 0 (no edge depends on it).
  Evidence: [`research/inventory/pf0a-concepts/data/alg-h-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/alg-h-run.txt); reading of H1-H4 from the p.30 render

## Where it is treated

| How | Section |
|---|---|
| defined | `pf0a:7:alg-H` (no unit record yet) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7/) |
| occurs | `pf0a:7:ex-103` (no unit record yet) |
| occurs | `pf0a:7:ex-104` (no unit record yet) |
| defines (unit record) | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Graphical degree sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graphical-degree-sequence/) | (observed) | pf0a:7 p.30 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| → attributed-to | `person:vaclav-havel-mathematician` (no concept record yet) | (observed) | pf0a:7 p.29 cites V. Havel, Casopis pro Pestovani Matematiky 80 (1955) ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← proved by | [Corollary 7H (Algorithm H succeeds on every graphical sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7h/) | (observed) | pf0a:7 pp.30-31 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [pf0a-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf0a-concepts/) | `research/inventory/pf0a-concepts/` | 5 observation, 1 handoff | 3 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C07`](https://zbmath.org/classification/?q=cc%3A05C07) Vertex degrees | broader external class | (observed) | code and label 'Vertex degrees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.29, p.30: builds a graph with a prescribed degree sequence or reports that the sequence is not graphical (Havel's method); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.30, p.31: a graph-generating algorithm (steps H1-H4) whose running time is about proportional to the number of edges generated; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q18207665`](https://www.wikidata.org/wiki/Q18207665) | close match | (provisional) | Wikidata item 'Havel–Hakimi algorithm' (algorithm in graph theory), enwiki sitelink en:Havel–Hakimi_algorithm, fetched from Special:EntityData rev 2387189702 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record names Havel's method and the Havel-Hakimi construction; Knuth's version adds the tableau bookkeeping |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Havel–Hakimi_algorithm`](https://en.wikipedia.org/wiki/Havel–Hakimi_algorithm) | close match | (provisional) | enwiki sitelink of Wikidata Q18207665 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record names Havel's method and the Havel-Hakimi construction; Knuth's version adds the tableau bookkeeping |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
