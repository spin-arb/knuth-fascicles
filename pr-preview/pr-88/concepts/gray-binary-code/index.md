# Gray binary code

> The listing of all 2^n binary n-tuples, Gamma_n, in which consecutive strings differ in one bit and the kth string is the Gray image g(k) of k; defined by reflection, with its inverse, its ruler-function transitions and its history (Stibitz, Frank Gray) in the subsection 'Gray binary code' of 7.2.1.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/concepts/gray-binary-code/

Concept `gray-binary-code`, type mathematical-object.

# Gray binary code

The listing of all 2^n binary n-tuples, Gamma_n, in which consecutive strings differ in one bit and the kth string is the Gray image g(k) of k; defined by reflection, with its inverse, its ruler-function transitions and its history (Stibitz, Frank Gray) in the subsection 'Gray binary code' of 7.2.1.1.

- **Record**: `gray-binary-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/gray-binary-code.toml))
- **Type**: mathematical-object
- **Aliases**: reflected binary Gray code, Gamma_n

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/7.2.1.1/) |
| defined | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/pf2a/7.2.1.1/) |
| defined | `v4a:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/pf2a/7.2.1.1/), [v4f2 §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/7.2.1.1/) |
| occurs | `pf2a:7.2.1.1:alg-G` (no unit record yet) |
| occurs | `pf2a:7.2.1.1:alg-L` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:eq-12` (no unit record yet) |
| uses (unit record) | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/pf3a/7.2.1.3/) |
| uses (unit record) | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/pf4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Gray cycle (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/concepts/gray-cycle/) | (observed) | pf2a p.12 = v4f2 p.12 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Gray cycles defined in general after Gamma_n |
| → specialises | [Reflected mixed-radix Gray code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/concepts/mixed-radix-gray-code/) | (provisional) | pf2a p.18 = v4f2 p.18 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): nonbinary reflected codes reduce to Gamma_n when every radix is 2 |
| ← generalised by | [Reflected mixed-radix Gray code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/concepts/mixed-radix-gray-code/) | (provisional) | pf2a p.18 = v4f2 p.18 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← specialised by | [Revolving-door Gray code for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/concepts/revolving-door-gray-code/) | (observed) | pf3a p.8: the (s,t) subsequence of Gray binary code |
| ← implemented by | [Schroder trees and Schroder numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/concepts/schroder-tree/) | (observed) | pf4a answer 66(b) p.63 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Walsh functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/concepts/walsh-function/) | (observed) | pf2a p.8 = v4f2 p.8 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Walsh's discovery tied to Gray binary code; (17) uses b_j XOR b_{j+1} |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:152`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#all4a-pre-ps-gz-152) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4a/) | p. 283, some clarifications | wording | Two clarifications describing a rotary encoder: a rotating mechanical disk with four fixed optical sensors. | (observed) |
| [`all4a-pre.ps.gz:153`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#all4a-pre-ps-gz-153) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4a/) | p. 285, line 6 | history | The puzzle name is given as tarrying irons as well as tiring irons. | (observed) |
| [`all4a-pre.ps.gz:154`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#all4a-pre-ps-gz-154) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4a/) | p. 286, line 8 | wording | The Gray code generation is said to start with 00...0. | (observed) |
| [`all4a-pre.ps.gz:155`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#all4a-pre-ps-gz-155) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4a/) | p. 286, in Algorithm G | algorithm | Algorithm G is amended to keep an odd parity bit a_{-1} (suggested by G. Rote), with display (14) and steps G1, G3, G4 changed to match. | (observed) |
| [`all4a-pre.ps.gz:156`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#all4a-pre-ps-gz-156) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4a/) | p. 286, corrections to that amendment | algorithm | Correction to the previous amendment of Algorithm G: the parity bit is even, (14) becomes a_{-1} = a_{n-1}, and step G1 simply zeros a_j for -1 <= j < n. | (observed) |
| [`all4a-pre.ps.gz:371`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#all4a-pre-ps-gz-371) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4a/) | p. 679, line 1 of answer 8 | answer | Answer 8 names the parity bit a_{-1} at the right, matching the amended Algorithm G. | (provisional) |
| [`all4a-pre.ps.gz:372`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#all4a-pre-ps-gz-372) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4a/) | p. 679, in answer 10 | history | In answer 10, Arima's Shuki Sanpo is cited as volume 2 (1769), pages 20-21, and a phrase about a number of steps is dropped. | (provisional) |
| [`all4a-pre.ps.gz:373`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#all4a-pre-ps-gz-373) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4a/) | p. 679, new penultimate paragraph for answer 10 | history | A new paragraph in answer 10 reports A. M. Hinz's discovery that G. C. Lichtenberg published similar results on the ring puzzle in 1769. | (provisional) |
| [`all4a-pre.ps.gz:374`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#all4a-pre-ps-gz-374) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4a/) | p. 679, replacement for final paragraph of answer 10 | history | The final paragraph of answer 10 is replaced by a history of the Chinese ring puzzle: Pacioli (c. 1500), Cardano (1550), and Wallis (1693), citing Heeffer and Hinz (2017). | (provisional) |
| [`err4f2.textxt:75`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-75) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 78, line 3 of answer 17 | wording | Answer 17 (Karnaugh map): "coordinates" becomes "coordinate positions". | (observed) |
| [`err4f2.textxt:77`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-77) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 80, line 1 | cross-ref | Answer 25: placeholder 7.1-00 resolved to exercise 7.1.3-3. | (observed) |
| [`err4f2.textxt:78`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-78) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 80, line 6 | math | Answer 25: the extremal p is characterised by 2^{floor(lg p)+1} - p = ceil(2^t/3), not p = ceil(2^t/3). | (observed) |
| [`err4f2.textxt:79`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-79) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 80, last line of answer 25 | bibliography | Answer 25 extended: the analogous bound ceil(m^t/(m^2-1)) for modular m-ary Gray codes, also for reflected ones when m is even, with van Zanten and Suparta (2003) references. | (observed) |
| [`err4f2.textxt:80`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-80) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 81, line 3 of answer 30 | math | Answer 30 (in-place Gray permutation of an array): subscript b_{j+l+1} corrected to b_{j+2^l}. | (observed) |
| [`err4f2.textxt:81`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-81) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 81, in answer 30 | notation | Answer 30: AND written with the bitwise operator in lines 11 and 13, and placeholder 7.1-00 resolved to 7.1.3-79. | (observed) |
| [`err4f2.textxt:82`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-82) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 81, in step Q2 of answer 30 | algorithm | Step Q2 of answer 30's algorithm restated as a while loop. | (observed) |
| [`err4f2.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-12) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 4, line 16 | cross-ref | The placeholder reference "7.1-00" (on computing the inverse Gray function) is resolved to exercise 7.1.3-117. | (observed) |
| [`err4f2.textxt:13`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-13) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 4, replacement for {\eq(12)} | notation | Eq. (12) for the reflected Gray code Gamma_n^R is restated as Gamma_n XOR 1 followed by n-1 zeros, with the short form 10^{n-1}. | (observed) |
| [`err4f2.textxt:14`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-14) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 5, just before the footnote | notation | Adds a bracketed remark distinguishing the repetition exponent in (1^{j+1})_2 from the power 2^{j+1} in the same formula. | (observed) |
| [`err4f2.textxt:15`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-15) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 6, line 4 | cross-ref | Placeholder reference to the ruler function, 7.1-(00), resolved to equation 7.1.3-(44). | (observed) |
| [`err4f2.textxt:33`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-33) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 29, last line of exercise 17 | wording | Exercise 17 (Karnaugh map): "changes" made precise as "position changes". | (observed) |
| [`err4f2.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f2-textxt-36) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f2/) | p. 31, replacement for line 4 of exercise 29 | math | Exercise 29 (average numerical error of Gray-coded transmission): the averaged quantity is corrected to \|g^{-1}(g(k) XOR p) - k\| over 0 <= k < 2^n, normalised by 2^n. | (observed) |
| [`err4f7.textxt:175`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/errata/#err4f7-textxt-175) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/works/v4f7/) | p. 183, replacement for answer {109(a)} | answer | Replaces answer 109(a) with a corrected parity argument on the reflected Gray code that relates labels at positions differing by 2^(n-1)+2^(n-2). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/classifications/wikipedia/) | [`en:Gray_code`](https://en.wikipedia.org/wiki/Gray_code) | exact match | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (article exists, Wikidata Q332772); title and scope judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/classifications/wikidata/) | [`Q332772`](https://www.wikidata.org/wiki/Q332772) | exact match | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) wikibase_item of en:Gray_code; title and scope judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/classifications/oeis/) | [`A003188`](https://oeis.org/A003188) | close match | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row A003188; decimal values of the Gray images g(n); the sequence, not the listing |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/classifications/oeis/) | [`A006068`](https://oeis.org/A006068) | related | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row A006068; the inverse Gray function |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-88/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | related | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05C45 'Eulerian and Hamiltonian graphs'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
