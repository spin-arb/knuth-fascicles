# Algorithm 7.2.2.4F (Long paths by flipping)

> Grows long simple paths by reversing ('flipping') subpaths, a method the text traces to Euler.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/algorithm-7-2-2-4f/

Concept `algorithm-7-2-2-4f`, type algorithm.

# Algorithm 7.2.2.4F (Long paths by flipping)

Grows long simple paths by reversing ('flipping') subpaths, a method the text traces to Euler.

- **Record**: `algorithm-7-2-2-4f` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4f.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-F` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/hamiltonian-cycle-problem/) | (provisional) | pf8a:7.2.2.4 p.10 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc8a-ps-gz)) |
| → attributed-to | `person:leonhard-euler` (no concept record yet) | (observed) | pf8a:7.2.2.4 p.9 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc8a-ps-gz)) subsection 'Path flipping'; programs.html entry HAM-EULER ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-programs-html)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/msc2020/) | [`05C38`](https://zbmath.org/classification/?q=cc%3A05C38) Paths and cycles | broader external class | (provisional) | code and label 'Paths and cycles' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: grows long simple paths by flipping subpaths (pf8a 7.2.2.4 p.9) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | related | (provisional) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: used toward Hamiltonian paths and cycles (pf8a p.10) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003640` | broader external class | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Paths and connectivity problems' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: a path problem |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/wikidata/) | [`Q273037`](https://www.wikidata.org/wiki/Q273037) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Hamiltonian path' is about Q273037 ('Hamiltonian path') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: the paths it tries to reach |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
