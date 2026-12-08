# Algorithm 7.2.1.6F (Spanning and near trees of series-parallel graphs, answer 99)

> Answer to exercise 99: a revolving-door Gray code for all spanning trees (or near trees) of a series-parallel graph, using focus pointers over the uneasy branch nodes and changing designated children cyclically.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/algorithm-7-2-1-6f/

Concept `algorithm-7-2-1-6f`, type algorithm.

# Algorithm 7.2.1.6F (Spanning and near trees of series-parallel graphs, answer 99)

Answer to exercise 99: a revolving-door Gray code for all spanning trees (or near trees) of a series-parallel graph, using focus pointers over the uneasy branch nodes and changing designated children cyclically.

- **Record**: `algorithm-7-2-1-6f` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6f.toml))
- **Type**: algorithm
- **Aliases**: Algorithm F (7.2.1.6, answer 99)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/7.2.1.6/exercises/), p. 68 (draft pagination); observed): Branch nodes numbered 1..m in preorder; leaves are passive; each step selects an active uneasy node p through focus pointers f, advances its designated child to the right sibling cyclically, then propagates new v values down the old and new designated paths, so exactly one leaf leaves and one enters the config.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz) p.68; answer 99 p.68
- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/7.2.1.6/), p. 27 (draft pagination); observed): Combined with Algorithm S's reductions (parallel edges and degree-2 vertices become superedges, degree-1 vertices forced) it yields Algorithm S', visiting all N spanning trees in O(m + n + N) steps and about 18-19 mems per tree on dense examples (exercise 100 asks for the implementation).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz) p.27; pp.27-29; exercise 100 p.41
- **invariant** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/7.2.1.6/exercises/), p. 68 (draft pagination); observed): Focus pointers follow the rule f_p = p except for a passive uneasy node whose nearest uneasy node to the right is active, which points to the nearest active uneasy node on its left (as in Section 7.2.1.1's loopless Gray codes).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz) p.68; answer 99 p.68

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-F` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-F` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Spanning trees of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/spanning-tree/) | (observed) | pf4a exercise 99 p.42 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz)) |
| → requires | [Series-parallel graphs and their decomposition trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/series-parallel-graph/) | (observed) | pf4a exercise 99 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz)) |
| → implements | [Focus pointers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/focus-pointers/) | (observed) | pf4a p.27 and answer 99 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f4.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f4-textxt-54) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f4/) | p. 98, line 3 {(not line 2)} of step F4 in answer 99 | algorithm | Answer 99, step F4: the assignment to v_q uses k, dropping the xor with 1; the line is 3, not 2. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10010917` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikidata/) | [`Q831672`](https://www.wikidata.org/wiki/Q831672) | related | (observed) | Wikidata item 'spanning tree' (subgraph of an undirected graph G that is a tree which includes all of the vertices of G), enwiki sitelink en:Spanning_tree, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: a Gray code for all spanning trees of a series-parallel graph; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'spanning tree' (subgraph of an undirected graph G that is a tree which includes all of the vertices of G), enwiki sitelink Spanning tree, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikipedia/) | [`en:Spanning_tree`](https://en.wikipedia.org/wiki/Spanning_tree) | related | (observed) | enwiki sitelink of Wikidata Q831672 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: a Gray code for all spanning trees of a series-parallel graph; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Spanning tree' is an article, not a redirect, with wikibase_item=Q831672 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
