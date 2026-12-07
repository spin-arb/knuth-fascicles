# Greatest common divisor

> Nonnegative common-divisor measure underlying the gcd algorithm family. The documented programming convention extends gcd(0,0) to zero.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/greatest-common-divisor/

Concept `greatest-common-divisor`, type mathematical-object.

# Greatest common divisor

Nonnegative common-divisor measure underlying the gcd algorithm family. The documented programming convention extends gcd(0,0) to zero.

- **Record**: `greatest-common-divisor` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/greatest-common-divisor.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** (`unknown`; provisional): For integers p,q not both zero, gcd(p,q) is the largest positive integer dividing both; signs do not matter. The programming extension is gcd(0,0)=0.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 39-64; implementation statement, not a located reading of Knuth

### Results

- **theorem** (`unknown`; provisional): For positive x,y and nonnegative i,j with x,y odd, gcd(2^i\*x,2^j\*y)=2^min(i,j)\*gcd(x,y). More generally, removing a factor 2 from one operand preserves gcd when the other operand is odd.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 78-104; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text
- **theorem** (`unknown`; provisional): For integers x,y, gcd(x,y)=gcd(x-y,y)=gcd(x,y-x). For unequal positive odd x,y, gcd(x,y)=gcd(|x-y|/2^k,min(x,y)), where k is the exponent of 2 dividing |x-y|.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 85-100; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text
- **formula** (`unknown`; provisional): gcd(p,0)=gcd(0,p)=gcd(p,p)=|p|. Coprime means gcd(p,q)=1.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 51-59; implementation statement, not a located reading of Knuth
- **formula** (`unknown`; provisional): For nonzero integers p,q, lcm(p,q)=|(p/gcd(p,q))\*q|; if either input is zero the implementation returns zero. Divide before multiplying to reduce intermediate overflow, but the final nonnegative result may still be unrepresentable.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 194-259; implementation statement, not a located reading of Knuth
- **proof** (`unknown`; provisional): Every common divisor of odd x,y is odd. After extracting 2^min(i,j), any remaining power of 2 in just one operand cannot divide the odd operand; the common odd divisors remain unchanged.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 78-104; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text
- **proof** (`unknown`; provisional): A divisor divides x and y exactly when it divides x-y and y. Their odd common divisors also divide the odd part of x-y; exchanging operands preserves the set of divisors.
  Evidence: [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-apache-arithmetic-utils-509c72c) ArithmeticUtils.java lines 85-100; independent derivation from the cited implementation, checked in [`research/inventory/v2-gcd-condensation/tools/check_math.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-gcd-condensation/tools/check_math.py); not asserted as Knuth text

## Where it is treated

| How | Section |
|---|---|
| occurs | v2 [§4.5.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/v2/4.5.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Binary gcd algorithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/binary-gcd-algorithm/) | (provisional) | [apache-arithmetic-utils-509c72c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-apache-arithmetic-utils-509c72c) lines 39-64 and 78-104 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err2.textxt:56`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/errata/#err2-textxt-56) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/v2/) | p. 354, replacement for exercise 11 | exercise | Exercise 11 is replaced: probability that gcd of two random integers is at most 3, and the average gcd. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [Investigation log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/research/inventory/v2-gcd-condensation/) | `research/inventory/v2-gcd-condensation/` | 2 observation, 1 operation, 1 obstruction | 2 |

## Classifications

No external classifications recorded yet.
