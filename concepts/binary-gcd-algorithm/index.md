# Binary gcd algorithm

> Gcd computation by removing powers of two and subtracting odd operands. Apache Commons Numbers explicitly identifies its signed-word implementation as a modification of TAOCP section 4.5.2 Algorithm B; the details below describe that implementation and derived mathematics, not a transcription of Knu

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/binary-gcd-algorithm/

Concept `binary-gcd-algorithm`, type algorithm.

# Binary gcd algorithm

Gcd computation by removing powers of two and subtracting odd operands. Apache Commons Numbers explicitly identifies its signed-word implementation as a modification of TAOCP section 4.5.2 Algorithm B; the details below describe that implementation and derived mathematics, not a transcription of Knuth.

- **Record**: `binary-gcd-algorithm` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/binary-gcd-algorithm.toml))
- **Type**: algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** (`unknown`; provisional): For w=32 or 64 and signed w-bit inputs p,q, return gcd(|p|,|q|) as a nonnegative signed w-bit integer, including zero for (0,0); raise overflow if the mathematical answer is 2^(w-1).
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 39-64, 111-141; implementation statement, not a located reading of Knuth; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): Apache file re-read at the cited lines (bytes and SHA-256 match the registry); own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt): overflow occurs for exactly the three listed pairs, (0,0) alone returns 0

### How it works

- **method** (`unknown`; provisional): For positive magnitudes x,y, extract s=min(v2(x),v2(y)) and remove all powers of two from each operand; v2(z) is the exponent of 2 dividing nonzero z. While the resulting odd operands differ, replace the larger by the odd part of their positive difference. At equality return 2^s times either operand. Handle zero inputs before computing v2.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 66-110; implementation statement, not a located reading of Knuth; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): Apache file re-read at the cited lines (bytes and SHA-256 match the registry); own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt): replacement of the larger magnitude by the odd part of the difference matches the Java trace step by step
- **method** (`unknown`; provisional): For unequal negative odd a,b, let d=a-b. Simultaneously replace (a,b) by (-|d|,max(a,b)), then divide a by its largest power-of-two factor using arithmetic right shift. This is the negative-magnitude representation of odd subtraction; it uses no general division or remainder.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 85-101, 170-191; implementation statement, not a located reading of Knuth; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): Apache file re-read at the cited lines (bytes and SHA-256 match the registry) (lines 93-95, 177-178); own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt)
- **construction** (`unknown`; provisional): Use a=-|p| and b=-|q|. For nonzero a,b, compute s=min(ctz(a),ctz(b)) and arithmetic-shift each by its own trailing-zero count. In two’s-complement representation ctz(-z)=v2(z) for z\>0, including z=2^(w-1).
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 68-84; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt): ctz(-z)=v2(z) for every 0<z<=2^(w-1)
- **invariant** (`unknown`; provisional): In the odd-operand loop, a,b are strictly negative odd integers and 2^s\*gcd(-a,-b)=gcd(|p|,|q|). The exponent s is constant. The mathematical answer may be held as its negative even when its positive form is unrepresentable.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 66-109; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt): a,b negative odd and 2^s*gcd(-a,-b)=gcd(|p|,|q|) at every iteration

### Results

- **proof** (`unknown`; provisional): The gcd identities preserve the invariant. Equality implies gcd(-a,-b)=-a; restoring 2^s therefore gives the original gcd. A zero difference is handled before any trailing-zero shift, so zero never enters the odd-operand loop.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 85-109, 170-199; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt): no zero reaches a trailing-zero shift; restoring 2^s gives the gcd
- **proof** (`unknown`; provisional): For positive unequal odd magnitudes x\>y, the replaced operand z=(x-y)/2^v2(x-y) satisfies 0\<z\<x/2. Thus the product of the two positive operands decreases by more than a factor of two per iteration and cannot decrease indefinitely.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 85-101; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt): 0<z<x/2 and the operand product more than halves at every iteration

### Cost and measurements

- **cost** (`unknown`; provisional): For nonzero inputs with magnitudes of at most n bits (n\>=1), there are fewer than 2n odd-subtraction iterations: the initial positive product is below 2^(2n), and each iteration more than halves it. With linear-time n-bit subtraction, comparison and shifts, this gives O(n^2) bit operations and O(n) bits of state; fixed-word instruction costs are a different model.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 78-104; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt): iterations < 2n for n-bit magnitudes (observed maximum w-2 for w-bit inputs, so the bound holds with room)

### Examples

- **example** (`unknown`; provisional): For magnitudes 1764 and 868, s=2 gives odd pair (441,217). Successive unordered pairs may be (7,217),(105,7),(49,7),(21,7),(7,7), yielding 4\*7=28.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 78-104; arithmetic example independently calculated; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): recomputed trace (441,217),(7,217),(105,7),(49,7),(21,7),(7,7) and 4*7=28 (data/gcd-examples.txt)

### Limitations

- **limitation** (`unknown`; provisional): Taking the positive absolute value first can overflow on -2^(w-1). Keeping all magnitudes negative avoids that problem. Two negative odd loop operands lie between -2^(w-1)+1 and -1, so their difference and its negation fit signed w-bit arithmetic.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 68-71, 86-98; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt): delta and -delta stay in signed w-bit range in every iteration
- **limitation** (`unknown`; provisional): Let L=2^(w-1). A nonnegative result is unrepresentable exactly for input pairs (-L,0),(0,-L),(-L,-L). The test concerns the final gcd, not merely the presence of an input equal to -L; gcd(-L,2^(w-2))=2^(w-2) is representable.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 45-54, 105-109, 120-139, 187-191; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): Apache file re-read at the cited lines (bytes and SHA-256 match the registry) (javadoc lines 45-51, 120-125; checks 104-107, 187-190); own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt); gcd(-2^(w-1),2^(w-2))=2^(w-2) for w=32,64 (data/gcd-examples.txt)
- **limitation** (`unknown`; provisional): The integer and long overloads use different equality tests: int tests a!=b at the loop head; long tests a-b==0 inside the loop. The source attributes this to benchmark behavior. It supplies no machine-independent speed ranking or constant-time security guarantee.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 92, 166-181; implementation statement, not a located reading of Knuth; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): Apache file re-read at the cited lines (bytes and SHA-256 match the registry) (line 92; lines 166-175 including the benchmark comment at 170-173); own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt): both loop shapes return identical results

## Where it is treated

| How | Section |
|---|---|
| occurs | `v2:4.5.2:alg-B` (no unit record yet) |
| uses (unit record) | v2 [§4.5.2 The Greatest Common Divisor](https://spin-arb.github.io/knuth-fascicles/works/v2/4.5.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Greatest common divisor](https://spin-arb.github.io/knuth-fascicles/concepts/greatest-common-divisor/) | (provisional) | [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/sources/#src-apache-arithmetic-utils-509c72c) lines 39-64 and 78-104; second reading 2026-12-08 agrees ([`research/verify/v2-arithmetic-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader)): Apache file re-read at the cited lines (bytes and SHA-256 match the registry) (identifies the algorithm with Knuth 4.5.2 Algorithm B at lines 39-42, 113-116); own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all2-pre.ps.gz:81`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-pre-ps-gz-81) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 352, replacement for the paragraph that contains (61) | new-text | The paragraph containing (61) is replaced: Vallee's rigorous analysis of binary gcd led her to conjecture the formula (61) linking two constants, and Ian D. Morris later proved it, validating Brent's model. | (observed) |
| [`all2-pre.ps.gz:82`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-pre-ps-gz-82) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 355, replacement for exercise 31 | exercise | Exercise 31 is replaced by a research problem (HM46): prove or disprove the wild conjecture in answer 25. | (observed) |
| [`all2-pre.ps.gz:83`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-pre-ps-gz-83) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 355, replacement for exercise 34 | exercise | Exercise 34 is replaced (HM44): rigorously prove that Brent's model describes binary gcd asymptotically (paired with the replaced answer 34 on p.645, same day). | (observed) |
| [`all2-pre.ps.gz:145`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-pre-ps-gz-145) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 645, replacement for answer 34 | answer | Answer 34 is replaced: Ian D. Morris (2016) resolved the problem with dynamical-systems methods, so binary gcd has been analysed rigorously in two ways. | (observed) |
| [`all2-pre.ps.gz:147`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-pre-ps-gz-147) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 645, line -2 | typo | "simulated odd operand" becomes "simulated even operand" on line -2 of p.645. | (provisional) |
| [`all2-pre.ps.gz:148`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-pre-ps-gz-148) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 646, line 1 of answer 39 | math | Answer 39 (after Penk) adds the assumption that u and v are positive. | (observed) |
| [`all2-pre.ps.gz:149`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-pre-ps-gz-149) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 646, line -2 of answer 39 | bibliography | A citation in answer 39 gives the journal's full title and page range. | (observed) |
| [`all2-prepre.ps.gz:218`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-218) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 348, line 12 | typo | "of the Algorithm B's behavior" loses its article. | (observed) |
| [`all2-prepre.ps.gz:221`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-221) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 352, line 2 after (60) | history | The remark that some work was in progress is deleted. | (observed) |
| [`all2-prepre.ps.gz:222`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-222) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 352, line 2 after (61) | history | A sentence is added: Vallee has analyzed Algorithm B rigorously with dynamical methods (Algorithmica 22, 1998). | (observed) |
| [`all2-prepre.ps.gz:456`](https://spin-arb.github.io/knuth-fascicles/errata/#all2-prepre-ps-gz-456) | [v2](https://spin-arb.github.io/knuth-fascicles/works/v2/) | p. 645, new answer | answer | New answer 34 reports Vallee's rigorous analysis of Algorithm B (Algorithmica 22, 1998), not yet reconciled with Brent's model. | (observed) |
| [`err2-2e.ps.gz:279`](https://spin-arb.github.io/knuth-fascicles/errata/#err2-2e-ps-gz-279) | v2e2 | p. 323, line 26 | math | Operation counts are corrected, giving a total of 13n + 8. | (observed) |
| [`err2-2e.ps.gz:280`](https://spin-arb.github.io/knuth-fascicles/errata/#err2-2e-ps-gz-280) | v2e2 | p. 323, new material to precede line -10 | history | The binary gcd algorithm may have been known in ancient China: the Nine Chapters on Arithmetic describes a related procedure. | (observed) |
| [`err2-2e.ps.gz:288`](https://spin-arb.github.io/knuth-fascicles/errata/#err2-2e-ps-gz-288) | v2e2 | p. 339, new exercise | new-exercise | New exercise 37 (Brent and Kung): a binary gcd variant suited to hardware, avoiding the sign test of u - v. | (observed) |
| [`err2-2e.ps.gz:590`](https://spin-arb.github.io/knuth-fascicles/errata/#err2-2e-ps-gz-590) | v2e2 | p. 598, replacement for answer 28 | answer | Answer 28 is replaced by J. O. Shallit's solution on the number of subtraction steps of Algorithm B. | (observed) |
| [`err2-2e.ps.gz:592`](https://spin-arb.github.io/knuth-fascicles/errata/#err2-2e-ps-gz-592) | v2e2 | p. 599, new paragraph for end of answer 34 | answer | A possibly faster binary gcd algorithm is cited (Sorenson 1994; Shallit and Sorenson 1994). | (provisional) |
| [`err2-2e.ps.gz:595`](https://spin-arb.github.io/knuth-fascicles/errata/#err2-2e-ps-gz-595) | v2e2 | p. 599, new answer | answer | New answer 37: bounds on the Brent-Kung binary gcd variant's iterations. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [Investigation log](https://spin-arb.github.io/knuth-fascicles/research/inventory/v2-gcd-condensation/) | `research/inventory/v2-gcd-condensation/` | 2 observation, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv:68Q25`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv:68Q25) (Analysis of algorithms and problem complexity); classification judgement for the invariant and bit-cost analysis |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q622328`](https://www.wikidata.org/wiki/Q622328) | exact match | (provisional) | Wikidata item 'binary GCD algorithm' (algorithm that computes the greatest common divisor of two integers using only arithmetic shifts, comparisons, and subtraction), enwiki sitelink en:Binary_GCD_algorithm, fetched from Special:EntityData rev 2569292373 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Binary_GCD_algorithm`](https://en.wikipedia.org/wiki/Binary_GCD_algorithm) | exact match | (provisional) | enwiki sitelink of Wikidata Q622328 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
