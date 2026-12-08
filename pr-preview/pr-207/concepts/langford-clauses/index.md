# Langford clauses langford(n) and langford'(n)

> The SAT encoding of the exact cover formulation of Langford pairs: one variable per option, and for each item a clause set saying exactly one chosen option covers it; langford'(n) uses a compact at-most-one encoding with auxiliary variables.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/langford-clauses/

Concept `langford-clauses`, type problem.

# Langford clauses langford(n) and langford'(n)

The SAT encoding of the exact cover formulation of Langford pairs: one variable per option, and for each item a clause set saying exactly one chosen option covers it; langford'(n) uses a compact at-most-one encoding with auxiliary variables.

- **Record**: `langford-clauses` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/langford-clauses.toml))
- **Type**: problem
- **Aliases**: langford(n), langford'(n)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 5 (draft pagination); observed): Exact cover to SAT: a Boolean variable per row ('select row j'); each column becomes S1 of the variables of the rows containing it. For Langford pairs of order 3, rows (11) d_i s_j s_k (digit i in slots j and k; 8 rows, 'd3s2s6' dropped by left-right symmetry) give the nine constraints (12).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.5
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 6 (draft pagination); observed): An alternative S1 encoding with floor((p-3)/2) new variables needs only 3p - 5 clauses (exercise 12); with p = 5 it uses one new variable t and ten clauses. Langford pairs encoded that way are langford'(n); which family solvers prefer is answered later in the section.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.6

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 6 (draft pagination); observed): langford(n) (defined in exercise 13) is satisfiable iff n mod 4 is 0 or 3 (exercise 7-1).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.6
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 6 (draft pagination); observed): S1(y1,...,yp) as 1 + C(p,2) clauses: one clause y1 v ... v yp plus a binary clause ~yj v ~yk for every pair (eq. (13)); applied to (12) it gives the 32 clauses langford(3) of (14), only 30 distinct.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.6

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 6 (draft pagination); observed): Unit propagation solves langford(3): the unit clause 8 forces x8 = 1, binary clauses then clear rows 1, 3, 5, 6, the ternary clause forces x7, then x4 = 0 and x2 = 1; rows 8, 7, 2 give the pairing 312132.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.6

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/satisfiability-problem/) | (observed) | pf6a pp.5-6 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| → requires | [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/langford-pairs/) | (observed) | pf6a p.5 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| → requires | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/exact-cover-problem/) | (observed) | pf6a p.5 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| → requires | [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/symmetric-boolean-function/) | (observed) | pf6a p.6: S1 is the symmetric function (y1+...+yp = 1) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| → requires | [Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/cardinality-constraint-clauses/) | (provisional) | judgement: (13) and the 3p-5 encoding are the at-most-one/exactly-one cases of the cardinality encodings |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | related | (provisional) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | related | (provisional) | code and label 'Recreational mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
