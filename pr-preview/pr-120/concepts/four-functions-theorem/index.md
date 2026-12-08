# Four functions theorem

> If four nonnegative sequences satisfy a_j b_k <= c_(j|k) d_(j&k) for all j, k (bitwise or and and of indices), then (sum a)(sum b) <= (sum c)(sum d). Proved by reduction to the two-element case and induction on bits; the source of the FKG inequality.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-120/concepts/four-functions-theorem/

Concept `four-functions-theorem`, type theorem.

# Four functions theorem

If four nonnegative sequences satisfy a_j b_k <= c_(j|k) d_(j&k) for all j, k (bitwise or and and of indices), then (sum a)(sum b) <= (sum c)(sum d). Proved by reduction to the two-element case and induction on bits; the source of the FKG inequality.

- **Record**: `four-functions-theorem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/four-functions-theorem.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-120/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-120/works/pf5a/mpr/exercises/), p. 17 (draft pagination); observed): For nonnegative a, b, c, d indexed by j, k \>= 0: a_j b_k \<= c_(j|k) d_(j&k) for all j, k implies (sum_j a_j)(sum_k b_k) \<= (sum_j c_j)(sum_k d_k), sums possibly infinite.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-120/sources/#src-fasc5a-ps-gz) p.17 (exercise 59 (HM30))
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-120/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-120/works/pf5a/mpr/exercises/), p. 17 (draft pagination); observed): First the case of two-term sequences, then sequences of length 2^n by induction, then the general case by limits.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-120/sources/#src-fasc5a-ps-gz) p.17 (exercise 59(a)-(c))

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-120/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [FKG inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-120/concepts/fkg-inequality/) | (observed) | pf5a:mpr p.36 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-120/sources/#src-fasc5a-ps-gz)): answer 61 derives it from the four functions theorem |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
