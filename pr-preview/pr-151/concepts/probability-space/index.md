# Probability space (discrete)

> A finite or countably infinite set of atomic events together with a probability for each, nonnegative and summing to 1; events are subsets and their probability is the sum over their atomic events. MPR's foundation for every probabilistic argument in Volume 4B.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/probability-space/

Concept `probability-space`, type mathematical-object.

# Probability space (discrete)

A finite or countably infinite set of atomic events together with a probability for each, nonnegative and summing to 1; events are subsets and their probability is the sum over their atomic events. MPR's foundation for every probabilistic argument in Volume 4B.

- **Record**: `probability-space` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/probability-space.toml))
- **Type**: mathematical-object
- **Aliases**: discrete probability space, atomic events

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/mpr/), p. 1 (draft pagination); observed): A set Omega of atomic events w with 0 \<= Pr(w) \<= 1 and sum Pr(w) = 1; an event A is a subset of Omega, with Pr(A) = sum over w in A of Pr(w) = sum over Omega of Pr(w)\[w in A\].
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz) p.1

### How it works

- **construction** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/mpr/), p. 2 (draft pagination); observed): Conditioning on an event B with 0 \< Pr(B) \< 1 splits Omega into two new probability spaces, one where B always holds and one where it never does, with probabilities rescaled by Pr(B) and 1 - Pr(B); likened to the two branches of a tree.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz) p.2

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/mpr/), p. 1 (draft pagination); observed): All shuffles of a 52-card pack, each with probability 1/52!; the event 'the top card is an ace' has probability 1/13.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz) p.1

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf5a/mpr/) |
| uses (unit record) | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Conditional probability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/conditional-probability/) | (observed) | pf5a:mpr p.2 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz)): conditioning rescales a probability space |
| ← required by | [Coupling](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/coupling-of-random-variables/) | (observed) | pf5a:mpr p.22 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz)): constructs a common probability space |
| ← required by | [Probabilistic method](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/probabilistic-method/) | (observed) | pf6a p.81 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Random variable](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/random-variable/) | (observed) | pf5a:mpr p.1 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz)): random variables are functions on the atomic events |
| ← required by | [Union inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/concepts/union-inequality/) | (observed) | pf5a:mpr p.14 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc5a-ps-gz)): a property of probabilities of events |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
