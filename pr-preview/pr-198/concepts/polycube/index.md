# Polycubes (and the Soma cube)

> Solids of unit cubes joined face to face; packing them (Soma cube, bricks in boxes) is 3D exact cover with 24 rotations per piece, and the showcase for factoring.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/polycube/

Concept `polycube`, type mathematical-object.

# Polycubes (and the Soma cube)

Solids of unit cubes joined face to face; packing them (Soma cube, bricks in boxes) is 3D exact cover with 24 rotations per piece, and the showcase for factoring.

- **Record**: `polycube` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/polycube.toml))
- **Type**: mathematical-object
- **Aliases**: monocube, dicube, tricube, tetracube, pentacube, Soma cube, Soma pieces

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 18 (draft pagination); observed): A polycube is a solid formed by one or more 1 x 1 x 1 cubies joined face to face (monocubes, dicubes, tricubes, tetracubes, pentacubes; not 'n-cubes'). From four cubies on a piece can be chiral (different from its mirror image), and placements use only the 24 rotations (exercise 324).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.18
- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 18 (draft pagination); observed): Soma (Piet Hein, 1933): the seven smallest non-cuboid polycubes, the bent tricube and six tetracubes (ell, tee, skew, L-twist, R-twist, claw), which pack a 3 x 3 x 3 cube; the twists are chiral.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.18

### How it works

- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 19 (draft pagination); observed): Soma as exact cover: 34 items (pieces 1..7 and cubies 000..222) and 688 options (144 for the bent piece).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.19

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 19 (draft pagination); observed): All 11,520 Soma solutions in 407 M-mems; fixing the ell piece's orientation (six placements, 138 options removed) gives the 480 canonical solutions (240 mirror pairs) in 20 M-mems.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.19
- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 22 (draft pagination); observed): After factoring (488 options plus 6 corner options): 11,520 solutions in 108 M-mems; with piece 3 fixed and piece 7 kept off k = 2, 455 options give the 240 essentially distinct solutions in 2 M-mems.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.22

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 19 (draft pagination); observed): Martin Gardner's 1958 Scientific American column made Soma popular; Parker Brothers sold over two million sets; Hein's UK patent 420,349 (1934).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.19

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.18-22 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)) |
| → attributed-to | `person:piet-hein` (no concept record yet) | (observed) | pf5c:7.2.2.1 pp.18-19 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)): Soma, 1933; UK patent 420,349 (1934) |
| ← approached by | [Factoring an exact cover problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/factoring-an-exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.20-22 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)): cuboid packing and Soma cube |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:181`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-181) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 318, in answer 337 | figure | Answer 337: two new rear-view illustrations to clarify the first paragraph. | (observed) |
| [`err4f5.textxt:182`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-182) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 318, line $-6$ of answer 337 | figure | Answer 337, line -6: illustrations made darker (thicker lines). | (observed) |
| [`err4f5.textxt:187`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-187) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 325, line 13 | typo | 'planar places' becomes 'planar pieces'. | (observed) |
| [`err4f5.textxt:196`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-196) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 335, line 4 of answer 383 | wording | Answer 383: specifies the dissection is of a 92x92x92 cube. | (observed) |
| [`err4f5.textxt:81`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-81) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 164, in exercise 337 | wording | Exercise 337: swaps 'right-handed' and 'left-handed' on lines 4-5. | (observed) |
| [`err4f5.textxt:82`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-82) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 165, the illustrations in exercise {341(a)} and 345 | figure | Exercises 341(a) and 345: darker cubies should be much darker in the illustrations (as in the colour draft). | (observed) |
| [`err4f5.textxt:85`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-85) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 172, append new sentence to exercise 387 | new-text | Exercise 387: adds that mirror reflection is not a legal polycube symmetry (L-twist differs from R-twist). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-dancing-links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/concepts-dancing-links/) | `research/inventory/concepts-dancing-links/` | 4 observation, 1 operation, 1 obstruction, 1 conjecture, 1 unknown | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/oeis/) | [`A000162`](https://oeis.org/A000162) | related | (observed) | oeis.org entry JSON fetched 2026-12-04: 'Number of 3-dimensional polyominoes (or polycubes) with n cells', data 1, 1, 2, 8, 29, ...; chiral pairs counted separately, consistent with p.18 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`05B50`](https://zbmath.org/classification/?q=cc%3A05B50) Polyominoes | related | (observed) | code and label 'Polyominoes' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader:) code and label 'Polyominoes' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.18: match corrected from broadMatch to relatedMatch: a polycube is a solid of unit cubes joined face to face, the three-dimensional counterpart of a polyomino (chirality arises at n = 4); polycubes are not polyominoes, so 05B50 is related, not broader; kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label 'Polyominoes' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…, digest checked) p.18: a polycube is a solid of 1x1x1 cubes joined face to face, the three-dimensional counterpart of a polyomino; not a polyomino, so related; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`52C22`](https://zbmath.org/classification/?q=cc%3A52C22) Tilings in \(n\) dimensions (aspects of discrete geometry) | related | (observed) | code and label 'Tilings in \(n\) dimensions (aspects of discrete geometry)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.19: packing the Soma pieces into a 3 x 3 x 3 cube is a 3D tiling; related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q1317394`](https://www.wikidata.org/wiki/Q1317394) | exact match | (observed) | Wikidata Q1317394 rev 2563908534 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'polycube', description 'shape made from cubes joined together' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikipedia/) | [`en:Polycube`](https://en.wikipedia.org/wiki/Polycube) | exact match | (observed) | enwiki sitelink 'Polycube' of Wikidata Q1317394 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q138865`](https://www.wikidata.org/wiki/Q138865) | narrower external class | (observed) | Wikidata Q138865 rev 2505894162 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'Soma cube', description 'mechanical puzzle'; the Soma cube is treated within this record |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikipedia/) | [`en:Soma_cube`](https://en.wikipedia.org/wiki/Soma_cube) | narrower external class | (observed) | enwiki sitelink 'Soma cube' of Wikidata Q138865 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |
