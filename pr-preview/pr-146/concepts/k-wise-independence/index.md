# Independence and k-wise independence of random variables

> Random variables are independent when their joint probabilities factor; a system is k-wise independent when every k of its variables are independent. (k+1)-wise independence implies k-wise but not conversely; events are independent when their indicator variables are.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/k-wise-independence/

Concept `k-wise-independence`, type mathematical-object.

# Independence and k-wise independence of random variables

Random variables are independent when their joint probabilities factor; a system is k-wise independent when every k of its variables are independent. (k+1)-wise independence implies k-wise but not conversely; events are independent when their indicator variables are.

- **Record**: `k-wise-independence` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/k-wise-independence.toml))
- **Type**: mathematical-object
- **Aliases**: pairwise independence, independent random variables, independent events

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/mpr/), p. 1 (draft pagination); observed): X1, ..., Xk are independent if Pr(X1 = x1 and ... and Xk = xk) = Pr(X1 = x1) ... Pr(Xk = xk) for all (x1, ..., xk); a system of n variables is k-wise independent if no k of them are dependent.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz) p.1

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/mpr/), p. 1 (draft pagination); observed): Pairwise independence does not imply that three variables are independent (exercise 6); k-wise independence does not imply (k+1)-wise independence, but (k+1)-wise does imply k-wise.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz) p.1
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/mpr/), p. 2 (draft pagination); observed): Events A1, ..., Ak are independent (their indicators are) if and only if Pr(intersection of Aj, j in J) = product of Pr(Aj), j in J, for every J subset of {1..k} (exercise 20); A and B are independent iff Pr(A | B) = Pr(A).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz) p.2

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/mpr/), p. 1 (draft pagination); observed): The top and bottom cards of a shuffled pack are not independent: Pr(T = t and B = b) differs from 1/52^2 for every t and b.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz) p.1

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Random variable](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/random-variable/) | (observed) | pf5a:mpr p.1 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz)): defined on random variables |
| → requires | [Conditional probability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/conditional-probability/) | (observed) | pf5a:mpr p.2 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz)): characterised through Pr(A \| B) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
