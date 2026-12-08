# Cycle cover

> A set of disjoint cycles covering every vertex; a Hamiltonian cycle is a cycle cover with one cycle.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/cycle-cover/

Concept `cycle-cover`, type mathematical-object.

# Cycle cover

A set of disjoint cycles covering every vertex; a Hamiltonian cycle is a cycle cover with one cycle.

- **Record**: `cycle-cover` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/cycle-cover.toml))
- **Type**: mathematical-object

## Where it is treated

| How | Section |
|---|---|
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/hamiltonian-cycle-problem/) | (provisional) | pf8a:7.2.2.4 p.38 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc8a-ps-gz)) Fig. 127 |
| ← implemented by | [Algorithm 7.2.2.4C (CEGAR cuts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/algorithm-7-2-2-4c/) | (observed) | pf8a ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc8a-ps-gz), sha256 edf5e819…) p.37 (the solver is asked only for a cycle cover), p.40 step C2 (clauses specifying a cycle cover), Fig. 127 p.38; second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [facetless-placements-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/verify/facetless-placements-second-reader/) | `research/verify/facetless-placements-second-reader/` | 3 observation | 4 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/msc2020/) | [`05C70`](https://zbmath.org/classification/?q=cc%3A05C70) Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.) | broader external class | (provisional) | code and label 'Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a spanning set of disjoint cycles is a covering by cycles; pf8a 7.2.2.4 p.37 defines it in the CEGAR encoding |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/msc2020/) | [`05C38`](https://zbmath.org/classification/?q=cc%3A05C38) Paths and cycles | related | (provisional) | code and label 'Paths and cycles' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: made of cycles |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/wikidata/) | [`Q17090992`](https://www.wikidata.org/wiki/Q17090992) | broader external class | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Vertex cycle cover' is about Q17090992 ('vertex cycle cover') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: Wikidata label 'vertex cycle cover', description 'problem of finding a set of cycles that contain all vertices'; the same object as pf8a p.37's 'cycle cover'; Q5198154 'Cycle cover' is a disambiguation page and is not used; match corrected exactMatch -> broadMatch 2026-12-07 by a second reading ([`research/verify/facetless-placements-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/data/verdicts.tsv)): the item is typed as a computational problem (P31 Q3435924) and its enwiki article defines a cover by cycles that may share vertices, naming the vertex-disjoint cover as a special case, while pf8a p.37 defines a cycle cover as cycles in which every vertex appears exactly once, so the item is broader |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/wikipedia/) | `en:Vertex cycle cover` | broader external class | (provisional) | article title confirmed as the enwiki sitelink of Q17090992 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q17090992; match corrected exactMatch -> broadMatch 2026-12-07 by a second reading ([`research/verify/facetless-placements-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/data/verdicts.tsv)): the article's lead (revision 1336677582) defines a vertex cycle cover without disjointness and names the disjoint case separately; pf8a p.37's cycle cover is the disjoint case |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
