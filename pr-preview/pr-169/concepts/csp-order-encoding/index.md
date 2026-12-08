# Order encoding (CSP to SAT)

> Encode a d-valued variable v by Booleans v_j = [v >= j], a monotone (unary) representation that makes order constraints short 2SAT clauses.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/csp-order-encoding/

Concept `csp-order-encoding`, type technique.

# Order encoding (CSP to SAT)

Encode a d-valued variable v by Booleans v_j = [v >= j], a monotone (unary) representation that makes order constraints short 2SAT clauses.

- **Record**: `csp-order-encoding` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/csp-order-encoding.toml))
- **Type**: technique
- **Aliases**: order encoding, unary encoding

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf7a/7.2.2.3/), p. 41 (draft pagination); observed): Also called the unary encoding: v_j = \[v \>= j\] (as in Eq. 7.2.2.2-(163)). For d = 3 it is not really new: v1v2 = 00, 10, 11 correspond to log-encoded v2v1 = 10, 00, 01 under a renaming of the two variables (with one complemented).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc7a-ps-gz) p.41

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf7a/7.2.2.3/), p. 46 (draft pagination); observed): Exercises 7.2.2.2-405 and 406 give 2SAT encodings of au + bv \<= c, uv \<= a and uv \>= a for constants a, b, c; exercise 7.2.2.2-407 gives a 3SAT form of u + v \<= w when all three are order-encoded.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc7a-ps-gz) p.46

### Results

- **formula** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf7a/7.2.2.3/), p. 46 (draft pagination); observed): For any fixed t, u \<= v + t on domain {0,...,d-1} is the conjunction of the binary clauses ~u_j OR v_{j-t} over the appropriate j (eq. (73), omitting ~u0 or v_d when they arise); u \< v (t = -1) becomes v1, ~u1 OR v2, ..., ~u_{d-2} OR v_{d-1}, ~u_{d-1} (eq. (74)).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc7a-ps-gz) p.46

### Cost and measurements

- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf7a/7.2.2.3/), p. 45 (draft pagination); observed): With d = 4 colours and clique hints the order encoding ties with direct and multivalued for best on the augmented Sierpinski tetrahedron benchmarks (exercise 244).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc7a-ps-gz) p.45

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Translating CSP to SAT (domain encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/csp-sat-translation/) | (observed) | pf7a p.41, p.46 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc7a-ps-gz)) |
| → applied-to | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.46 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.41, p.46: the order (unary) encoding v_j = (v >= j), whose order constraints become 2SAT clauses; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.46: an input form for SAT solvers; CCS's only SAT-solving concept, under Hardware validation; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
