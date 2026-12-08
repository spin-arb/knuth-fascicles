# Algorithm H (Median labels)

> Computes the 4-cycle equivalence classes of edges and the bit labels of all vertices of a median graph from a source vertex, by a recursive subroutine that peels off, for each edge r-s, the boundary of the s side with a breadth-first search and a union-find on edges.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-1-1h/

Concept `algorithm-7-1-1h`, type algorithm.

# Algorithm H (Median labels)

Computes the 4-cycle equivalence classes of edges and the bit labels of all vertices of a median graph from a source vertex, by a recursive subroutine that peels off, for each edge r-s, the boundary of the s side with a breadth-first search and a union-find on edges.

- **Record**: `algorithm-7-1-1h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-1h.toml))
- **Type**: algorithm
- **Aliases**: Jha-Slutzki labelling, Hagauer-Imrich-Klavzar median graph recognition core

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/7.1.1/), p. 23 (draft pagination); observed): Input: a median graph G and source a. Output: the edge classes induced by 4-cycles and labels l(v) of t bits (t = number of classes) with l(a) = 0..0.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc0b-ps-gz) p.23

### How it works

- **method** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/7.1.1/), p. 23 (draft pagination); observed): H1: order vertices by distance from a; each neighbour is early (closer to a) or late; early neighbours first in every adjacency list; each edge in its own class (union-find). H2: call Subroutine I on a, which records a master list of edges rj - sj, one per vertex other than a. H3: number the classes 1..t, set l(a) = 0..0 and for j = 1..n-1 let l(sj) be l(rj) with bit k set, k the class of rj - sj.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc0b-ps-gz) p.23
- **method** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/7.1.1/), p. 24 (draft pagination); observed): Subroutine I(r): for each remaining neighbour s of r, record r - s, then breadth-first search from s over vertices of rank 1 (marked with s): for each such v its unique early neighbour u not marked s is its mate; merge u - v with r - s and delete that edge; an early neighbour u of v of rank 1 makes u - v equivalent to MATE(u) - MATE(v); a late neighbour u is marked rank 2 and joins the search with rank 1 unless it has only one early neighbour or its other early neighbour w is marked s with rank 2. Then recurse on s, whose side is now cut off.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc0b-ps-gz) p.24

### Cost and measurements

- **cost** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/7.1.1/), p. 24 (draft pagination); observed): Each vertex is met at most lg n times in step I4 (exercise 78) and a median graph has O(n log n) edges (exercise 79), so the running time is O(n (log n)^2) apart from setting bits in H3.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc0b-ps-gz) p.24

### Examples

- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/7.1.1/), p. 24 (draft pagination); observed): Table 2: run from a = w on the 12 monotone self-dual functions of w, x, y, z, it lists 11 edges and 7-bit labels; the labels are bits 2-8 of each function's truth table, and the degree of a vertex is its number of prime implicants (exercises 70, 84).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc0b-ps-gz) p.24-25
- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/7.1.1/), p. 24 (draft pagination); provisional): Readback: implemented step by step as printed (including I8's second-early-neighbour rule); on the tree (63), the tree plus g-h, the 4x4x4 cube, a 3x5 grid, Table 2's graph and 60 random reduced median sets from random 2CNFs, its labels equal the projection labels up to column order and label weight equals distance in every case; on Table 2's graph it reproduces the printed labels up to column order.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: own literal implementation agrees with distance-projection labels on the same graph families and 200 random reduced 2CNF median sets, and gives Table 2's labels up to column order ([`research/verify/pf0b-readbacks-second-reader/data/median-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-readbacks-second-reader/data/median-output.txt))

### History

- **history** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/7.1.1/), p. 23 (draft pagination); observed): P. K. Jha and G. Slutzki, Ars Combin. 34 (1992); improved by J. Hagauer, W. Imrich and S. Klavzar, Theor. Comp. Sci. 215 (1999).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc0b-ps-gz) p.23

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f0/7.1.1/) |
| defined | `v4a:7.1.1:alg-H` (no unit record yet) |
| defines (unit record) | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Median graphs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/median-graph/) | (observed) | pf0b p.23 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc0b-ps-gz)) |
| → requires | [Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/union-find/) | (observed) | pf0b p.23 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [pf0b-readbacks-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/verify/pf0b-readbacks-second-reader/) | `research/verify/pf0b-readbacks-second-reader/` | 4 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Graph algorithms (graph-theoretic aspects)' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`05C75`](https://zbmath.org/classification/?q=cc%3A05C75) Structural characterization of families of graphs | related | (observed) | code and label 'Structural characterization of families of graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Structural characterization of families of graphs' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q3115592`](https://www.wikidata.org/wiki/Q3115592) | related | (observed) | Wikidata item 'median graph' (graph with a unique median for each three vertices), enwiki sitelink en:Median_graph, fetched from Special:EntityData rev 2541737359 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: labels the vertices of a median graph; the item is the graph class, not the algorithm; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q3115592 label 'median graph' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.22 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Median_graph`](https://en.wikipedia.org/wiki/Median_graph) | related | (observed) | enwiki sitelink of Wikidata Q3115592 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: labels the vertices of a median graph; the item is the graph class, not the algorithm; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Median_graph re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.22 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
