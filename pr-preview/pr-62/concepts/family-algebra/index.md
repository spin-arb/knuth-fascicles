# Family algebra (join, meet, delta of set families)

> Operations on finite families of finite sets that ZDDs implement: union, intersection, difference and symmetric difference (OR, AND, BUTNOT, XOR on ZDDs) and three new constructions, join {a union b}, meet {a intersect b} and delta {a xor b}, with the empty family, the unit family {emptyset} and the

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/concepts/family-algebra/

Concept `family-algebra`, type notation.

# Family algebra (join, meet, delta of set families)

Operations on finite families of finite sets that ZDDs implement: union, intersection, difference and symmetric difference (OR, AND, BUTNOT, XOR on ZDDs) and three new constructions, join {a union b}, meet {a intersect b} and delta {a xor b}, with the empty family, the unit family {emptyset} and the elementary families e_j.

- **Record**: `family-algebra` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/family-algebra.toml))
- **Type**: notation
- **Aliases**: join, meet, delta, e_j, orthogonal families

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/works/pf1b/) [§7.1.4, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/works/pf1b/7.1.4/exercises/), p. 70 (draft pagination); observed): Empty family (ZDD FALSE), unit family {emptyset} (ZDD TRUE), elementary families e_j = {{j}} (a node branching on j with LO = FALSE, HI = TRUE); union, intersection, difference, symmetric difference via OR, AND, BUTNOT, XOR; join f join g = {a union b}, meet {a intersect b}, delta {a symmetric-difference b}, all commutative and associative (exercise 203).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/sources/#src-fasc1b-ps-gz) p.70

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/works/pf1b/7.1.4/), p. 51 (draft pagination); observed): A five-letter word as a set of letter-position variables, written f1 join u2 join n3 join n4 join y5, replaces a 130-variable minterm; family algebra builds collections of words and fragments (exercise 222).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/sources/#src-fasc1b-ps-gz) p.51
- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/works/pf1b/7.1.4/), p. 53 (draft pagination); observed): The minimal solutions 100 and 011 of x1 OR (x2 AND x3) are written e1 and e2 join e3.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/sources/#src-fasc1b-ps-gz) p.53

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/works/pf1b/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/concepts/zero-suppressed-decision-diagram/) | (observed) | pf1b p.51 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/concepts/prime-implicant/) | (observed) | pf1b p.53 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/concepts/zero-suppressed-decision-diagram/) | (observed) | pf1b p.51 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/classifications/msc2020/) | [`05A18`](https://zbmath.org/classification/?q=cc%3A05A18) Partitions of sets | related | (provisional) | code and label 'Partitions of sets' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-62/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (provisional) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
