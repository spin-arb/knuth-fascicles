# Digital tomography (binary image reconstruction from projections)

> Reconstruct an m x n black-and-white image from its row, column and two diagonal sums (optionally run counts); entirely cardinality constraints, it is at heart integer programming, and 7.2.2.2 compares SAT and IP solvers on it.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/digital-tomography/

Concept `digital-tomography`, type problem.

# Digital tomography (binary image reconstruction from projections)

Reconstruct an m x n black-and-white image from its row, column and two diagonal sums (optionally run counts); entirely cardinality constraints, it is at heart integer programming, and 7.2.2.2 compares SAT and IP solvers on it.

- **Record**: `digital-tomography` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/digital-tomography.toml))
- **Type**: problem
- **Aliases**: discrete tomography

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 24 (draft pagination); observed): Image x_ij (m rows, n columns); given row sums r_i, column sums c_j and the two families of 45-degree diagonal sums a_d and b_d for 0 \< d \< m + n (eq. (53)); find all consistent images.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.24

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 26 (draft pagination); observed): Every requirement is a cardinality constraint: 25 + 30 + 54 + 54 = 163 linear equations in 750 0-1 variables, an integer program. Bailleux-Boufkhad clauses (20)-(21) give about 40,000 clauses in 9,000 variables with about 100,000 literals.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.26

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 26 (draft pagination); observed): Adding the numbers of runs of 1s in every row, column and diagonal makes Fig. 36 the unique solution (the clauses for another solution are unsatisfiable; exercise 117 adapts (20)-(21) to run counts); run-length lists are encodable too (exercise 438).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.26

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 25 (draft pagination); observed): Fig. 36 (the 25 x 30 Cheshire cat image): roughly 750 bits of sums for 750 pixels, yet many billions of solutions (Fig. 37; exercise 106 explains why).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.25
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 26 (draft pagination); observed): Fig. 37(b), the solution sharing fewest black pixels with Fig. 36: the LP relaxation gives a minimum of about 31.38, so every solution shares at least 32; an IP solver (CPLEX) attains 32 in seconds, while 2013 SAT solvers struggled even when told it was possible.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.26

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 25 (draft pagination); observed): The 8 queens problem is the 8x8 instance with r_i = c_j = 1 and a_d, b_d \<= 1.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.25

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 26 (draft pagination); observed): Lexicographically first and last solutions (Fig. 37(a), (c)) need hundreds of SAT instances, some taking hours, and other orders remain beyond SAT methods, while IP solvers handle them easily (exercises 109, 111).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.26

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/satisfiability-problem/) | (observed) | pf6a p.26 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → requires | [Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cardinality-constraint-clauses/) | (observed) | pf6a p.26 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → generalises | [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/n-queens-problem/) | (provisional) | judgement from pf6a p.25: 8 queens is an 8x8 tomography instance with r = c = 1, a, b <= 1 |
| ← approached by | [Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cardinality-constraint-clauses/) | (observed) | pf6a p.26 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68U10`](https://zbmath.org/classification/?q=cc%3A68U10) Computing methodologies for image processing | broader external class | (provisional) | code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`94A08`](https://zbmath.org/classification/?q=cc%3A94A08) | related | (provisional) | code and label 'Image processing (compression, reconstruction, etc.) in information and communication theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`90C10`](https://zbmath.org/classification/?q=cc%3A90C10) Integer programming | related | (provisional) | code and label 'Integer programming' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05B20`](https://zbmath.org/classification/?q=cc%3A05B20) Combinatorial aspects of matrices (incidence, Hadamard, etc.) | related | (provisional) | code and label 'Combinatorial aspects of matrices (incidence, Hadamard, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10010147.10010371.10010382.10010383` | related | (provisional) | concept 'Computing methodologies → Computer graphics → Image manipulation → Image processing' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q5282064`](https://www.wikidata.org/wiki/Q5282064) | exact match | (provisional) | Wikidata item 'discrete tomography' (enwiki sitelink by title) read through the Wikidata Query Service 2026-12-08 ([`research/inventory/pf6a-sat-applications/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/wqs-20261208.json)); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
