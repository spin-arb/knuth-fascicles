# Dancing cells

> Knuth's sparse-set replacement for dancing links in exact-cover solvers.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/dancing-cells/

Concept `dancing-cells`, type technique.

# Dancing cells

Knuth's sparse-set replacement for dancing links in exact-cover solvers.

- **Record**: `dancing-cells` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dancing-cells.toml))
- **Type**: technique

## Where it is treated

No locations recorded yet.

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/sparse-set/) | (observed) | programs.html entry SSXCC0 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-programs-html)) |
| → variant-of | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/dancing-links/) | (provisional) | programs.html entry SSXCC0 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-programs-html)) ('instead of dancing links'); relation type is our judgement |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f7.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/errata/#err4f7-textxt-42) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/works/v4f7/) | p. 63, near the top | cross-ref | Adds exercise 315 to a cross-reference near the top of page 63 and adds 'at a dangerous time' to a statement about domains becoming empty. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (provisional) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a data-structure technique (sparse sets in place of dancing links) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | related | (provisional) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: used in exact-cover-with-colours solvers (programs.html SSXCC0) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | broader external class | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: data structures design |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/wikidata/) | [`Q2393251`](https://www.wikidata.org/wiki/Q2393251) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Dancing links' is about Q2393251 ('Dancing Links') ([`research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json)); match strength is a judgement: Dancing Links, the technique it replaces (programs.html SSXCC0) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Exact cover' is about Q388260 ('exact cover') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: exact cover, the problem family its solvers address |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/wikipedia/) | `en:Dancing links` | related | (provisional) | article title confirmed as the enwiki sitelink of Q2393251 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q2393251 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
