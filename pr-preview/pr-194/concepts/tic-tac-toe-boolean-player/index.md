# Tic-tac-toe as a Boolean chain

> A chain of 18 inputs (X and O lamps for 9 cells) and 9 outputs choosing a move, built from win/block/fork/defend/legal-move predicates with a priority order; the naive rule set costs 396 gates but blunders, a corrected player needs 445.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/tic-tac-toe-boolean-player/

Concept `tic-tac-toe-boolean-player`, type puzzle.

# Tic-tac-toe as a Boolean chain

A chain of 18 inputs (X and O lamps for 9 cells) and 9 outputs choosing a move, built from win/block/fork/defend/legal-move predicates with a priority order; the naive rule set costs 396 gates but blunders, a corrected player needs 445.

- **Record**: `tic-tac-toe-boolean-player` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/tic-tac-toe-boolean-player.toml))
- **Type**: puzzle
- **Aliases**: noughts and crosses automaton

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0c/7.1.2/), p. 19 (draft pagination); observed): m_j = not x_j and not o_j; w_j, b_j: m_j and some line through j holds two Xs (resp. Os); f_j, d_j: m_j and S2 of the lines through j holding one X (O) and a blank (eqs. (47)-(52)); moves ranked w \> b \> f \> d \> m with cell order 5, 1, 3, 9, 7, 2, 6, 8, 4 (eqs. (53)-(55)); with (56) the design costs 396 gates. Only 4520 legal inputs exist, so the 2^18-entry truth tables are 98.3% don't-cares.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0c-ps-gz) p.19-21

### Limitations

- **limitation** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0c/7.1.2/), p. 21 (draft pagination); observed): This strategy loses in game (57) and misses a win after another opening; exercise 65 gives a fully correct player with 445 gates; exercise 67 asks for all good moves, the author's best effort using 1734 gates.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0c-ps-gz) p.21,34; answer 67 p.51

### History

- **history** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0c/7.1.2/), p. 19 (draft pagination); observed): Based on a Bell Labs machine by W. Keister (c. 1940) exhibited in Chicago in the early 1950s, which, allowed two winning moves, took both; Babbage had met the same difficulty (epigraph, p.20).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0c-ps-gz) p.19

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf0c/7.1.2/) |
| defined | v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f0/7.1.2/) |
| defined | v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4a/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Partial Boolean function (don't-cares)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/partial-boolean-function/) | (observed) | pf0c p.19 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0c-ps-gz)) |
| → exemplifies | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/boolean-chain/) | (observed) | pf0c p.19 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f0.textxt:93`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#err4f0-textxt-93) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f0/) | p. 193, line 5 of answer 66 | figure | A printed board position is corrected (to either of two given variants). | (observed) |
| [`err4f0.textxt:94`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#err4f0-textxt-94) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f0/) | p. 194, replacement for the first paragraph of answer 67 | history | First paragraph replaced: best known solution is Stevenson's 818-gate circuit (2010), with the online source and an outline of how its special positions are combined. | (observed) |
| [`err4f0.textxt:53`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#err4f0-textxt-53) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f0/) | p. 130, line 4 of exercise 67 | wording | The goal of the player is restated: legal and minimising the opponent's worst-case outcome. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`91A46`](https://zbmath.org/classification/?q=cc%3A91A46) Combinatorial games | related | (observed) | code and label 'Combinatorial games' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.19, p.21: a Boolean machine playing tic-tac-toe optimally from x1..x9, o1..o9; the game is combinatorial, the record is a chain design; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.19, p.21: variables govern lamps; a 396-gate design, 445 gates when corrected (exercise 65); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q210339`](https://www.wikidata.org/wiki/Q210339) | related | (observed) | item Q210339 labelled tic-tac-toe (enwiki 'Tic-tac-toe'; [`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)) in the saved Wikidata Query Service answer; basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.19: the game itself, which the chain plays; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | [`en:Tic-tac-toe`](https://en.wikipedia.org/wiki/Tic-tac-toe) | related | (observed) | article title is the enwiki sitelink of Q210339 ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.19: the game itself, which the chain plays; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
