# Theorem B (normalized trial-quotient error)

> The May 2026 replacement bounds the leading-digit trial quotient by q+3. Error three requires odd radix and an extreme quotient digit; a printed subscript ambiguity is retained and resolved only provisionally.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/theorem-4-3-1b/

Concept `theorem-4-3-1b`, type theorem.

# Theorem B (normalized trial-quotient error)

The May 2026 replacement bounds the leading-digit trial quotient by q+3. Error three requires odd radix and an extreme quotient digit; a printed subscript ambiguity is retained and resolved only provisionally.

- **Record**: `theorem-4-3-1b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-4-3-1b.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/4/), p. 271; observed): Assume b\>=2, n\>=2, 0\<=u\<b\*v, q=floor(u/v), a=v_{n-1}\>=floor(b/2), and h=floor(u/(a\*b^(n-1))). Then h\<=q+3.
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14)
- **theorem** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/4/), p. 271; provisional): If b is even then h\<=q+2. More generally, equality h=q+3 can occur only when b is odd, q=b-1, and the leading divisor digit a=(b-1)/2. The source prints v_1 in the last condition; the leading-digit interpretation is a provisional repair.
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14); [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): errata 2.271-2.272 cluster re-read in sources/knuth/errata/err2.textxt (statement and proof print v_1, the proof's (v_1+1)b^(n-1) and v_1 b^(n-1) fit only the leading digit); own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt): no even-b case exceeds q+2; every h=q+3 case has b odd, q=b-1 and v_(n-1)=(b-1)/2, while 639752 of 947364 such cases have the literal v_1 different from (b-1)/2; also h=q+3 never occurs for n=2 (needs b^(n-1)>=b+1)
- **proof** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/4/), p. 271; provisional): Let B=b^(n-1). Since u\<(q+1)\*v and v\<(a+1)\*B, h\<=u/(a\*B)\<q+1+(q+1)/a. With q+1\<=b and a\>=floor(b/2), the right side is \<=q+4, hence the integer h is \<=q+3. For even b, or for odd b with q\<b-1 or a\>floor(b/2), it is \<=q+3, giving h\<=q+2.
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14); [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt): h<q+1+(q+1)/a in every case

### Examples

- **example** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/4/), p. 271; provisional): The bound three is attained: b=3, n=3, u=45=(1200)_3 and v=16=(121)_3 yield q=2, remainder 13 and h=floor(5/1)=5=q+3. The leading digit is v_2=1 while v_1=2; thus the source condition literally naming v_1 is false for this example.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): recomputed q=2, r=13, h=5, v_2=1, v_1=2 (data/qhat-examples.txt)

### Limitations

- **limitation** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/4/), p. 271; observed): The errata theorem and parts of its proof alternate between v_{n-1} and v_1. They agree for two-digit divisors but not in general. This record does not silently promote the repaired subscript to an observed source assertion.
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14)

### History

- **history** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/4/), p. 271; observed): The replacement credits N. Kaludjerovic (2026). The old Appendix C index locates Theorem B at p.272; the new replacement is headed p.271, so both locations are retained with their distinct source contexts.
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14)

## Where it is treated

| How | Section |
|---|---|
| defined | v2 [§4.3.1 The Classical Algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/4.3.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Leading-digit quotient estimate](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/leading-digit-quotient-estimate/) | (observed) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14) |
| ← required by | [Leading-digit quotient estimate](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/leading-digit-quotient-estimate/) | (observed) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err2.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err2-textxt-45) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/) | p. 271, replacement for the bottom eight lines | new-text | A new Theorem B bounds the trial quotient by q+3 for normalized divisors in any radix, with an equality case for odd radix, and a three-digit variant is added. | (observed) |
| [`err2.textxt:49`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err2-textxt-49) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/) | p. 278, line 16 {(or thereabouts)} | history | Credit for the theorems is softened: variants of Theorems A and B were proved by earlier authors. | (observed) |
| [`err2.textxt:114`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err2-textxt-114) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v2/) | p. 735, the page number for Theorem 4.3.1B | index | The listed page for Theorem 4.3.1B changes from 272 to 271. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [Volume 2 quotient estimates](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/research/inventory/v2-division-estimates/) | `research/inventory/v2-division-estimates/` | 1 observation, 1 counterexample, 1 operation | – |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) Radix representation; digital problems | related | (observed) | [`inventory/vocabularies/msc2020/codes.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv:) 'Radix representation; digital problems'; subject match is editorial; match strength is a classification judgement; second reading 2026-12-08: disagree, 11A63 (number theory: radix representation, digital problems) does not contain a multiple-precision division step; broadMatch overstates. Recommend relatedMatch to 11A63 and a broadMatch to 65Y04 (Numerical algorithms for computer arithmetic), which floating-point-rounding already uses; not edited (not a mechanical correction) ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)); settled 2026-12-08, [`research/crosswalk/contested-placements:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/contested-placements:) corrected broadMatch -> relatedMatch: code, label and description 'Radix representation; digital problems \{For metric results, see 11K16\}' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); the objection holds against containment (a number-theory class of digit problems does not contain the record's subject, Theorem B's bound on the error of the trial quotient digit used by step D3 (err2.textxt 2.271, 2.272)) but the record works throughout on radix-b digit expansions of u and v (err2.textxt 2.271 cluster, 26.05.14), so association holds, as the 2026-12-08 reader recommended; two readers |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/classifications/msc2020/) | [`65Y04`](https://zbmath.org/classification/?q=cc%3A65Y04) Numerical algorithms for computer arithmetic, etc. | broader external class | (observed) | code, label and description 'Numerical algorithms for computer arithmetic, etc. (See also 68M07)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); recommended by the 2026-12-08 second reading ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) and adopted by settled 2026-12-08, [`research/crosswalk/contested-placements`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/contested-placements) after reading err2.textxt 2.271-2.272 (26.05.14): the class is the subject of algorithms for computer arithmetic and contains the record's subject, Theorem B's bound on the error of the trial quotient digit used by step D3 (err2.textxt 2.271, 2.272); floating-point-rounding already sits there; two readers; match strength is a classification judgement |
