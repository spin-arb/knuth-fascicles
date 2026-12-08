# Random variable

> A function assigning a value to every atomic event of a probability space; written in uppercase, its values in lowercase, with Pr(X = x) the total probability of the atomic events mapped to x.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/concepts/random-variable/

Concept `random-variable`, type mathematical-object.

# Random variable

A function assigning a value to every atomic event of a probability space; written in uppercase, its values in lowercase, with Pr(X = x) the total probability of the atomic events mapped to x.

- **Record**: `random-variable` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/random-variable.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/works/pf5a/mpr/), p. 1 (draft pagination); observed): Pr(X = x) = sum over w in Omega of Pr(w)\[X(w) = x\].
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/sources/#src-fasc5a-ps-gz) p.1
- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/works/pf5a/mpr/), p. 2 (draft pagination); observed): A binary random variable \[A\] records the truth of an event A, and E\[A\] = Pr(A).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/sources/#src-fasc5a-ps-gz) p.2

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/works/pf5a/mpr/), p. 1 (draft pagination); observed): The top card T of a shuffled pack, with Pr(T = Q-spades) = 1/52; its face value and suit are independent random variables.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/sources/#src-fasc5a-ps-gz) p.1

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/concepts/probability-space/) | (observed) | pf5a:mpr p.1 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/sources/#src-fasc5a-ps-gz)): random variables are functions on the atomic events |
| ← required by | [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/concepts/conditional-expectation/) | (observed) | pf5a:mpr p.3 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/sources/#src-fasc5a-ps-gz)): E(X \| Y) is a random variable |
| ← required by | [Independence and k-wise independence of random variables](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/concepts/k-wise-independence/) | (observed) | pf5a:mpr p.1 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/sources/#src-fasc5a-ps-gz)): defined on random variables |
| ← required by | [Relative entropy (Kullback-Leibler divergence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/concepts/relative-entropy/) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-134/sources/#src-fasc5a-ps-gz)): defined for pairs of distributions |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
