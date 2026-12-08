# Theorem 7.2.1.3K (Kruskal-Katona theorem)

> Among families of N t-combinations, the first N in lexicographic order have the smallest shadow, of size kappa_t N, and the largest upper shadow (pf3a p.18); Knuth credits J. B. Kruskal (1963) and G. Katona (1968), with an earlier incomplete statement by M. P. Schutzenberger (1959) (p.19), and deriv

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-2-1-3k/

Concept `theorem-7-2-1-3k`, type theorem.

# Theorem 7.2.1.3K (Kruskal-Katona theorem)

Among families of N t-combinations, the first N in lexicographic order have the smallest shadow, of size kappa_t N, and the largest upper shadow (pf3a p.18); Knuth credits J. B. Kruskal (1963) and G. Katona (1968), with an earlier incomplete statement by M. P. Schutzenberger (1959) (p.19), and derives it from Theorem 7.2.1.3W.

- **Record**: `theorem-7-2-1-3k` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-1-3k.toml))
- **Type**: theorem
- **Aliases**: Kruskal-Katona theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f3:7.2.1.3:thm-K` (no unit record yet) |
| defined | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f3/7.2.1.3/) |
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf3a/7.2.1.3/) |
| defined | `v4a:7.2.1.3:thm-K` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Shadow (and upper shadow) of a set of combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/shadow/) | (observed) | pf3a pp.18-19 |
| → specialises | [Theorem 7.2.1.3W (Wang-Wang theorem on the discrete torus)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-2-1-3w/) | (observed) | pf3a p.20: K is a corollary of the Wang-Wang theorem |
| ← generalised by | [Theorem 7.2.1.3M (Macaulay's theorem for multicombinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-2-1-3m/) | (provisional) | pf3a p.19 presents M as K's counterpart for multicombinations; strict generalisation not stated in these words |
| ← generalised by | [Theorem 7.2.1.3W (Wang-Wang theorem on the discrete torus)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-2-1-3w/) | (observed) | pf3a p.20 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4a.textxt:82`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4a-textxt-82) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/) | p. 738, line 3 of answer 71 | wording | The graph in answer 71 is named as the one defined in Theorem K. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikidata/) | [`Q3527102`](https://www.wikidata.org/wiki/Q3527102) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); item labelled 'Kruskal-Katona theorem' (en dash), on face numbers of simplicial complexes |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikipedia/) | [`en:Kruskal–Katona_theorem`](https://en.wikipedia.org/wiki/Kruskal–Katona_theorem) | exact match | (observed) | enwiki sitelink of the Wikidata item (Wikidata SPARQL, [`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); same theorem |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`05D05`](https://zbmath.org/classification/?q=cc%3A05D05) Extremal set theory | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Extremal set theory' covers it, broadMatch confirmed |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/oeis/) | [`A123572`](https://oeis.org/A123572) | related | (observed) | oeis.org A123572 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); Kruskal-Macaulay function K_3, which the theorem shows is the minimum shadow size (data equal Table 3, pf3a p.21) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003626` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatoric problems' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): an extremal combinatorial problem; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
