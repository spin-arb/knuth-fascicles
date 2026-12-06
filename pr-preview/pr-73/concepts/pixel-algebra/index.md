# Pixel algebra on bitmaps (one-pixel shifts and custering)

> Whole-bitmap Boolean algebra with one-pixel shifts X^N, X^W, X^E, X^S, in which local pixel predicates such as edge detection ('custering') are single expressions.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/concepts/pixel-algebra/

Concept `pixel-algebra`, type technique.

# Pixel algebra on bitmaps (one-pixel shifts and custering)

Whole-bitmap Boolean algebra with one-pixel shifts X^N, X^W, X^E, X^S, in which local pixel predicates such as edge detection ('custering') are single expressions.

- **Record**: `pixel-algebra` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/pixel-algebra.toml))
- **Type**: technique
- **Aliases**: custering, bitmap shifts X^N X^W X^E X^S, king-neighbors, rook-neighbors

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/works/pf1a/7.1.3/), p. 40 (draft pagination); observed): Treat a raster as a bit matrix and operate on whole bitmaps: X^N, X^W, X^E, X^S are X shifted by one pixel so that each pixel sees its north, west, east, south neighbour (pf1a p.40, eq. (156)); shifts compose and commute (X^NE = (X^N)^E = (X^E)^N). Each pixel has four rook-neighbours (shared edge) and eight king-neighbours (shared corner).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/sources/#src-fasc1a-ps-gz) p.40

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/works/pf1a/7.1.3/), p. 40 (draft pagination); observed): Symbolic expressions like X^N & (X^S | ~X^E) evaluate a local predicate at every pixel in parallel; the basis of 3x3 cellular automata.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/sources/#src-fasc1a-ps-gz) p.40

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/works/pf1a/7.1.3/), p. 40 (draft pagination); observed): Custering (Kirsch, Cahn, Ray and Urban 1957): custer(X) = X & ~(X^N & X^W & X^E & X^S) = X & (~X^N | ~X^W | ~X^E | ~X^S) keeps exactly the black pixels with a white rook-neighbour, i.e. the outline (eqs. (155)-(157), Fig. 15).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/sources/#src-fasc1a-ps-gz) p.40

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/concepts/cellular-automaton-3x3/) | (observed) | pf1a p.40 eq. (158) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/sources/#src-fasc1a-ps-gz)) |
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.40 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/sources/#src-fasc1a-ps-gz)) |
| ← required by | [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/concepts/cellular-automaton-3x3/) | (observed) | pf1a p.40 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/classifications/msc2020/) | [`68U10`](https://zbmath.org/classification/?q=cc%3A68U10) Computing methodologies for image processing | related | (provisional) | code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-73/classifications/acm-ccs-2012/) | `10010147.10010371.10010382.10010383` | related | (provisional) | concept 'Computing methodologies → Computer graphics → Image manipulation → Image processing' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
