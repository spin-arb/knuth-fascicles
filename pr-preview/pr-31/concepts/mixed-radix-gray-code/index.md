# Reflected mixed-radix Gray code

> Orderings of all n-tuples with 0 <= a_j < m_j in which one component changes by +-1 at each step (reflected) or cyclically mod m_j (modular); generated looplessly by Algorithm H, with conversion formulas (50)-(51); subsection 'Nonbinary Gray codes'.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/mixed-radix-gray-code/

Concept `mixed-radix-gray-code`, type mathematical-object.

# Reflected mixed-radix Gray code

Orderings of all n-tuples with 0 <= a_j < m_j in which one component changes by +-1 at each step (reflected) or cyclically mod m_j (modular); generated looplessly by Algorithm H, with conversion formulas (50)-(51); subsection 'Nonbinary Gray codes'.

- **Record**: `mixed-radix-gray-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mixed-radix-gray-code.toml))
- **Type**: mathematical-object
- **Aliases**: nonbinary Gray code, reflected m-ary Gray code

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf2a/7.2.1.1/) |
| defined | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf2a/7.2.1.1/) |
| defined | `v4a:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf2a/7.2.1.1/) |
| occurs | `pf2a:7.2.1.1:alg-H` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-25` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-78` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ex-85` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/gray-binary-code/) | (provisional) | pf2a p.18 = v4f2 p.18 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← specialised by | [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/gray-binary-code/) | (provisional) | pf2a p.18 = v4f2 p.18 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): nonbinary reflected codes reduce to Gamma_n when every radix is 2 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/classifications/wikipedia/) | [`en:Gray_code`](https://en.wikipedia.org/wiki/Gray_code) | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q332772); its n-ary section |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/classifications/wikipedia/) | [`en:Mixed_radix`](https://en.wikipedia.org/wiki/Mixed_radix) | related | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q6884002) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
