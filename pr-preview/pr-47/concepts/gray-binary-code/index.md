# Gray binary code

> The listing of all 2^n binary n-tuples, Gamma_n, in which consecutive strings differ in one bit and the kth string is the Gray image g(k) of k; defined by reflection, with its inverse, its ruler-function transitions and its history (Stibitz, Frank Gray) in the subsection 'Gray binary code' of 7.2.1.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/gray-binary-code/

Concept `gray-binary-code`, type mathematical-object.

# Gray binary code

The listing of all 2^n binary n-tuples, Gamma_n, in which consecutive strings differ in one bit and the kth string is the Gray image g(k) of k; defined by reflection, with its inverse, its ruler-function transitions and its history (Stibitz, Frank Gray) in the subsection 'Gray binary code' of 7.2.1.1.

- **Record**: `gray-binary-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/gray-binary-code.toml))
- **Type**: mathematical-object
- **Aliases**: reflected binary Gray code, Gamma_n

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf2a/7.2.1.1/) |
| defined | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf2a/7.2.1.1/) |
| defined | `v4a:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf2a/7.2.1.1/) |
| occurs | `pf2a:7.2.1.1:alg-G` (no unit record yet) |
| occurs | `pf2a:7.2.1.1:alg-L` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:eq-12` (no unit record yet) |
| uses (unit record) | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf3a/7.2.1.3/) |
| uses (unit record) | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Gray cycle (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/gray-cycle/) | (observed) | pf2a p.12 = v4f2 p.12 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Gray cycles defined in general after Gamma_n |
| → specialises | [Reflected mixed-radix Gray code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/mixed-radix-gray-code/) | (provisional) | pf2a p.18 = v4f2 p.18 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): nonbinary reflected codes reduce to Gamma_n when every radix is 2 |
| ← generalised by | [Reflected mixed-radix Gray code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/mixed-radix-gray-code/) | (provisional) | pf2a p.18 = v4f2 p.18 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← specialised by | [Revolving-door Gray code for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/revolving-door-gray-code/) | (observed) | pf3a p.8: the (s,t) subsequence of Gray binary code |
| ← implemented by | [Schroder trees and Schroder numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/schroder-tree/) | (observed) | pf4a answer 66(b) p.63 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Walsh functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/walsh-function/) | (observed) | pf2a p.8 = v4f2 p.8 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Walsh's discovery tied to Gray binary code; (17) uses b_j XOR b_{j+1} |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/wikipedia/) | [`en:Gray_code`](https://en.wikipedia.org/wiki/Gray_code) | exact match | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (article exists, Wikidata Q332772); title and scope judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/wikidata/) | [`Q332772`](https://www.wikidata.org/wiki/Q332772) | exact match | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) wikibase_item of en:Gray_code; title and scope judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/oeis/) | [`A003188`](https://oeis.org/A003188) | close match | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row A003188; decimal values of the Gray images g(n); the sequence, not the listing |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/oeis/) | [`A006068`](https://oeis.org/A006068) | related | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row A006068; the inverse Gray function |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) | related | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05C45 'Eulerian and Hamiltonian graphs'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
