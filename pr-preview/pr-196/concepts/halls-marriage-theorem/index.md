# Marriage theorem (Hall)

> A perfect matching exists exactly when no k boys together have fewer than k potential mates. Pre-fascicle 14a has not yet written it up: a placeholder paragraph (p.6) says it will be mentioned and that other sections cite it as Theorem 7.5.1H, with the corollaries Theorem 7.5.1E (every regular bipar

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/halls-marriage-theorem/

Concept `halls-marriage-theorem`, type theorem.

# Marriage theorem (Hall)

A perfect matching exists exactly when no k boys together have fewer than k potential mates. Pre-fascicle 14a has not yet written it up: a placeholder paragraph (p.6) says it will be mentioned and that other sections cite it as Theorem 7.5.1H, with the corollaries Theorem 7.5.1E (every regular bipartite graph has a perfect matching) and Theorem 7.5.1L (every m x n Latin rectangle with m < n completes to an n x n Latin square). The name Hall is from the external authorities; the draft says 'marriage theorem'. See the label clash noted on theorem-7-5-1h.

- **Record**: `halls-marriage-theorem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/halls-marriage-theorem.toml))
- **Type**: theorem
- **Aliases**: Hall's marriage theorem, Hall's theorem, Theorem 7.5.1H (as cited elsewhere)

## Where it is treated

| How | Section |
|---|---|
| occurs | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf14a/7.5.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/bipartite-matching/) | (observed) | pf14a:7.5.1 p.6 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc14a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#all4a-pre-ps-gz-50) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4a/) | p. 35, lines 15{17 | cross-ref | A forward reference about vertex covers is expanded: Sections 7.5.1 and 7.5.5 will show that minimum vertex covers are easy in bipartite graphs and in hypergraphs dual to graphs. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q536640`](https://www.wikidata.org/wiki/Q536640) | exact match | (observed) | Wikidata Q536640 rev 2396181860 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'Hall's marriage theorem', description 'theorem that a finite bipartite graph has a perfect matching iff any subset of vertices from one group has a neighbourhood of equal or greater size' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Hall's_marriage_theorem`](https://en.wikipedia.org/wiki/Hall's_marriage_theorem) | exact match | (observed) | enwiki sitelink of Wikidata Q536640 (rev 2396181860), title resolved by the Wikipedia API on 2026-12-04 |
| [MathWorld](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/mathworld/) | `HallsTheorem` | close match | (observed) | https://mathworld.wolfram.com/HallsTheorem.html read 2026-12-04 (page description): stated for systems of distinct representatives, an equivalent formulation |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`05D15`](https://zbmath.org/classification/?q=cc%3A05D15) Transversal (matching) theory | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05D15 Transversal (matching) theory |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`05C70`](https://zbmath.org/classification/?q=cc%3A05C70) Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.) | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C70 Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
