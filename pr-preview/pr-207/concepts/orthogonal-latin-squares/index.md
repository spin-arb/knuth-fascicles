# Orthogonal latin squares

> Two n x n latin squares are orthogonal when superimposing them yields every ordered pair of symbols exactly once. Section 7 tells the story from Ozanam's card puzzle and Euler's 36 officers to Bose, Shrikhande and Parker, and uses Parker's transversal method to show how factoring a search into two e

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/orthogonal-latin-squares/

Concept `orthogonal-latin-squares`, type mathematical-object.

# Orthogonal latin squares

Two n x n latin squares are orthogonal when superimposing them yields every ordered pair of symbols exactly once. Section 7 tells the story from Ozanam's card puzzle and Euler's 36 officers to Bose, Shrikhande and Parker, and uses Parker's transversal method to show how factoring a search into two exact-cover phases turns a product of costs into a sum.

- **Record**: `orthogonal-latin-squares` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/orthogonal-latin-squares.toml))
- **Type**: mathematical-object
- **Aliases**: Graeco-Latin square, Euler square, latin square, transversal of a latin square, orthogonal mate

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 4 (draft pagination); observed): Latin square: an n x n array on n symbols with no symbol repeated in a row or a column; two are orthogonal if no (first, second) pair of symbols occurs in more than one cell when they are superimposed; orthogonality is symmetric.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.4-5
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 6 (draft pagination); observed): Transversal of a latin square L: one cell in each row and each column, covering each symbol once. An orthogonal mate of L corresponds to a partition of L's cells into n disjoint transversals.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.6-7

### How it works

- **method** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 6 (draft pagination); observed): Parker's approach (after Euler): first list all transversals, then solve the exact cover problem of choosing n disjoint ones; the naive row-by-row fill of Paige and Tompkins instead traverses an estimated 2.5 x 10^18-node tree.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.6-7

### Cost and measurements

- **cost** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 6 (draft pagination); observed): Reported costs: about 5 million mems to find the transversals and 1.7 x 10^8 mems for dancing links to combine them, against about 2 x 10^20 for the naive search and 1.3 x 10^11 for a direct exact-cover encoding (exercise 17).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) pp.6-7 (read, not recomputed)
- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 6 (draft pagination); observed): The Paige-Tompkins 10 x 10 square L of (6) has exactly 808 transversals, (79, 96, 76, 87, 70, 84, 83, 75, 95, 63) through the leftmost-column cell holding k = 0..9, and exactly one orthogonal mate, printed in (7).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) pp.6-7; recomputed in [`research/inventory/pf0a-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/checks-run.txt)

### Examples

- **example** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 8 (draft pagination); observed): Applications: experimental design (Crette de Palluel's 1788 sheep trial), coding and cryptography (exercises 18-24).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.8

### History

- **history** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 3 (draft pagination); observed): Ozanam's 1725 card puzzle (Fig. 1) and Euler's 36 officers (1779); Euler built solutions for n not congruent to 2 mod 4 and conjectured none exist for n = 6, 10, 14, ...; n = 6 was settled negatively (Clausen, unpublished 1842; Tarry 1901); Bose, Shrikhande and Parker (1959-60) constructed orthogonal pairs for all n \> 6.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.3-5

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7/) |
| occurs | `pf0a:7:fig-1` (no unit record yet) |
| occurs | `pf0a:7:ex-17` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/exact-cover-problem/) | (observed) | pf0a:7 p.7: combining transversals is an exact cover problem ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| → applied-to | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/dancing-links/) | (observed) | pf0a:7 p.7 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [pf0a-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf0a-concepts/) | `research/inventory/pf0a-concepts/` | 5 observation, 1 handoff | 3 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05B15`](https://zbmath.org/classification/?q=cc%3A05B15) Orthogonal arrays, Latin squares, Room squares | broader external class | (observed) | code and label 'Orthogonal arrays, Latin squares, Room squares' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.4: latin squares and their orthogonality (Graeco-Latin squares) defined in Euler's terms; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | related | (observed) | code and label 'Recreational mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.3: introduced through Ozanam's card puzzle and Euler's 36-officers puzzle; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q615342`](https://www.wikidata.org/wiki/Q615342) | exact match | (provisional) | Wikidata item 'Graeco-Latin square' (pair of orthogonal Latin squares of the same order such that no two cells contain the same ordered pair), enwiki sitelink en:Mutually_orthogonal_Latin_squares, fetched from Special:EntityData rev 2524096746 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Mutually_orthogonal_Latin_squares`](https://en.wikipedia.org/wiki/Mutually_orthogonal_Latin_squares) | exact match | (provisional) | enwiki sitelink of Wikidata Q615342 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q679367`](https://www.wikidata.org/wiki/Q679367) | related | (provisional) | Wikidata item 'Latin square' (square array with symbols that each occur once per row and column), enwiki sitelink en:Latin_square, fetched from Special:EntityData rev 2524004522 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: named in the record |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Latin_square`](https://en.wikipedia.org/wiki/Latin_square) | related | (provisional) | enwiki sitelink of Wikidata Q679367 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: named in the record |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
