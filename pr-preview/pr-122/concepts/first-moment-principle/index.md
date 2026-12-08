# First moment principle

> For a random variable with nonnegative integer values, Pr(X > 0) <= E X: an expected count below 1 bounds the chance that anything is counted at all.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/first-moment-principle/

Concept `first-moment-principle`, type theorem.

# First moment principle

For a random variable with nonnegative integer values, Pr(X > 0) <= E X: an expected count below 1 bounds the chance that anything is counted at all.

- **Record**: `first-moment-principle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/first-moment-principle.toml))
- **Type**: theorem
- **Aliases**: Pr(X > 0) <= E X

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/), p. 4 (draft pagination); observed): Pr(X \> 0) \<= E X when X takes only nonnegative integer values.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz) p.4
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/), p. 4 (draft pagination); observed): With pk = Pr(X = k), the left side is p1 + p2 + p3 + ... and the right side p1 + 2p2 + 3p3 + ....
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz) p.4

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/), p. 5 (draft pagination); observed): Exercise 54 applies the first and second moment principles to random graphs.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz) p.5

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Markov's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/markovs-inequality/) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): the integer-valued case of the general tail bound |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
