# Moody-Hollis bitwise maximal-clique algorithm

> Moody and Hollis's bitwise method listing every maximal clique of a small graph from the rows of its reflexive adjacency matrix.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/moody-hollis-maximal-cliques/

Concept `moody-hollis-maximal-cliques`, type algorithm.

# Moody-Hollis bitwise maximal-clique algorithm

Moody and Hollis's bitwise method listing every maximal clique of a small graph from the rows of its reflexive adjacency matrix.

- **Record**: `moody-hollis-maximal-cliques` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/moody-hollis-maximal-cliques.toml))
- **Type**: algorithm
- **Aliases**: Algorithm M (7.1.3 answer 132), maximal cliques by bit vectors

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/bitwise-boolean-operations/) | (observed) | pf1a exercise 132 p.62 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`05C69`](https://zbmath.org/classification/?q=cc%3A05C69) | related | (provisional) | code and label 'Vertex subsets with special properties (dominating sets, independent sets, cliques, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10010917` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/wikidata/) | [`Q1196873`](https://www.wikidata.org/wiki/Q1196873) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Clique problem' is about Q1196873 ('clique problem') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/wikipedia/) | [`en:Clique_problem`](https://en.wikipedia.org/wiki/Clique_problem) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
