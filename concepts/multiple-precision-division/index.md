# Multiple-precision division: one quotient digit

> Division of a radix-b partial dividend by an n-digit divisor reduces to estimating and correcting one quotient digit. The contract here is the bounded digit step underlying the 2026 corrections, not a complete reconstruction of Algorithm D.

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/multiple-precision-division/

Concept `multiple-precision-division`, type problem.

# Multiple-precision division: one quotient digit

Division of a radix-b partial dividend by an n-digit divisor reduces to estimating and correcting one quotient digit. The contract here is the bounded digit step underlying the 2026 corrections, not a complete reconstruction of Algorithm D.

- **Record**: `multiple-precision-division` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/multiple-precision-division.toml))
- **Type**: problem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/works/v2/4/), p. 271; provisional): Let b\>=2 and n\>=2 be integers. Write v=sum(v_i\*b^i,i=0..n-1), with 0\<=v_i\<b and v_{n-1}\>0; write u=sum(u_i\*b^i,i=0..n), with radix-b digits. Require 0\<=u\<b\*v. The exact quotient digit q=floor(u/v) lies in 0..b-1, and the remainder r=u-q\*v satisfies 0\<=r\<v.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt): 0<=q<=b-1 and 0<=r<v in every case
- **assumption** ([v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/works/v2/4/), p. 271; observed): Normalized divisors satisfy a=v_{n-1}\>=floor(b/2). This is the hypothesis used for the uniform trial-quotient error bound; it does not require b to be even.
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14)

### How it works

- **method** ([v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/works/v2/4/), p. 272; provisional): Given an upper estimate h\>=q, cap it at b-1 and form R=u-h\*v. While R\<0, decrease h by one and increase R by v. On termination h=q and R=r. This is a directly derived correction scheme, not the complete published Algorithm D.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt): the capped subtract-and-correct loop ends at q and r in every case
- **invariant** ([v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/works/v2/4/), p. 272; provisional): The correction loop maintains u=h\*v+R and h\>=q. Its exit condition R\>=0 forces h=q: a larger h would make R\<0. The initial overestimate bound therefore bounds the number of corrections.
  Evidence: [`research/inventory/v2-division-estimates/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/LOG.md), derivations; [`research/inventory/v2-division-estimates/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-division-estimates/check.py); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt)

### Limitations

- **limitation** ([v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) [§4](https://spin-arb.github.io/knuth-fascicles/works/v2/4/), p. 272; observed): The freely available correction gives the exceptional change to D3, but does not supply every step, normalization operation, or whole-division complexity. Those details are not asserted here.
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/sources/#src-err2-textxt), 2.272 step D3 (26.05.14)

## Where it is treated

| How | Section |
|---|---|
| defined | v2 [§4.3.1 The Classical Algorithms](https://spin-arb.github.io/knuth-fascicles/works/v2/4.3.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → uses | [Leading-digit quotient estimate](https://spin-arb.github.io/knuth-fascicles/concepts/leading-digit-quotient-estimate/) | (provisional) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): errata 2.271-2.272 cluster re-read in sources/knuth/errata/err2.textxt (2.272 step D3 uses q-hat; that Algorithm D is the multiple-precision division algorithm is not stated in the freely available text, so not raised) |
| → uses | [Two-leading-digit quotient estimate](https://spin-arb.github.io/knuth-fascicles/concepts/two-leading-digit-quotient-estimate/) | (provisional) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): errata 2.271-2.272 cluster re-read in sources/knuth/errata/err2.textxt; the errata give (3) but do not apply it to Algorithm D, so not raised |
| ← approached by | [Leading-digit quotient estimate](https://spin-arb.github.io/knuth-fascicles/concepts/leading-digit-quotient-estimate/) | (provisional) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): errata 2.271-2.272 cluster re-read in sources/knuth/errata/err2.textxt (2.272 step D3 uses q-hat; the algorithm's subject is not stated in the freely available text, so not raised) |
| ← approached by | [Two-leading-digit quotient estimate](https://spin-arb.github.io/knuth-fascicles/concepts/two-leading-digit-quotient-estimate/) | (provisional) | [err2.textxt](https://spin-arb.github.io/knuth-fascicles/sources/#src-err2-textxt), 2.271 replacement cluster (26.05.14); second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): errata 2.271-2.272 cluster re-read in sources/knuth/errata/err2.textxt; the errata give (3) but do not apply it to Algorithm D, so not raised |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all2-prepre.ps.gz:172`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-172) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 272, lines 10 and 23 | math | On lines 10 and 23 the normalizing factor is corrected from floor(b(b-1)/v_{n-1}) to floor(b/(v_{n-1}+1)). | (observed) |
| [`all2-prepre.ps.gz:173`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-173) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 272, line 2 of step D3 | algorithm | In step D3 the test on the trial quotient becomes q-hat >= b instead of q-hat = b. | (observed) |
| [`all2-prepre.ps.gz:174`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-174) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 272, line -3 | math | The product of q-hat with the divisor is written with a leading zero digit, (0 v_{n-1}...v_1 v_0)_b. | (observed) |
| [`all2-prepre.ps.gz:175`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-175) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 273, in steps D4 and D6 | algorithm | In steps D4 and D6 a mistyped digit sequence u_{n+j}u_{j+n-1} is corrected to u_{j+n}u_{j+n-1}. | (observed) |
| [`all2-prepre.ps.gz:176`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-176) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 273, line 3 of step D6 | cross-ref | Step D6 adds a reference to exercise 22. | (observed) |
| [`all2-prepre.ps.gz:177`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-177) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 273, program line 041 | program | Program line 041 of the division program: q is corrected to q-hat. | (observed) |
| [`all2-prepre.ps.gz:178`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-178) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 273, program line 044 | program | Program line 044's comment becomes quotient >= b, matching step D3. | (observed) |
| [`all2-prepre.ps.gz:179`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-179) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 273, program line 046 | program | Program line 046: a subscript is corrected to u_{j+n-1}. | (observed) |
| [`all2-prepre.ps.gz:180`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-180) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 274, line 2 | program | An address U+B-1,2 is corrected to U+N-1,2. | (observed) |
| [`all2-prepre.ps.gz:181`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-181) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 275, line 19 | program | A running-time count is corrected from 106 to 111 cycles. | (observed) |
| [`all2-prepre.ps.gz:188`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-188) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 282, line 2 of exercise 20 | exercise | Exercise 20 adds the condition q-hat < b. | (observed) |
| [`all2-prepre.ps.gz:189`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-189) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 282, replacement for line 2 of exercise 23 | math | Line 2 of exercise 23 is replaced by a chain of inequalities bounding v floor(b/(v+1)) between floor(b/2) and b. | (observed) |
| [`all2-prepre.ps.gz:437`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-437) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 625, replacement for answer 23 | answer | Answer 23 is replaced by a proof of the bounds on v floor(b/(v+1)). | (observed) |
| [`all2-prepre.ps.gz:438`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-438) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 626, replacement for lines 1--5 of answer 25 | program | Lines 1-5 of answer 25 are replaced by a MIX normalization sequence that handles v_{n-1} = b-1 and v_{n-1} = 0, with later lines renumbered. | (provisional) |
| [`err2-2e.ps.gz:226`](https://spin-arb.github.io/knuth-fascicles/errata/#err2-2e-ps-gz-226) | v2e2 | p. 258, first three lines of step D3 | algorithm | The first lines of step D3 of Algorithm D (long division) are replaced: compute the trial quotient and remainder from the leading digits, then test against the second divisor digit and correct, repeating while the remainder is small. | (observed) |
| [`err2-2e.ps.gz:227`](https://spin-arb.github.io/knuth-fascicles/errata/#err2-2e-ps-gz-227) | v2e2 | p. 260, line -6 | new-text | When the radix is small enough that b^2 fits in a word, multiprecision division can be speeded up by not normalising the digits of intermediate results. | (observed) |
| [`err2-2e.ps.gz:238`](https://spin-arb.github.io/knuth-fascicles/errata/#err2-2e-ps-gz-238) | v2e2 | p. 268, new exercise | new-exercise | New exercise 41: exact division when the remainder is known to be zero saves about 75 percent of Algorithm D's work. | (observed) |
| [`err2-2e.ps.gz:571`](https://spin-arb.github.io/knuth-fascicles/errata/#err2-2e-ps-gz-571) | v2e2 | p. 584, new answer | answer | New answer 41: exact division computing the high half by ordinary division and the low half by a 2-adic method. | (observed) |
| [`err2.textxt:47`](https://spin-arb.github.io/knuth-fascicles/errata/#err2-textxt-47) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 272, line 2 of step D3 | algorithm | Step D3 gains an odd-radix case: if b is odd and the trial quotient is b+2, set it to b-1 before the usual test. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [Volume 2 quotient estimates](https://spin-arb.github.io/knuth-fascicles/research/inventory/v2-division-estimates/) | `research/inventory/v2-division-estimates/` | 1 observation, 1 counterexample, 1 operation | – |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) Radix representation; digital problems | related | (observed) | [`inventory/vocabularies/msc2020/codes.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv:) 'Radix representation; digital problems'; subject match is editorial; match strength is a classification judgement; second reading 2026-12-08: disagree, 11A63 (number theory: radix representation, digital problems) does not contain a multiple-precision division step; broadMatch overstates. Recommend relatedMatch to 11A63 and a broadMatch to 65Y04 (Numerical algorithms for computer arithmetic), which floating-point-rounding already uses; not edited (not a mechanical correction) ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)); settled 2026-12-08, [`research/crosswalk/contested-placements:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/contested-placements:) corrected broadMatch -> relatedMatch: code, label and description 'Radix representation; digital problems \{For metric results, see 11K16\}' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); the objection holds against containment (a number-theory class of digit problems does not contain the record's subject, estimating and correcting one quotient digit of a multiple-precision division) but the record works throughout on radix-b digit expansions of u and v (err2.textxt 2.271 cluster, 26.05.14), so association holds, as the 2026-12-08 reader recommended; two readers |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`65Y04`](https://zbmath.org/classification/?q=cc%3A65Y04) Numerical algorithms for computer arithmetic, etc. | broader external class | (observed) | code, label and description 'Numerical algorithms for computer arithmetic, etc. (See also 68M07)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); recommended by the 2026-12-08 second reading ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) and adopted by settled 2026-12-08, [`research/crosswalk/contested-placements`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/contested-placements) after reading err2.textxt 2.271-2.272 (26.05.14): the class is the subject of algorithms for computer arithmetic and contains the record's subject, estimating and correcting one quotient digit of a multiple-precision division; floating-point-rounding already sits there; two readers; match strength is a classification judgement |
