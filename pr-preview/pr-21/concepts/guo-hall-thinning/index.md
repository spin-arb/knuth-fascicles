# Guo-Hall thinning automaton

> A two-phase 3x3 cellular automaton (Guo and Hall) that strips black components down to skeletons while preserving their connectivity structure.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/guo-hall-thinning/

Concept `guo-hall-thinning`, type algorithm.

# Guo-Hall thinning automaton

A two-phase 3x3 cellular automaton (Guo and Hall) that strips black components down to skeletons while preserving their connectivity structure.

- **Record**: `guo-hall-thinning` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/guo-hall-thinning.toml))
- **Type**: algorithm
- **Aliases**: thinning, skeletonization (Guo-Hall)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/cellular-automaton-3x3/) | (observed) | pf1a p.41 eq. (159) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`68U10`](https://zbmath.org/classification/?q=cc%3A68U10) | related | (provisional) | code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`68T45`](https://zbmath.org/classification/?q=cc%3A68T45) | related | (provisional) | code and label 'Machine vision and scene understanding' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`54H30`](https://zbmath.org/classification/?q=cc%3A54H30) | related | (provisional) | code and label 'Applications of general topology to computer science (e.g., digital topology, image processing)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/wikidata/) | [`Q786441`](https://www.wikidata.org/wiki/Q786441) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Topological skeleton' is about Q786441 ('topological skeleton') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/wikipedia/) | [`en:Topological_skeleton`](https://en.wikipedia.org/wiki/Topological_skeleton) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
