# Median graphs

> Graphs in which any three vertices have exactly one vertex on shortest paths between each pair; they are exactly the graphs of finite median algebras, their vertices carry unique bit-vector labels (Hamming distance = graph distance), and they are the retracts of hypercubes.

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/median-graph/

Concept `median-graph`, type mathematical-object.

# Median graphs

Graphs in which any three vertices have exactly one vertex on shortest paths between each pair; they are exactly the graphs of finite median algebras, their vertices carry unique bit-vector labels (Hamming distance = graph distance), and they are the retracts of hypercubes.

- **Record**: `median-graph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/median-graph.toml))
- **Type**: mathematical-object
- **Aliases**: median labels, partial cube, hypercube retract, convex set in a median graph

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 20 (draft pagination); observed): From a median algebra: u - v iff u != v and \<xuv\> is u or v for all x (61), i.e. \[u..v\] = {u, v}. From a graph: \[u..v\] is the set of points on shortest u-v paths; a finite graph is a median graph if \[x..y\], \[x..z\], \[y..z\] meet in exactly one vertex, taken as \<xyz\> (exercise 75 shows the axioms hold).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz) p.20-21

### How it works

- **construction** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 21 (draft pagination); observed): Labels: project each vertex onto every edge interval and write 0 or 1 according to the nearer end, normalised so a chosen vertex is 0..0; identical columns are merged. In the eight-vertex tree of (63) (edges ac, bc, cd, de, ef, eg, dh) l(b) = 1100000 and the bitwise median of l(b), l(g), l(h) is l(d); adding edge g-h makes columns eg and dh equivalent and gh equivalent to de, giving six-bit labels.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz) p.21-22

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 23 (draft pagination); observed): Edges u-x and v-y of a 4-cycle u-x-v-y-u give the same label coordinate; two edges give equivalent projections iff a chain of such 4-cycle equivalences joins them (exercise 77). The label length is the number of classes, labels are unique once the zero vertex is fixed, the weight of l(v) is the distance from that vertex, and graph distance is Hamming distance.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz) p.23-25
- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 24 (draft pagination); observed): Every set of t-bit median labels is a retract of the t-cube (Theorem F) and every hypercube retract is a median graph (exercise 94); retracts are isometric subgraphs (exercise 93; Hell 1974). A median graph on n vertices has O(n log n) edges (exercise 79).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz) p.24-28

### Examples

- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 20 (draft pagination); observed): Free trees, n1 x ... x nm hyperrectangles and Cartesian products of median graphs are median graphs; Fig. 7 shows three intervals in the 4x4x4 cube with x = (0,2,1), y = (3,3,3), z = (2,0,0) meeting only in \<xyz\> = (2,2,1).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz) p.20-21
- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/), p. 20 (draft pagination); provisional): Recomputed: the labels of (63), the hull and median examples, Fig. 7's median and the interval/shortest-path equivalence on the 4x4x4 cube.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: (63), <bgh>, the hull example and Fig. 7 reproduced from renders of pp.20-23; Theorem G checked on all 4096 cube pairs ([`research/verify/pf0b-readbacks-second-reader/data/median-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-readbacks-second-reader/data/median-output.txt))

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/works/v4f0/7.1.1/) |
| defined | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/concepts/median-algebra/) | (observed) | pf0b p.20 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |
| → requires | [Theorem G (median algebras are connected median graphs)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-1g/) | (observed) | pf0b p.20 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |
| ← solved by | [Algorithm H (Median labels)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-1h/) | (observed) | pf0b p.23 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Theorem C (convex hulls in a median graph)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-1c/) | (observed) | pf0b p.22 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Theorem F (median labels are retracts by comparator-inverter networks)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-1f/) | (observed) | pf0b p.27 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |
| ← proved by | [Theorem G (median algebras are connected median graphs)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-1g/) | (observed) | pf0b p.20 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:274`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-274) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 548, lines 16{18 of answer 77 | answer | Lines 16-18 of answer 77 are replaced by a corrected rank argument for the vertex x = <svw>. | (observed) |
| [`err4f0.textxt:64`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-64) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 168, line 1 of answer 81 | math | Subgraph becomes induced subgraph in answer 81. | (observed) |
| [`err4f0.textxt:65`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-65) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 169, replacement for answer 83 | answer | Answer 83 is replaced by a new construction of an optimum recursive function that is self-dual and monotone, so Theorem P applies to median graphs. | (observed) |
| [`err4f0.textxt:43`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-43) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 90, line 1 of exercise 79 | math | The subgraph in the definition becomes an induced subgraph. | (observed) |
| [`err4f0.textxt:44`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-44) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 90, line 6 of exercise 80 | math | The requested subgraph becomes an induced subgraph. | (observed) |
| [`err4f0.textxt:45`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-45) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 91, the rating of exercise 83 | exercise | Difficulty rating of exercise 83 raised from 28 to 38. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [pf0b-readbacks-second-reader](https://spin-arb.github.io/knuth-fascicles/research/verify/pf0b-readbacks-second-reader/) | `research/verify/pf0b-readbacks-second-reader/` | 4 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`05C75`](https://zbmath.org/classification/?q=cc%3A05C75) Structural characterization of families of graphs | related | (observed) | code and label 'Structural characterization of families of graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Structural characterization of families of graphs' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`05C12`](https://zbmath.org/classification/?q=cc%3A05C12) Distance in graphs | related | (observed) | code and label 'Distance in graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Distance in graphs' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`08A62`](https://zbmath.org/classification/?q=cc%3A08A62) Finitary algebras | related | (observed) | code and label 'Finitary algebras' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Finitary algebras' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q3115592`](https://www.wikidata.org/wiki/Q3115592) | exact match | (observed) | Wikidata item 'median graph' (graph with a unique median for each three vertices), enwiki sitelink en:Median_graph, fetched from Special:EntityData rev 2541737359 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the item is median graphs; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q3115592 label 'median graph' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.44, pf0b p.65 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Median_graph`](https://en.wikipedia.org/wiki/Median_graph) | exact match | (observed) | enwiki sitelink of Wikidata Q3115592 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the item is median graphs; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Median_graph re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.44, pf0b p.65 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q7140363`](https://www.wikidata.org/wiki/Q7140363) | broader external class | (provisional) | Wikidata item 'partial cube' (graph isometric to a subgraph of a hypercube), enwiki sitelink en:Partial_cube, fetched from Special:EntityData rev 2407070449 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: median graphs are partial cubes; the record names partial cubes; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q7140363 label 'partial cube' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.44, pf0b p.65 (data/probe.txt); match corrected from relatedMatch to broadMatch: every median graph is a partial cube but not conversely: pf0b exercise 76 (p.44) treats median graphs as partial cubes (margin 'partial cube'), and answer 80(b) (p.65) shows the cycle C2m is a partial cube whose vertices lack a median for m > 2; so the item is a superclass the record names, and broadMatch holds where relatedMatch was written; one reader for the correction, so still provisional; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Partial_cube`](https://en.wikipedia.org/wiki/Partial_cube) | broader external class | (provisional) | enwiki sitelink of Wikidata Q7140363 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: median graphs are partial cubes; the record names partial cubes; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Partial_cube re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.44, pf0b p.65 (data/probe.txt); match corrected from relatedMatch to broadMatch: every median graph is a partial cube but not conversely: pf0b exercise 76 (p.44) treats median graphs as partial cubes (margin 'partial cube'), and answer 80(b) (p.65) shows the cycle C2m is a partial cube whose vertices lack a median for m > 2; so the item is a superclass the record names, and broadMatch holds where relatedMatch was written; one reader for the correction, so still provisional; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
