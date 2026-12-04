# Polycubes (and the Soma cube)

> Solids of unit cubes joined face to face; packing them (Soma cube, bricks in boxes) is 3D exact cover with 24 rotations per piece, and the showcase for factoring.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/polycube/

Concept `polycube`, type mathematical-object.

# Polycubes (and the Soma cube)

Solids of unit cubes joined face to face; packing them (Soma cube, bricks in boxes) is 3D exact cover with 24 rotations per piece, and the showcase for factoring.

- **Record**: `polycube` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/polycube.toml))
- **Type**: mathematical-object
- **Aliases**: monocube, dicube, tricube, tetracube, pentacube, Soma cube, Soma pieces

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.18-22 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)) |
| → attributed-to | `person:piet-hein` (no concept record yet) | (observed) | pf5c:7.2.2.1 pp.18-19 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)): Soma, 1933; UK patent 420,349 (1934) |
| ← approached by | [Factoring an exact cover problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/factoring-an-exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.20-22 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)): cuboid packing and Soma cube |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/oeis/) | [`A000162`](https://oeis.org/A000162) | related | (observed) | oeis.org entry JSON fetched 2026-12-04: 'Number of 3-dimensional polyominoes (or polycubes) with n cells', data 1, 1, 2, 8, 29, ...; chiral pairs counted separately, consistent with p.18 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`05B50`](https://zbmath.org/classification/?q=cc%3A05B50) | broader external class | (provisional) | code and label 'Polyominoes' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`52C22`](https://zbmath.org/classification/?q=cc%3A52C22) | related | (provisional) | code and label 'Tilings in n dimensions (aspects of discrete geometry)' verified in the pinned MSC_2020.csv; placement is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/wikidata/) | [`Q1317394`](https://www.wikidata.org/wiki/Q1317394) | exact match | (observed) | Wikidata Q1317394 rev 2563908534 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'polycube', description 'shape made from cubes joined together' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/wikipedia/) | [`en:Polycube`](https://en.wikipedia.org/wiki/Polycube) | exact match | (observed) | enwiki sitelink 'Polycube' of Wikidata Q1317394 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/wikidata/) | [`Q138865`](https://www.wikidata.org/wiki/Q138865) | narrower external class | (observed) | Wikidata Q138865 rev 2505894162 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'Soma cube', description 'mechanical puzzle'; the Soma cube is treated within this record |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/wikipedia/) | [`en:Soma_cube`](https://en.wikipedia.org/wiki/Soma_cube) | narrower external class | (observed) | enwiki sitelink 'Soma cube' of Wikidata Q138865 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
