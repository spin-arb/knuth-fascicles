# Max-closed constraint

> A relation on ordered domains such that the componentwise maximum of two satisfying tuples satisfies it; a CSP of max-closed constraints is solved without backtracking by weak domain filtering and then setting every variable to its largest remaining value.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/max-closed-constraint/

Concept `max-closed-constraint`, type mathematical-object.

# Max-closed constraint

A relation on ordered domains such that the componentwise maximum of two satisfying tuples satisfies it; a CSP of max-closed constraints is solved without backtracking by weak domain filtering and then setting every variable to its largest remaining value.

- **Record**: `max-closed-constraint` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/max-closed-constraint.toml))
- **Type**: mathematical-object
- **Aliases**: max-closed relation, semilattice-closed constraint

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 82 (draft pagination); observed): A relation is max-closed if whenever (x_1..x_t) and (x'_1..x'_t) satisfy it, so does (max(x_1,x'_1), ..., max(x_t,x'_t)); i.e. max is a polymorphism.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.82

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 83 (draft pagination); observed): Solve by a watered-down Algorithm 7.2.2.3D: replace its revise routine by one that only checks the largest value of D_v for support in constraint c and deletes it while unsupported; when filtering stops, every variable's maximum is supported in every constraint and setting each variable to its maximum is a solution (exercise 376), unless some domain emptied.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.83
- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 99 (draft pagination); observed): Data compression: a max-closed m x n relation is determined by the m + n row and column minima alpha(x), beta(y): x R y iff y \>= alpha(x) and x \>= beta(y).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.99
- **construction** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 83 (draft pagination); observed): Generalisation to semilattices: a partial order where any two elements have a least upper bound; a CSP closed under the semilattice join is polynomial using full domain consistency (Algorithm D), not the max-only routine (exercise 378). Example: on {0..4} with 0\<1\<2\<4 and 0\<3\<4, the join is max except 1 v 3 = 2 v 3 = 4.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.83; join table recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 83 (draft pagination); observed): For monotone f and g, f(x_1..x_t) \<= g(x) is max-closed on t+1 variables, and so is f(x_1..x_t) \>= alpha or g(x) \>= beta for constants alpha, beta (exercise 374).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.83

### Cost and measurements

- **cost** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 83 (draft pagination); observed): Backtrack-free and polynomial: each variable enters the queue at most |D_v| times, each exit costs at most mK calls (m constraints, K the largest scope), each bounded by the size of the constraint's table; basic constraints ax \>= by + c and difference constraints x_j \>= x_i + t_ij (scheduling, PERT) admit much faster methods.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.83
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 85 (draft pagination); observed): Exactly 8,787,513,806,478,134 of the 2^100 binary relations on a 10-element domain are max-closed (exercise 386); answer 386 identifies these counts with poly-Bernoulli numbers (OEIS A099594, A272644).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.85; recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt) as the poly-Bernoulli number sum_j (j!)^2 S(11,j+1)^2, checked against brute force for all m x n up to 4 x 4

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 82 (draft pagination); observed): x \< y is max-closed; a CSP on {0..d-1} using only '\<' asks whether a digraph is acyclic with no oriented path of length d. Other max-closed examples on nonnegative variables include 'x is prime', some linear and polynomial inequalities, and a disjunction of lower bounds.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.82

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.82 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| → requires | [Algorithm D (Domain filtering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-3d/) | (observed) | pf7a p.83: solved by a weakened Algorithm D ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| → requires | [Polymorphism of a relation (or of a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/csp-polymorphism/) | (observed) | pf7a p.86: preserved by the max function ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf7a-tractable-csp](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/pf7a-tractable-csp/) | `research/inventory/pf7a-tractable-csp/` | 4 observation, 1 operation, 1 counterexample | 4 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | broader external class | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.82-83: a tractable constraint language solved backtrack-free in polynomial time; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Analysis of algorithms and problem complexity' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.82-83: CSPs of max-closed constraints are solved backtrack-free by weak domain filtering (143), with running time 'clearly polynomial in the size of the input' (p.83); match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`06A12`](https://zbmath.org/classification/?q=cc%3A06A12) Semilattices | related | (observed) | code and label 'Semilattices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.83: the generalisation to semilattice-closed relations; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Semilattices' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.83: the generalisation from total order to a partial order with least upper bounds, 'called a semilattice' (p.83; semilattice-closed CSPs p.84): secondary; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming': ACM CCS 2012 concept id and label as already used and verified in the pinned SKOS file by earlier records (e.g. [`inventory/concepts/definition-7-2-2-3v.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/definition-7-2-2-3v.toml)); not re-read here; basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) p.82: a family of constraints for CSP solving; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) concept 'Theory of computation → Logic → Constraint and logic programming' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.82: a family of constraints on ordered domains closed under componentwise max; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q1128326`](https://www.wikidata.org/wiki/Q1128326) | related | (provisional) | Wikidata item 'constraint satisfaction problem' (mathematical problems defined as a set of objects whose state must satisfy a number of constraints or limitations), enwiki sitelink en:Constraint_satisfaction_problem, fetched from Special:EntityData rev 2552335332 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: a constraint class whose CSPs are a tractable special case of the item |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Constraint_satisfaction_problem`](https://en.wikipedia.org/wiki/Constraint_satisfaction_problem) | related | (provisional) | enwiki sitelink of Wikidata Q1128326 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: a constraint class whose CSPs are a tractable special case of the item |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
