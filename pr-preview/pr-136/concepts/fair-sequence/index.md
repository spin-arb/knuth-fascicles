# Fair sequence

> A sequence Yn with E(Y(n+1) | Y0, ..., Yn) = 0 (or with respect to auxiliary Xn); the unbiased increments of a martingale. Independent zero-mean variables are fair, and multiplying each term by any function of the past keeps it fair.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/concepts/fair-sequence/

Concept `fair-sequence`, type mathematical-object.

# Fair sequence

A sequence Yn with E(Y(n+1) | Y0, ..., Yn) = 0 (or with respect to auxiliary Xn); the unbiased increments of a martingale. Independent zero-mean variables are fair, and multiplying each term by any function of the past keeps it fair.

- **Record**: `fair-sequence` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/fair-sequence.toml))
- **Type**: mathematical-object
- **Aliases**: martingale differences, fair with respect to a sequence

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/mpr/), p. 7 (draft pagination); observed): Yn is fair with respect to Xn if Yn is a function of X0..Xn and E(Y(n+1) | X0, ..., Xn) = 0; fair if E(Y(n+1) | Y0, ..., Yn) = 0. The text cites exercise 77 for the implications between these forms: an auxiliary sequence is sufficient but not necessary for defining fair sequences and martingales.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/sources/#src-fasc5a-ps-gz) p.7

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/mpr/), p. 7 (draft pagination); observed): Every sequence of independent mean-zero random variables is fair; if Yn is fair with respect to Xn, so is fn(X0, ..., X(n-1)) Yn for almost any functions fn (small enough for E to exist).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/sources/#src-fasc5a-ps-gz) p.7
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/mpr/), p. 7 (draft pagination); observed): Fairness and martingales are essentially equivalent: differences of a martingale are fair and partial sums of a fair sequence are a martingale.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/sources/#src-fasc5a-ps-gz) p.7

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/concepts/martingale/) | (observed) | pf5a:mpr p.7 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/sources/#src-fasc5a-ps-gz)): defined alongside martingales as their increments |
| ← required by | [Hoeffding-Azuma inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/concepts/hoeffding-azuma-inequality/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/sources/#src-fasc5a-ps-gz)): stated for fair sequences |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
