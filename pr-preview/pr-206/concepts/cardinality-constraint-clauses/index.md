# Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)

> Clause encodings of x1+...+xn <= r (and hence >= r and = r): the pairwise at-most-one clauses, C. Sinz's sequential-counter clauses with (n-r)r auxiliary variables, and O. Bailleux and Y. Boufkhad's binary-tree (totalizer) clauses, which Knuth reports as even better.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/cardinality-constraint-clauses/

Concept `cardinality-constraint-clauses`, type technique.

# Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)

Clause encodings of x1+...+xn <= r (and hence >= r and = r): the pairwise at-most-one clauses, C. Sinz's sequential-counter clauses with (n-r)r auxiliary variables, and O. Bailleux and Y. Boufkhad's binary-tree (totalizer) clauses, which Knuth reports as even better.

- **Record**: `cardinality-constraint-clauses` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/cardinality-constraint-clauses.toml))
- **Type**: technique
- **Aliases**: at-most-r clauses, sequential counter encoding, totalizer encoding

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 8 (draft pagination); observed): Sinz (2005): new variables s_j^k (1 \<= j \<= n-r, 1 \<= k \<= r) and the (n-r-1)r + (n-r)(r+1) clauses (18) ~s_j^k v s_{j+1}^k and (19) ~x_{j+k} v ~s_j^k v s_j^{k+1} (dropping ~s_j^0 and s_j^{r+1}); the result is satisfiable iff F is satisfiable with x1+...+xn \<= r (exercise 26).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.8
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 8 (draft pagination); observed): Bailleux and Boufkhad (2003): a complete binary tree with internal nodes 1..n-1 and leaves n..2n-1 (children 2k, 2k+1); variables b_j^k for 1 \< k \< n, 1 \<= j \<= t_k, where t_k = min(r, leaves below k) and b_1^k = x_{k-n+1} at leaves; clauses (20) ~b_i^{2k} v ~b_j^{2k+1} v b_{i+j}^k for 1 \<= i+j \<= t_k + 1, and (21) ~b_i^2 v ~b_j^3 for i + j = r + 1 (literals ~b_0 and b_{r+1} omitted); explained in exercise 27.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.8

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 6 (draft pagination); observed): At most one: the binary clauses ~yj v ~yk for all pairs (the second part of (13)); for graph colouring these are the optional 'exclusion clauses' (17).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.6
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 8 (draft pagination); observed): At least r reduces to at most n - r on the complemented variables; equality x1+...+xn = r is exercise 30.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.8

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 8 (draft pagination); observed): Limiting one colour of McGregor's graph (n = 110) to at most r = 7 regions: Sinz's clauses add 1538 clauses in 721 new variables; Bailleux-Boufkhad add 1216 clauses in 399 new variables.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.8

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 18 (draft pagination); observed): The binary-tree idea behind (20)-(21) also encodes Life's transition rule with about 63 clauses of size \<= 3 and about 14 auxiliary variables per cell, sharing partial neighbour sums (exercise 65).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.18

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 7 (draft pagination); observed): Forbidding every r+1-subset directly is hopeless: limiting one colour of the 110-region McGregor map to 7 regions that way needs C(110,8) = 409,705,619,895 clauses (74,792,876,790 even if only independent 8-sets are used).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.7

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 26 (draft pagination); observed): Bailleux and Boufkhad devised (20)-(21) to apply SAT solvers to digital tomography, whose instances consist entirely of cardinality constraints.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.26

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/satisfiability-problem/) | (observed) | pf6a p.8 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| → requires | [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/symmetric-boolean-function/) | (observed) | pf6a p.8: S_r threshold functions ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Graph colouring as SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/graph-coloring-clauses/) | (observed) | pf6a p.8: McGregor colour-count limit ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Digital tomography (binary image reconstruction from projections)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/digital-tomography/) | (observed) | pf6a p.26 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Digital tomography (binary image reconstruction from projections)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/digital-tomography/) | (observed) | pf6a p.26 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Langford clauses langford(n) and langford'(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/langford-clauses/) | (provisional) | judgement: (13) and the 3p-5 encoding are the at-most-one/exactly-one cases of the cardinality encodings |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (provisional) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | related | (provisional) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
