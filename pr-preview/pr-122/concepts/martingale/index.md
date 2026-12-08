# Martingale

> A sequence of real random variables Z0, Z1, ... with E(Z(n+1) | Z0, ..., Zn) = Zn, or defined from auxiliary variables Xn with Zn a function of X0..Xn and E(Z(n+1) | X0, ..., Xn) = Zn. Equality of expectations that nonetheless yields tail inequalities, which is why MPR makes it central to the analys

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/martingale/

Concept `martingale`, type mathematical-object.

# Martingale

A sequence of real random variables Z0, Z1, ... with E(Z(n+1) | Z0, ..., Zn) = Zn, or defined from auxiliary variables Xn with Zn a function of X0..Xn and E(Z(n+1) | X0, ..., Xn) = Zn. Equality of expectations that nonetheless yields tail inequalities, which is why MPR makes it central to the analysis of algorithms.

- **Record**: `martingale` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/martingale.toml))
- **Type**: mathematical-object
- **Aliases**: martingale with respect to a sequence, De Moivre's martingale, Fibonacci martingale

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/), p. 6 (draft pagination); observed): E(Z(n+1) | Z0, ..., Zn) = Zn for all n \>= 0, assuming the E Zn are well defined; with respect to a sequence Xn: Zn is a function of X0..Xn and E(Z(n+1) | X0, ..., Xn) = Zn.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz) p.6

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/), p. 7 (draft pagination); observed): Martingales and fair sequences correspond: differences Yn = Zn - Z(n-1) of a martingale are fair, and partial sums of a fair sequence form a martingale (exercise 77 relates the two definitions).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz) p.7

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/exercises/), p. 19 (draft pagination); observed): De Moivre's martingale: for independent coin tosses with Pr(heads) = p, q = 1 - p, Zn = (q/p)^(2(X1 + ... + Xn) - n).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz) p.19 (exercise 79; answer p.38 cites The Doctrine of Chances (1718))
- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/exercises/), p. 24 (draft pagination); observed): For random binary search trees built from uniform deviates, the level generating function of external nodes divided by the insertion-cost generating function g(n+1)(z) is a martingale.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz) p.24 (exercise 120)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/), p. 6 (draft pagination); observed): Named after a classic betting strategy (exercise 67); featured and developed by J. L. Doob, Stochastic Processes (Wiley, 1953).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz) p.6

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/conditional-expectation/) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): defined by conditional expectations |
| → attributed-to | `person:j-l-doob` (no concept record yet) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): Stochastic Processes (1953) |
| ← specialised by | [Doob martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/doob-martingale/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): a general class of martingales |
| ← required by | [Fair sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/fair-sequence/) | (observed) | pf5a:mpr p.7 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): defined alongside martingales as their increments |
| ← required by | [Optional stopping principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/optional-stopping-principle/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): a property of martingales |
| ← exemplified by | [Pólya's urn model](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/polya-urn-model/) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): the text's first example of a martingale |
| ← approached by | [Stopping rule](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/stopping-rule/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): stopping a martingale |
| ← generalised by | [Submartingale and supermartingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/submartingale/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): a martingale is both a sub- and a supermartingale |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
