# Two-leading-digit quotient estimate

> Using three dividend digits and two divisor digits tightens a normalized one-digit quotient estimate to an error of at most one.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/two-leading-digit-quotient-estimate/

Concept `two-leading-digit-quotient-estimate`, type technique.

# Two-leading-digit quotient estimate

Using three dividend digits and two divisor digits tightens a normalized one-digit quotient estimate to an error of at most one.

- **Record**: `two-leading-digit-quotient-estimate` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/two-leading-digit-quotient-estimate.toml))
- **Type**: technique

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/4/), p. 271; provisional): Compute R=u-H\*v. If R\<0, replace (H,R) by (H-1,R+v); otherwise keep it. At most one correction yields the exact quotient and remainder under the stated hypotheses.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt): one correction always suffices

### Results

- **formula** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/4/), p. 271; observed): Under b\>=2, n\>=2, 0\<=u\<b\*v and v_{n-1}\>=floor(b/2), set H=floor((u_n\*b^2+u_{n-1}\*b+u_{n-2})/(v_{n-1}\*b+v_{n-2})). Then H-1\<=q\<=H, where q=floor(u/v).
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14)
- **proof** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/4/), p. 271; provisional): Let C=b^(n-2) and d=floor(v/C). Then d\*C\<=v\<(d+1)\*C and H=floor(u/(d\*C)), giving q\<=H\<q+1+(q+1)/d. Since d\>=b\*floor(b/2)\>=b and q+1\<=b, H\<q+2; therefore H\<=q+1.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt): H=floor(u/(d*C)) and d>=b in every normalized case

### Examples

- **example** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/4/), p. 271; provisional): For the radix-3 example u=45 and v=16, H=floor(15/5)=3, while q=2. Thus the error-one bound is attained; one correction changes remainder -3 to 13.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): recomputed H=3, q=2, remainder -3 -> 13 (data/qhat-examples.txt)

### Limitations

- **limitation** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/4/), p. 271; observed): This tighter estimate needs an additional leading dividend and divisor digit. The errata do not provide a machine-cost comparison with the one-leading-digit method; no speed advantage is asserted.
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14)

## Where it is treated

| How | Section |
|---|---|
| defined | v2 [§4.3.1 The Classical Algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/4.3.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Leading-digit quotient estimate](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/leading-digit-quotient-estimate/) | (observed) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14) |
| → applied-to | [Multiple-precision division: one quotient digit](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/multiple-precision-division/) | (provisional) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): errata 2.271-2.272 cluster re-read in sources/knuth/errata/err2.textxt; the errata give (3) but do not apply it to Algorithm D, so not raised |
| ← uses (from) | [Multiple-precision division: one quotient digit](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/multiple-precision-division/) | (provisional) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): errata 2.271-2.272 cluster re-read in sources/knuth/errata/err2.textxt; the errata give (3) but do not apply it to Algorithm D, so not raised |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err2.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err2-textxt-45) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v2/) | p. 271, replacement for the bottom eight lines | new-text | A new Theorem B bounds the trial quotient by q+3 for normalized divisors in any radix, with an equality case for odd radix, and a three-digit variant is added. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [Volume 2 quotient estimates](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/v2-division-estimates/) | `research/inventory/v2-division-estimates/` | 1 observation, 1 counterexample, 1 operation | – |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) Radix representation; digital problems | related | (observed) | [`inventory/vocabularies/msc2020/codes.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv:) 'Radix representation; digital problems'; subject match is editorial; match strength is a classification judgement; second reading 2026-12-08: disagree, 11A63 (number theory: radix representation, digital problems) does not contain a multiple-precision division step; broadMatch overstates. Recommend relatedMatch to 11A63 and a broadMatch to 65Y04 (Numerical algorithms for computer arithmetic), which floating-point-rounding already uses; not edited (not a mechanical correction) ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)); settled 2026-12-08, [`research/crosswalk/contested-placements:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/contested-placements:) corrected broadMatch -> relatedMatch: code, label and description 'Radix representation; digital problems \{For metric results, see 11K16\}' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); the objection holds against containment (a number-theory class of digit problems does not contain the record's subject, the sharper trial quotient of err2.textxt 2.271 eq. (3), a computer-arithmetic step) but the record works throughout on radix-b digit expansions of u and v (err2.textxt 2.271 cluster, 26.05.14), so association holds, as the 2026-12-08 reader recommended; two readers |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`65Y04`](https://zbmath.org/classification/?q=cc%3A65Y04) Numerical algorithms for computer arithmetic, etc. | broader external class | (observed) | code, label and description 'Numerical algorithms for computer arithmetic, etc. (See also 68M07)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); recommended by the 2026-12-08 second reading ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) and adopted by settled 2026-12-08, [`research/crosswalk/contested-placements`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/contested-placements) after reading err2.textxt 2.271-2.272 (26.05.14): the class is the subject of algorithms for computer arithmetic and contains the record's subject, the sharper trial quotient of err2.textxt 2.271 eq. (3), a computer-arithmetic step; floating-point-rounding already sits there; two readers; match strength is a classification judgement |
