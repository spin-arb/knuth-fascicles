# Surroundedness tree of a bitmap's components

> The tree of a picture's black (kingwise) and white (rookwise) components, each surrounded by its parent, rooted at the background and computable one row at a time.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/surroundedness-tree/

Concept `surroundedness-tree`, type mathematical-object.

# Surroundedness tree of a bitmap's components

The tree of a picture's black (kingwise) and white (rookwise) components, each surrounded by its parent, rooted at the background and computable one row at a time.

- **Record**: `surroundedness-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/surroundedness-tree.toml))
- **Type**: mathematical-object
- **Aliases**: component hierarchy of an image, connected-component tree

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Rookwise connectivity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/rookwise-connectivity/) | (observed) | pf1a p.41 (white components are rookwise connected) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`68U10`](https://zbmath.org/classification/?q=cc%3A68U10) | related | (provisional) | code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`54H30`](https://zbmath.org/classification/?q=cc%3A54H30) | related | (provisional) | code and label 'Applications of general topology to computer science (e.g., digital topology, image processing)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`68U03`](https://zbmath.org/classification/?q=cc%3A68U03) | related | (provisional) | code and label 'Computational aspects of digital topology' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/wikidata/) | [`Q3136397`](https://www.wikidata.org/wiki/Q3136397) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Connected-component labeling' is about Q3136397 ('connected-component labeling') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/wikipedia/) | [`en:Connected-component_labeling`](https://en.wikipedia.org/wiki/Connected-component_labeling) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
