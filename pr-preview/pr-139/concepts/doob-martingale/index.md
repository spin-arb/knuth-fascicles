# Doob martingale

> Zn = E(Q | X0, ..., Xn) for any random variable Q and any sequence Xn, independent or not; it interpolates from E Q to Q as the inputs of an algorithm are revealed, so tail bounds on martingales become concentration bounds on algorithmic quantities.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/doob-martingale/

Concept `doob-martingale`, type mathematical-object.

# Doob martingale

Zn = E(Q | X0, ..., Xn) for any random variable Q and any sequence Xn, independent or not; it interpolates from E Q to Q as the inputs of an algorithm are revealed, so tail bounds on martingales become concentration bounds on algorithmic quantities.

- **Record**: `doob-martingale` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/doob-martingale.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/), p. 9 (draft pagination); observed): Given any sequence Xn and any random variable Q, Zn = E(Q | X0, ..., Xn) is a martingale (exercise 91). In applications Q is an aspect of an algorithm and the Xn are its inputs, for example its random bits.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz) p.9

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/), p. 10 (draft pagination); observed): Hashing t objects into m random lists: Q = number of empty lists, Z0 = E Q = m (m - 1)^t/m^t, Zt = Q.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz) p.10 (set-up begins p.9)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/), p. 9 (draft pagination); observed): J. L. Doob, Stochastic Processes (1953), page 92, Example 1; already in Trans. Amer. Math. Soc. 47 (1940), 486.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/martingale/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): a general class of martingales |
| → requires | [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/conditional-expectation/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): defined by E(Q \| X0, ..., Xn) |
| → attributed-to | `person:j-l-doob` (no concept record yet) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): Doob 1940, 1953 |
| ← required by | [Method of bounded differences](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/method-of-bounded-differences/) | (observed) | pf5a:mpr p.10 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): uses the Doob martingale of Q |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
