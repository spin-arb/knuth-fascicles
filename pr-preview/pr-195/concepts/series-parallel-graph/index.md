# Series-parallel graphs and their decomposition trees

> Two-terminal graphs built from single edges by serial and parallel superedges; represented by an alternating serial/parallel tree, their spanning trees and near trees obey simple product rules, so all of them can be listed without contraction or bridge tests (exercise 99 does it as a revolving-door 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/series-parallel-graph/

Concept `series-parallel-graph`, type mathematical-object.

# Series-parallel graphs and their decomposition trees

Two-terminal graphs built from single edges by serial and parallel superedges; represented by an alternating serial/parallel tree, their spanning trees and near trees obey simple product rules, so all of them can be listed without contraction or bridge tests (exercise 99 does it as a revolving-door Gray code).

- **Record**: `series-parallel-graph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/series-parallel-graph.toml))
- **Type**: mathematical-object
- **Aliases**: two-terminal series-parallel graph

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/), p. 25 (draft pagination); observed): Between s and t: a single edge, or k \>= 2 series-parallel graphs joined in series (t_j = s_{j+1}) or in parallel; requiring serial parts not to be serial and parallel parts not to be parallel makes the decomposition essentially unique, so the graph is a tree with no degree-1 nodes whose leaves are edges and whose levels alternate serial and parallel.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.25; eqs. (53)-(54) p.26

### How it works

- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/exercises/), p. 63 (draft pagination); observed): Exercise 66: Schroder trees (binary trees with coloured right links) correspond to series-parallel graphs, apart from an order on the edges.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.63; answer 66 p.63

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/), p. 26 (draft pagination); observed): Spanning tree of a serial superedge = spanning trees of all parts; its near tree = near tree of one part, spanning trees of the rest. Near tree of a parallel superedge = near trees of all parts; its spanning tree = spanning tree of one part, near trees of the rest. (A near tree here has n-2 cycle-free edges not connecting s to t.)
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.26
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/), p. 27 (draft pagination); observed): Node p is easy when v_p = t_p: its configs are the Cartesian product of its children's; an uneasy node's configs are the union of such products over choices of d_p. At most one child of an uneasy node is easy, and children of an easy node are uneasy or leaves.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.27
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/), p. 26 (draft pagination); observed): Propagation: with t_p = \[p serial\], v_p = \[config of p is a spanning tree\] and designated child d_p, each child q of p has v_q = v_p if q = d_p, else t_p; a leaf is in the config iff v = 1. Example (56) yields spanning tree aceg.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.26; eqs. (55)-(56)

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Spanning trees of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/spanning-tree/) | (observed) | pf4a pp.25-27 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Algorithm 7.2.1.6F (Spanning and near trees of series-parallel graphs, answer 99)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7-2-1-6f/) | (observed) | pf4a exercise 99 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err1-2e.ps.gz:466`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err1-2e-ps-gz-466) | v1e2 | p. 583, answer 5 | answer | Answer 5 gives the number of series-parallel networks with n edges as 2cn (MacMahon). | (provisional) |
| [`err4f4.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f4-textxt-54) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f4/) | p. 98, line 3 {(not line 2)} of step F4 in answer 99 | algorithm | Answer 99, step F4: the assignment to v_q uses k, dropping the xor with 1; the line is 3, not 2. | (observed) |
| [`err4f4.textxt:17`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f4-textxt-17) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f4/) | p. 28, replacement for {\eq(54)} | figure | Replaces displayed equation (54), which defines four labelled graphs by picture, with corrected pictures (draft page 26). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`05C75`](https://zbmath.org/classification/?q=cc%3A05C75) Structural characterization of families of graphs | broader external class | (observed) | code and label 'Structural characterization of families of graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`94C15`](https://zbmath.org/classification/?q=cc%3A94C15) Applications of graph theory to circuits and networks | related | (observed) | code and label 'Applications of graph theory to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10010917` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q7454787`](https://www.wikidata.org/wiki/Q7454787) | exact match | (observed) | Wikidata item for the English Wikipedia article 'Series–parallel graph' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'series-parallel graph' (recursively-formed graph with two terminal vertices), enwiki sitelink Series–parallel graph, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | `en:Series–parallel graph` | exact match | (observed) | article title confirmed as a sitelink of Q7454787 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Series–parallel graph' is an article, not a redirect, with wikibase_item=Q7454787 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
