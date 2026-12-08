# Augmenting paths

> Given a matching M', an augmenting path joins two vertices left free by M' and alternates between edges outside and inside M'; exchanging its edges gives a matching with one more edge. Berge's observation: the union of two matchings breaks into isolated points, even cycles and alternating paths, so 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/augmenting-path/

Concept `augmenting-path`, type technique.

# Augmenting paths

Given a matching M', an augmenting path joins two vertices left free by M' and alternates between edges outside and inside M'; exchanging its edges gives a matching with one more edge. Berge's observation: the union of two matchings breaks into isolated points, even cycles and alternating paths, so if a maximum matching has s edges and M' has s' there are at least s - s' vertex-disjoint augmenting paths; hence M' is maximum exactly when none exists. Hopcroft and Karp work with shortest augmenting paths (SAPs), all found at once as the top-to-bottom paths of a layered dag built breadth-first from the free girls.

- **Record**: `augmenting-path` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/augmenting-path.toml))
- **Type**: technique
- **Aliases**: alternating path (augmenting), SAP (shortest augmenting path), Berge's lemma

## Where it is treated

| How | Section |
|---|---|
| defined | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf14a/7.5.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/bipartite-matching/) | (observed) | pf14a:7.5.1 p.1 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc14a-ps-gz)) |
| → attributed-to | `person:claude-berge` (no concept record yet) | (observed) | pf14a:7.5.1 p.1 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc14a-ps-gz)): Berge, PNAS 43 (1957) |
| ← implemented by | [Algorithm 7.5.1H (Maximum bipartite matching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-5-1h/) | (observed) | pf14a:7.5.1 p.2 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc14a-ps-gz))-5 |
| ← required by | [Theorem 7.5.1H (shortest augmenting paths are good augmenters)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/theorem-7-5-1h/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc14a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q552367`](https://www.wikidata.org/wiki/Q552367) | related | (observed) | Wikidata Q552367 rev 2454571347 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'Berge's lemma', description 'theorem in graph theory'; Berge's lemma is the theorem that a matching is maximum iff it has no augmenting path; the item is the theorem, this record the technique |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | [`en:Berge's_theorem`](https://en.wikipedia.org/wiki/Berge's_theorem) | related | (observed) | enwiki sitelink of Wikidata Q552367 (rev 2454571347), title resolved by the Wikipedia API on 2026-12-04 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`05C70`](https://zbmath.org/classification/?q=cc%3A05C70) Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.) | broader external class | (observed) | code and label 'Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.1: alternating paths that enlarge a matching (Berge); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
