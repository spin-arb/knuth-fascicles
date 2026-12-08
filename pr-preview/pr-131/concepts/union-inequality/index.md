# Union inequality

> Pr(A1 union ... union An) <= Pr(A1) + ... + Pr(An); exercise 22 derives it from the basic identities, and the main text uses it to combine almost-sure events.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/concepts/union-inequality/

Concept `union-inequality`, type theorem.

# Union inequality

Pr(A1 union ... union An) <= Pr(A1) + ... + Pr(An); exercise 22 derives it from the basic identities, and the main text uses it to combine almost-sure events.

- **Record**: `union-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/union-inequality.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/works/pf5a/mpr/exercises/), p. 14 (draft pagination); observed): Pr(A1 union ... union An) \<= Pr(A1) + ... + Pr(An).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/sources/#src-fasc5a-ps-gz) p.14 (exercise 22 (M20))

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/works/pf5a/mpr/), p. 11 (draft pagination); observed): Used in the main text to show that the intersection of two a.s. events is a.s.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/sources/#src-fasc5a-ps-gz) p.11

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/concepts/probability-space/) | (observed) | pf5a:mpr p.14 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/sources/#src-fasc5a-ps-gz)): a property of probabilities of events |
| ← required by | [Almost surely (a.s.)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/concepts/almost-surely/) | (observed) | pf5a:mpr p.11 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-131/sources/#src-fasc5a-ps-gz)): the combination argument is a union bound |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
