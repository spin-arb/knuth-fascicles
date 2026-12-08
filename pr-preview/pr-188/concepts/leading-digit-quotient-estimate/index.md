# Leading-digit quotient estimate

> Dividing the top two dividend digits by the top divisor digit gives an upper estimate of one quotient digit. Under normalization the overestimate is at most three, with a sharper bound for even radices.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/leading-digit-quotient-estimate/

Concept `leading-digit-quotient-estimate`, type technique.

# Leading-digit quotient estimate

Dividing the top two dividend digits by the top divisor digit gives an upper estimate of one quotient digit. Under normalization the overestimate is at most three, with a sharper bound for even radices.

- **Record**: `leading-digit-quotient-estimate` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/leading-digit-quotient-estimate.toml))
- **Type**: technique

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/4/), p. 272; observed): The 2026 correction to D3 first handles b odd and h=b+2 by setting h=b-1; the previous test is used in the other cases.
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-err2-textxt), 2.272 step D3 (26.05.14)

### Results

- **theorem** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/4/), p. 271; provisional): The estimate never undershoots: q\<=h. This requires only a\>0, not normalization.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt): q<=h in every case, normalized or not; errata 2.271 replacement proof of Theorem A assumes only v_(n-1)>0, but the statement of Theorem A is not in the freely available text
- **formula** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/4/), p. 271; observed): For b\>=2, n\>=2, n-digit v\>0 and 0\<=u\<b\*v, let a=v_{n-1} and q=floor(u/v). The estimate is h=floor((u_n\*b+u_{n-1})/a)=floor(u/(a\*b^(n-1))).
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14)
- **proof** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/4/), p. 271; provisional): Put B=b^(n-1). Since a\*B\<=v, dividing u by a\*B cannot produce a smaller integer quotient than dividing u by v. The nested floor identity floor(floor(u/B)/a)=floor(u/(a\*B)) identifies this quotient with h.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt): h=floor(u/(a*b^(n-1))) in every case
- **proof** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/4/), p. 272; provisional): The exceptional D3 replacement is exact: if h=b+2, h\<=q+3 and q\<=b-1 force q=b-1.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt): h=b+2 occurs only with b odd and q=b-1

### Cost and measurements

- **cost** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/4/), p. 272; provisional): Under normalization h-q\<=3, so the directly derived subtract-and-correct loop requires at most three decrements; when b is even the bound is two. These are correction counts, not a whole-division running-time claim.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt): at most three corrections, two for even b

### Limitations

- **limitation** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/4/), p. 271; provisional): Without normalization the constant error bound fails. In radix 10, u=189 and v=19 give q=9 but h=floor(18/1)=18, an overestimate of nine.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): recomputed q=9, h=18 (data/qhat-examples.txt); own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt): maximum unnormalized overestimate 15 in this range

## Where it is treated

| How | Section |
|---|---|
| defined | v2 [§4.3.1 The Classical Algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/4.3.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Multiple-precision division: one quotient digit](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/multiple-precision-division/) | (provisional) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): errata 2.271-2.272 cluster re-read in sources/knuth/errata/err2.textxt (2.272 step D3 uses q-hat; the algorithm's subject is not stated in the freely available text, so not raised) |
| → requires | [Theorem B (normalized trial-quotient error)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/theorem-4-3-1b/) | (observed) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14) |
| ← uses (from) | [Multiple-precision division: one quotient digit](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/multiple-precision-division/) | (provisional) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): errata 2.271-2.272 cluster re-read in sources/knuth/errata/err2.textxt (2.272 step D3 uses q-hat; that Algorithm D is the multiple-precision division algorithm is not stated in the freely available text, so not raised) |
| ← analysed by | [Theorem B (normalized trial-quotient error)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/theorem-4-3-1b/) | (observed) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14) |
| ← has variant | [Two-leading-digit quotient estimate](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/two-leading-digit-quotient-estimate/) | (observed) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err2.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err2-textxt-43) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/) | p. 271, replacement for {\eq(2)} and the next two lines | math | Equation (2) and its lead-in are restated: the trial quotient divides the two leading digits of u by the leading digit of v, assuming v_{n-1}>0. | (observed) |
| [`err2.textxt:44`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err2-textxt-44) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/) | p. 271, replacement for beginning of Theorem A's proof | math | The opening of Theorem A's proof is replaced by an inequality bounding the trial quotient below. | (observed) |
| [`err2.textxt:46`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err2-textxt-46) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/) | p. 272, replacement for the first six lines | new-text | The conclusion after Theorems A and B is rewritten: the trial quotient is never more than 3 in error whatever the radix. | (observed) |
| [`err2.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err2-textxt-47) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v2/) | p. 272, line 2 of step D3 | algorithm | Step D3 gains an odd-radix case: if b is odd and the trial quotient is b+2, set it to b-1 before the usual test. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [Volume 2 quotient estimates](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/v2-division-estimates/) | `research/inventory/v2-division-estimates/` | 1 observation, 1 counterexample, 1 operation | – |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) Radix representation; digital problems | related | (observed) | [`inventory/vocabularies/msc2020/codes.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv:) 'Radix representation; digital problems'; subject match is editorial; match strength is a classification judgement; second reading 2026-12-08: disagree, 11A63 (number theory: radix representation, digital problems) does not contain a multiple-precision division step; broadMatch overstates. Recommend relatedMatch to 11A63 and a broadMatch to 65Y04 (Numerical algorithms for computer arithmetic), which floating-point-rounding already uses; not edited (not a mechanical correction) ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)); settled 2026-12-08, [`research/crosswalk/contested-placements:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/contested-placements:) corrected broadMatch -> relatedMatch: code, label and description 'Radix representation; digital problems \{For metric results, see 11K16\}' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); the objection holds against containment (a number-theory class of digit problems does not contain the record's subject, the trial quotient digit q-hat of err2.textxt 2.271 eq. (2), a computer-arithmetic step) but the record works throughout on radix-b digit expansions of u and v (err2.textxt 2.271 cluster, 26.05.14), so association holds, as the 2026-12-08 reader recommended; two readers |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`65Y04`](https://zbmath.org/classification/?q=cc%3A65Y04) Numerical algorithms for computer arithmetic, etc. | broader external class | (observed) | code, label and description 'Numerical algorithms for computer arithmetic, etc. (See also 68M07)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); recommended by the 2026-12-08 second reading ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) and adopted by settled 2026-12-08, [`research/crosswalk/contested-placements`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/contested-placements) after reading err2.textxt 2.271-2.272 (26.05.14): the class is the subject of algorithms for computer arithmetic and contains the record's subject, the trial quotient digit q-hat of err2.textxt 2.271 eq. (2), a computer-arithmetic step; floating-point-rounding already sits there; two readers; match strength is a classification judgement |
