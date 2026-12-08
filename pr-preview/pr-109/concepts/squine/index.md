# Squine (quadratic Bezier spline)

> A quadratic Bezier spline: a closed chain of conic sections defined by on-curve points and control points, digitizable piece by piece with Algorithm T.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/concepts/squine/

Concept `squine`, type mathematical-object.

# Squine (quadratic Bezier spline)

A quadratic Bezier spline: a closed chain of conic sections defined by on-curve points and control points, digitizable piece by piece with Algorithm T.

- **Record**: `squine` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/squine.toml))
- **Type**: mathematical-object
- **Aliases**: quadratic Bezier spline, piecewise conic

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf1a/7.1.3/), p. 48 (draft pagination); observed): A closed piecewise-conic curve given by points z0, z1, ..., z_{2m} = z0 (pf1a p.48, Fig. 19 with 40 points): even-indexed points lie on the curve, odd-indexed ones are control points. Section S(z_{2j}, z_{2j+1}, z_{2j+2}) leaves z_{2j} heading toward z_{2j+1} and arrives at z_{2j+2} heading in direction z_{2j+2} - z_{2j+1}; if z_{2j} lies on the segment from z_{2j-1} to z_{2j+1} the curve passes smoothly. Exact definition in exercise 186; digitization by Algorithm T section by section (exercise 187), then filling. Drawing strokes of uniform apparent thickness is harder (Hobby 1989).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/sources/#src-fasc1a-ps-gz) p.48

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Algorithm 7.1.3T (Three-register algorithm for conics)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/concepts/algorithm-7-1-3t/) | (observed) | pf1a p.48 (exercise 187) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/classifications/msc2020/) | [`65D17`](https://zbmath.org/classification/?q=cc%3A65D17) Computer-aided design (modeling of curves and surfaces) | related | (provisional) | code and label 'Computer-aided design (modeling of curves and surfaces)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/classifications/acm-ccs-2012/) | `10010147.10010371.10010396.10010399` | related | (provisional) | concept 'Computing methodologies → Computer graphics → Shape modeling → Parametric curve and surface models' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/classifications/wikidata/) | [`Q214728`](https://www.wikidata.org/wiki/Q214728) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Bézier curve' is about Q214728 ('Bézier curve') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/classifications/wikipedia/) | [`en:Bézier_curve`](https://en.wikipedia.org/wiki/Bézier_curve) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
