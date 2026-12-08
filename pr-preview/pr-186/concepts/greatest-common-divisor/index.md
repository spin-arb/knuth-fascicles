# Greatest common divisor

> Nonnegative common-divisor measure underlying the gcd algorithm family. The documented programming convention extends gcd(0,0) to zero.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/greatest-common-divisor/

Concept `greatest-common-divisor`, type mathematical-object.

# Greatest common divisor

Nonnegative common-divisor measure underlying the gcd algorithm family. The documented programming convention extends gcd(0,0) to zero.

- **Record**: `greatest-common-divisor` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/greatest-common-divisor.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** (`unknown`; provisional): For integers p,q not both zero, gcd(p,q) is the largest positive integer dividing both; signs do not matter. The programming extension is gcd(0,0)=0.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 39-64; implementation statement, not a located reading of Knuth; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): Apache file re-read at the cited lines (bytes and SHA-256 match the registry) (lines 39-40, 55-56)

### Results

- **theorem** (`unknown`; provisional): For positive x,y and nonnegative i,j with x,y odd, gcd(2^i\*x,2^j\*y)=2^min(i,j)\*gcd(x,y). More generally, removing a factor 2 from one operand preserves gcd when the other operand is odd.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 78-104; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt) (invariant 2^s*gcd of odd parts)
- **theorem** (`unknown`; provisional): For integers x,y, gcd(x,y)=gcd(x-y,y)=gcd(x,y-x). For unequal positive odd x,y, gcd(x,y)=gcd(|x-y|/2^k,min(x,y)), where k is the exponent of 2 dividing |x-y|.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 85-100; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt) (each odd-subtraction step preserves the gcd)
- **formula** (`unknown`; provisional): gcd(p,0)=gcd(0,p)=gcd(p,p)=|p|. Coprime means gcd(p,q)=1.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 51-59; implementation statement, not a located reading of Knuth; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): Apache file re-read at the cited lines (bytes and SHA-256 match the registry) (lines 52-54, 59); own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt)
- **formula** (`unknown`; provisional): For nonzero integers p,q, lcm(p,q)=|(p/gcd(p,q))\*q|; if either input is zero the implementation returns zero. Divide before multiplying to reduce intermediate overflow, but the final nonnegative result may still be unrepresentable.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 194-259; implementation statement, not a located reading of Knuth; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): Apache file re-read at the cited lines (bytes and SHA-256 match the registry) (lines 197, 216-219, 249-252); own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt) for nonzero pairs; lcm(2^16+1,2^16-1) and lcm(2^32+1,2^32-1) exceed the int and long ranges with gcd 1 (data/gcd-examples.txt)
- **proof** (`unknown`; provisional): Every common divisor of odd x,y is odd. After extracting 2^min(i,j), any remaining power of 2 in just one operand cannot divide the odd operand; the common odd divisors remain unchanged.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 78-104; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt)
- **proof** (`unknown`; provisional): A divisor divides x and y exactly when it divides x-y and y. Their odd common divisors also divide the odd part of x-y; exchanging operands preserves the set of divisors.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 85-100; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt)

## Where it is treated

| How | Section |
|---|---|
| occurs | v2 [§4.5.2 The Greatest Common Divisor](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v2/4.5.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Binary gcd algorithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/binary-gcd-algorithm/) | (provisional) | [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-apache-arithmetic-utils-509c72c) lines 39-64 and 78-104; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): Apache file re-read at the cited lines (bytes and SHA-256 match the registry) (identifies the algorithm with Knuth 4.5.2 Algorithm B at lines 39-42, 113-116); own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err2-2e.ps.gz:277`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err2-2e-ps-gz-277) | v2e2 | p. 318, line 5 | history | Aristotle hinted at Euclid's algorithm in his Topics. | (observed) |
| [`err2-2e.ps.gz:281`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err2-2e-ps-gz-281) | v2e2 | p. 325, line -11 | history | Algorithm X (extended Euclid) is traced to Aryabhata's Aryabhatiya, clarified by Bhaskara I. | (observed) |
| [`err2-2e.ps.gz:282`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err2-2e-ps-gz-282) | v2e2 | p. 327, line -14 | new-text | A reference to Cohen's computational number theory book, and a note that Euclid's algorithm extends to Gaussian integers and other rings. | (observed) |
| [`err2-2e.ps.gz:584`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err2-2e-ps-gz-584) | v2e2 | p. 592, line 1 of answer 4 | answer | A gcd expression in answer 4 is corrected. | (observed) |
| [`err2.textxt:56`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err2-textxt-56) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v2/) | p. 354, replacement for exercise 11 | exercise | Exercise 11 is replaced: probability that gcd of two random integers is at most 3, and the average gcd. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [Investigation log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/v2-gcd-condensation/) | `research/inventory/v2-gcd-condensation/` | 2 observation, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`11A05`](https://zbmath.org/classification/?q=cc%3A11A05) Multiplicative structure; Euclidean algorithm; greatest common divisors | broader external class | (provisional) | code and label 'Multiplicative structure; Euclidean algorithm; greatest common divisors' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: MSC2020 names greatest common divisors in this class's label |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/acm-ccs-2012/) | `10002950.10003714.10003715.10003721` | related | (provisional) | concept 'Mathematics of computing → Mathematical analysis → Numerical analysis → Number-theoretic computations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: number-theoretic computations |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikidata/) | [`Q131752`](https://www.wikidata.org/wiki/Q131752) | exact match | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Greatest common divisor' is about Q131752 ('greatest common divisor') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: the same mathematical object |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikidata/) | [`Q230848`](https://www.wikidata.org/wiki/Q230848) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Euclidean algorithm' is about Q230848 ('Euclidean algorithm') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: Euclidean algorithm, the computation the record's v2 4.5.2 occurrence belongs to |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikipedia/) | `en:Greatest common divisor` | exact match | (provisional) | article title confirmed as the enwiki sitelink of Q131752 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q131752 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
