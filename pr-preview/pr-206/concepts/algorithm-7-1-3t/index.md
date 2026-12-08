# Algorithm 7.1.3T (Three-register algorithm for conics)

> Pitteway's three-register algorithm: trace the pixel edges of a monotone arc of an integer conic with one sign test and three additions per step.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-1-3t/

Concept `algorithm-7-1-3t`, type algorithm.

# Algorithm 7.1.3T (Three-register algorithm for conics)

Pitteway's three-register algorithm: trace the pixel edges of a monotone arc of an integer conic with one sign test and three additions per step.

- **Record**: `algorithm-7-1-3t` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-3t.toml))
- **Type**: algorithm
- **Aliases**: Algorithm T (7.1.3), Pitteway's algorithm, three-register algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 46 (draft pagination); observed): Contract (pf1a p.46-47): given integer points (x, y), (x', y') and an integer quadratic form Q(x, y) = a x^2 + b xy + c y^2 + d x + e y + f with Q(x, y) = F(x - 1/2, y - 1/2) for the conic F = 0 (eq. (168)), output the |x' - x| horizontal and |y' - y| vertical edges of the digitized arc from (x, y) to (x', y'). Assumptions: real endpoints on the conic; the arc is monotone in both coordinates; the integer endpoints are the rounded real ones; F \< 0 on the left of travel; no grid edge contains two roots of Q (exercise 183).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.46-47

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 45 (draft pagination); observed): Mechanism (Pitteway 1967): keep three registers Q, R, S holding Q and offset partial derivatives Q_x = 2ax + by + d, Q_y = bx + 2cy + e (eq. (169)); a unit move updates them by additions only (eq. (170)), e.g. a move up adds S to Q, b to R and 2c to S. T1 initialises according to the quadrant of travel; T2-T5 choose between the two allowed moves by the sign of Q; T6-T9 make the move and update; T10-T11 finish along a line when one coordinate is exhausted. Correctness in exercise 182.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.45

### Cost and measurements

- **cost** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 46 (draft pagination); observed): Cost: one sign test and three additions per edge; faster when b = 0 (circles); straight lines need one register (exercise 185). Example: Q = 4x^2 + 16y^2 - 4x - 16y - 1595 from (20, 0) to (0, 10) (eqs. (171)). Moves right/left toggle a bit of H(y).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.46

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/) |
| defined | `v4f1:7.1.3:alg-T` (no unit record yet) |
| defined | `v4a:7.1.3:alg-T` (no unit record yet) |
| defines (unit record) | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Filling contours from horizontal edge vectors](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/edge-parity-filling/) | (observed) | pf1a p.47 (H(y) update on horizontal moves) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Filling contours from horizontal edge vectors](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/edge-parity-filling/) | (observed) | pf1a p.47 (moves of Algorithm T toggle H bits) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Squine (quadratic Bezier spline)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/squine/) | (observed) | pf1a p.48 (exercise 187) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#err4f1-textxt-21) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f1/) | p. 47, line 20 | math | Corrects the first coordinate in the worked example of the three-register conic algorithm's path ((5,9),(5,10) becomes (6,9),(6,10)). | (observed) |
| [`err4f1.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#err4f1-textxt-22) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f1/) | p. 47, replacement for lines 22--25 | algorithm | Replaces the lines on carrying out moves in steps T8 and T10: the H vector is updated by XOR with shifted bit masks, and a new display (172) gives the update for step T10. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68U05`](https://zbmath.org/classification/?q=cc%3A68U05) Computer graphics; computational geometry (digital and algorithmic aspects) | broader external class | (observed) | code and label 'Computer graphics; computational geometry (digital and algorithmic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.46: Algorithm T decides how to digitize a portion of a conic section by creating horizontal and vertical pixel edges, i.e. rasterizes a curve; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computer graphics; computational geometry (digital and algorithmic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10010147.10010371.10010372.10010373` | related | (observed) | concept 'Computing methodologies → Computer graphics → Rendering → Rasterization' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.46: Algorithm T decides how to digitize a portion of a conic section by creating horizontal and vertical pixel edges, i.e. rasterizes a curve; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Computing methodologies → Computer graphics → Rendering → Rasterization' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q124255`](https://www.wikidata.org/wiki/Q124255) | related | (observed) | Wikidata item 'conic section' (curve obtained by intersecting a cone and a plane), enwiki sitelink en:Conic_section, fetched from Special:EntityData rev 2578776115 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: traces an arc of an integer conic; the item is the curve, not the algorithm; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q124255 label 'conic section' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.45 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Conic_section`](https://en.wikipedia.org/wiki/Conic_section) | related | (observed) | enwiki sitelink of Wikidata Q124255 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: traces an arc of an integer conic; the item is the curve, not the algorithm; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Conic_section re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.45 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
