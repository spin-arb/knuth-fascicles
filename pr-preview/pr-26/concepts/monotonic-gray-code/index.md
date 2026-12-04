# Monotonic Gray path

> A binary Gray path whose weights never fall back by more than one level: nu(v_k) <= nu(v_{k+2}) throughout (Eq. (31)); Savage and Winkler's construction appears in exercises 73-74, and err4f2 corrects answer 74's distance estimate and renames the steps of answer 73's algorithm.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/monotonic-gray-code/

Concept `monotonic-gray-code`, type mathematical-object.

# Monotonic Gray path

A binary Gray path whose weights never fall back by more than one level: nu(v_k) <= nu(v_{k+2}) throughout (Eq. (31)); Savage and Winkler's construction appears in exercises 73-74, and err4f2 corrects answer 74's distance estimate and renames the steps of answer 73's algorithm.

- **Record**: `monotonic-gray-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/monotonic-gray-code.toml))
- **Type**: mathematical-object
- **Aliases**: monotonic Gray code

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/works/pf2a/7.2.1.1/) |
| defined | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/works/pf2a/7.2.1.1/) |
| occurs | `v4f2:7.2.1.1:ans-73` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-74` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Gray path (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/gray-path/) | (observed) | pf2a p.15 = v4f2 p.15 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): the most important Gray paths that are not cycles |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/wikipedia/) | [`en:Gray_code#Monotonic_Gray_code`](https://en.wikipedia.org/wiki/Gray_code#Monotonic_Gray_code) | exact match | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) en:Monotonic_Gray_code redirects to this section |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05C45 'Eulerian and Hamiltonian graphs'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
