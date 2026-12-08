# Optional stopping principle

> If a stopping rule always stops within m steps, the stopped martingale has E Z_N = E Z_0; for submartingales no bounded stopping rule increases the expected outcome. MPR's route to the maximal inequality.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/optional-stopping-principle/

Concept `optional-stopping-principle`, type theorem.

# Optional stopping principle

If a stopping rule always stops within m steps, the stopped martingale has E Z_N = E Z_0; for submartingales no bounded stopping rule increases the expected outcome. MPR's route to the maximal inequality.

- **Record**: `optional-stopping-principle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/optional-stopping-principle.toml))
- **Type**: theorem
- **Aliases**: no stopping rule changes a martingale's expected outcome

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf5a/mpr/), p. 8 (draft pagination); observed): If Nm is identically zero (stop within m steps), Z'm = Z'N and so E Z'N = E Z'm = E Z'0 = E Z0.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/sources/#src-fasc5a-ps-gz) p.8
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf5a/mpr/), p. 8 (draft pagination); observed): A stopped submartingale is a submartingale, and with stopping guaranteed within m steps E Zm \>= E Z_N: no bounded stopping rule increases a submartingale's expected outcome.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/sources/#src-fasc5a-ps-gz) p.8

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf5a/mpr/), p. 8 (draft pagination); observed): Illustrated by the game Ace Now (exercise 82).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/sources/#src-fasc5a-ps-gz) p.8

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Stopping rule](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/stopping-rule/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/sources/#src-fasc5a-ps-gz)): stated for stopping rules |
| → requires | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/martingale/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/sources/#src-fasc5a-ps-gz)): a property of martingales |
| ← exemplified by | [Ace Now (card game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/ace-now/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/sources/#src-fasc5a-ps-gz)): introduced to illustrate it |
| ← required by | [Maximal inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/maximal-inequality/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/sources/#src-fasc5a-ps-gz)): proved by a stopping rule (exercise 86) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
