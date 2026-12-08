# Pentominoes

> The twelve pentominoes, Knuth's running benchmark for exact cover: named O..Z in Conway's scheme, packed into 6 x 10, 5 x 12, 4 x 15 and 3 x 20 boxes.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/pentomino/

Concept `pentomino`, type puzzle.

# Pentominoes

The twelve pentominoes, Knuth's running benchmark for exact cover: named O..Z in Conway's scheme, packed into 6 x 10, 5 x 12, 4 x 15 and 3 x 20 boxes.

- **Record**: `pentomino` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/pentomino.toml))
- **Type**: puzzle
- **Aliases**: the twelve pentominoes, Conway's pentomino names O-Z, Golomb's pentomino names F I L N P T U V W X Y Z

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf5c/7.2.2.1/), p. 16 (draft pagination); observed): Names: T U V W X Y Z in both systems; Golomb's F I L P N ('Filipino') versus Conway's O P Q R S, giving twelve consecutive letters O..Z, used by Knuth because it suits programs.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc5c-ps-gz) p.16

### How it works

- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf5c/7.2.2.1/), p. 16 (draft pagination); observed): 3 x 20 packing: 12 + 60 = 72 items and 1236 options, piece counts 48, 220, 136, 144, 136, 72, 110, 72, 72, 18, 136, 72 for O..Z (cells written in extended hexadecimal 00..2j).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc5c-ps-gz) p.16

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf5c/7.2.2.1/), p. 17 (draft pagination); observed): 3 x 20: 8 solutions (Hansson's two, with reflections) in 146 M-mems; restricting V to its Gamma orientation, 2 solutions in 103 M-mems; also removing placements that isolate a non-multiple of 5 cells, 716 options and a 1243-node tree in 4.5 M-mems; with X in the left half and Z unflipped instead, 1128 nodes in 4.0 M-mems.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc5c-ps-gz) p.17
- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf5c/7.2.2.1/), p. 46 (draft pagination); observed): 6 x 10: 2339 solutions in 4.11 G-mems, or 3.71 G-mems including preprocessing; one-sided pentominoes in 6 x 15: 15.5 T-mems, 13.1 T-mems after preprocessing.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc5c-ps-gz) p.46

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf5c/7.2.2.1/), p. 16 (draft pagination); observed): Golomb posed 3 x 20 in 1954 without an answer; Frans Hansson had published a solution in The Problemist: Fairy Chess Supplement (1935, problem 1844), noting the only other one.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc5c-ps-gz) p.16

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.16-18 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc5c-ps-gz)) |
| → exemplifies | [Polyominoes (and their packing as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/polyomino/) | (observed) | pf5c:7.2.2.1 p.15 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc5c-ps-gz)) |
| → named-after | `person:solomon-w-golomb` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.15 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc5c-ps-gz)): Golomb's terms and his trademark letter |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:78`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f5-textxt-78) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f5/) | p. 155, line 3 of exercise 284 | exercise | Exercise 284: the two named pentomino sets change to {O,P,U,V} and {P,R,T,U}. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-dancing-links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/concepts-dancing-links/) | `research/inventory/concepts-dancing-links/` | 4 observation, 1 operation, 1 obstruction, 1 conjecture, 1 unknown | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`05B50`](https://zbmath.org/classification/?q=cc%3A05B50) Polyominoes | broader external class | (observed) | code and label 'Polyominoes' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.15: pentominoes are the n = 5 polyominoes in Golomb's definition; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | related | (observed) | code and label 'Recreational mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.15: the twelve pentominoes have become the personal friends of millions; recreations are related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q247406`](https://www.wikidata.org/wiki/Q247406) | exact match | (observed) | Wikidata Q247406 rev 2555638403 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'pentomino', description 'a polygon in the plane made of 5 equal-sized squares connected edge-to-edge...' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | [`en:Pentomino`](https://en.wikipedia.org/wiki/Pentomino) | exact match | (observed) | enwiki sitelink 'Pentomino' of Wikidata Q247406 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |
