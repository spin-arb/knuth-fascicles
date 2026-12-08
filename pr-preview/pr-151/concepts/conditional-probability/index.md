# Conditional probability

> Pr(A | B) = Pr(A and B)/Pr(B), taken to be Pr(A) when Pr(B) = 0; it gives the probabilities in the world where B is true, and is what lets an analysis follow an algorithm into states with different probabilities.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/conditional-probability/

Concept `conditional-probability`, type mathematical-object.

# Conditional probability

Pr(A | B) = Pr(A and B)/Pr(B), taken to be Pr(A) when Pr(B) = 0; it gives the probabilities in the world where B is true, and is what lets an analysis follow an algorithm into states with different probabilities.

- **Record**: `conditional-probability` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/conditional-probability.toml))
- **Type**: mathematical-object
- **Aliases**: chain rule for conditional probability

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/mpr/), p. 1 (draft pagination); observed): Pr(A | B) = Pr(A intersect B)/Pr(B) when Pr(B) \> 0, otherwise Pr(A).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz) p.1 (definition begins p.1 and ends p.2)

### Results

- **formula** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/mpr/), p. 2 (draft pagination); observed): Pr(A) = Pr(A | B) Pr(B) + Pr(A | not-B) Pr(not-B).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz) p.2
- **formula** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/mpr/exercises/), p. 14 (draft pagination); observed): Chain rule: Pr(A1 intersect ... intersect An) = Pr(A1) Pr(A2 | A1) ... Pr(An | A1 intersect ... intersect A(n-1)).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz) p.14 (exercise 14, headed with Thomas Bayes, 1763)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/mpr/) |
| uses (unit record) | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/probability-space/) | (observed) | pf5a:mpr p.2 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz)): conditioning rescales a probability space |
| ← required by | [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/conditional-expectation/) | (observed) | pf5a:mpr p.2 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz)): built from conditional probabilities |
| ← required by | [Independence and k-wise independence of random variables](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/k-wise-independence/) | (observed) | pf5a:mpr p.2 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz)): characterised through Pr(A \| B) |
| ← required by | [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/lemma-7-2-2-2l/) | (observed) | pf6a p.82 (eq. (133)) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
