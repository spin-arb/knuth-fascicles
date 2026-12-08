# Ace Now (card game)

> Turn up a shuffled deck one card at a time, deciding before each card whether to stop; stopping wins $12 if the next card is an ace and loses $1 otherwise. The fraction of aces left is a martingale, so every strategy wins exactly $0 on average.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/ace-now/

Concept `ace-now`, type puzzle.

# Ace Now (card game)

Turn up a shuffled deck one card at a time, deciding before each card whether to stop; stopping wins $12 if the next card is an ace and loses $1 otherwise. The fraction of aces left is a martingale, so every strategy wins exactly $0 on average.

- **Record**: `ace-now` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ace-now.toml))
- **Type**: puzzle
- **Aliases**: Say Red

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/mpr/exercises/), p. 19 (draft pagination); observed): Zn = (4 - X1 - ... - Xn)/(52 - n), with Xn = \[the nth card is an ace\], is a martingale; hence E Z_N = 1/13 for every stopping rule and all strategies are equally good.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc5a-ps-gz) p.19 (exercise 82)

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/mpr/), p. 8 (draft pagination); observed): Rules: before seeing the nth card say Stop or Deal (Stop forced at n = 52); after stopping, win $12 if the next card is an ace, else lose $1. The text asks for the best and worst strategies.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc5a-ps-gz) p.8

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/) p. 39 (draft pagination); observed): A variant of R. Connelly's game 'Say Red', Pallbearers Review 9 (1974), 702.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc5a-ps-gz) p.39 (answer 82(c))

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Optional stopping principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/optional-stopping-principle/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc5a-ps-gz)): introduced to illustrate it |
| → attributed-to | `person:r-connelly` (no concept record yet) | (observed) | pf5a:mpr p.39 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc5a-ps-gz)): answer 82: variant of Connelly's 'Say Red' |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
