# Preprocessing exact cover options (blocking and forcing)

> Reduce an exact cover problem before searching, by deleting options that block a primary item and items forced by a primary item (Knuth's instance of kernelization), keeping the solution count.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/option-preprocessing/

Concept `option-preprocessing`, type technique.

# Preprocessing exact cover options (blocking and forcing)

Reduce an exact cover problem before searching, by deleting options that block a primary item and items forced by a primary item (Knuth's instance of kernelization), keeping the solution count.

- **Record**: `option-preprocessing` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/option-preprocessing.toml))
- **Type**: technique
- **Aliases**: kernelization (of exact cover problems), blocking, forcing, preprocessing the options

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 pp.44-47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc5c-ps-gz)) |
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.44-47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1P (preprocessing for exact covering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/algorithm-7-2-2-1p/) | (observed) | pf5c:7.2.2.1 pp.44-46 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`68Q27`](https://zbmath.org/classification/?q=cc%3A68Q27) | broader external class | (provisional) | code and label 'Parameterized complexity, tractability and kernelization' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/wikidata/) | [`Q1759539`](https://www.wikidata.org/wiki/Q1759539) | broader external class | (observed) | Wikidata Q1759539 rev 2573981617 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'kernelization', description 'technique for designing efficient algorithms that achieve their efficiency by a preprocessing stage...'; Knuth names the paradigm kernelization (p.44) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/wikipedia/) | [`en:Kernelization`](https://en.wikipedia.org/wiki/Kernelization) | broader external class | (observed) | enwiki sitelink 'Kernelization' of Wikidata Q1759539 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
