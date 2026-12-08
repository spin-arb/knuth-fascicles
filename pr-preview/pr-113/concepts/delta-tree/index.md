# Delta tree

> Knuth's tree of rotor-offset sequences used to enumerate feasible Enigma settings.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-113/concepts/delta-tree/

Concept `delta-tree`, type data-structure.

# Delta tree

Knuth's tree of rotor-offset sequences used to enumerate feasible Enigma settings.

- **Record**: `delta-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/delta-tree.toml))
- **Type**: data-structure

## Where it is treated

| How | Section |
|---|---|
| defined | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-113/works/pf9b/7.2.2.8/) |
| occurs | `pf9b:7.2.2.8:ex-14` (no unit record yet) |
| occurs | `pf9b:7.2.2.8:ex-15` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-113/concepts/enigma-machine/) | (observed) | pf9b:7.2.2.8 p.5 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-113/sources/#src-fasc9b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-113/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-113/classifications/msc2020/) | [`94A60`](https://zbmath.org/classification/?q=cc%3A94A60) Cryptography | broader external class | (provisional) | code and label 'Cryptography' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: used to enumerate feasible Enigma settings (pf9b 7.2.2.8 p.5) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-113/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (provisional) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a tree data structure |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-113/classifications/acm-ccs-2012/) | `10002978.10002979` | broader external class | (provisional) | concept 'Security and privacy → Cryptography' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: cryptanalysis of Enigma |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-113/classifications/wikidata/) | [`Q150758`](https://www.wikidata.org/wiki/Q150758) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Enigma machine' is about Q150758 ('Enigma') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: Enigma, the machine whose settings it enumerates |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-113/classifications/wikipedia/) | `en:Enigma machine` | related | (provisional) | article title confirmed as the enwiki sitelink of Q150758 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q150758 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
