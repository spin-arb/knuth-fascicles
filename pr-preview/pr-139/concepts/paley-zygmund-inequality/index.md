# Paley-Zygmund inequality

> Pr(X >= x) >= (E X - x)^2/E X^2 for 0 <= x <= E X, a consequence of the second moment principle; answer 118 sharpens it and doubts the attribution.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/paley-zygmund-inequality/

Concept `paley-zygmund-inequality`, type theorem.

# Paley-Zygmund inequality

Pr(X >= x) >= (E X - x)^2/E X^2 for 0 <= x <= E X, a consequence of the second moment principle; answer 118 sharpens it and doubts the attribution.

- **Record**: `paley-zygmund-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/paley-zygmund-inequality.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/exercises/), p. 24 (draft pagination); observed): Pr(X \>= x) \>= (E X - x)^2/E(X^2) when 0 \<= x \<= E X.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz) p.24 (exercise 118 (M20))
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/) p. 46 (draft pagination); observed): Apply the second moment principle to Y = X - x, with exercise 47, obtaining the stronger bound (E X - x)^2/(E X^2 - x(2 E X - x)).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz) p.46 (answer 118)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/) p. 46 (draft pagination); observed): The answer calls the attribution to Paley and Zygmund somewhat dubious.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz) p.46 (answer 118)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Second moment principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/second-moment-principle/) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): exercise 118 asks for a proof from it |
| → attributed-to | `person:r-e-a-c-paley` (no concept record yet) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): named in exercise 118 |
| → attributed-to | `person:a-zygmund` (no concept record yet) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): named in exercise 118 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
