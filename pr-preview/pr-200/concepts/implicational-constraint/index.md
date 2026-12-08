# Implicational (0/1/all) constraint

> A binary constraint between v and w that is complete (v in A and w in B), a correspondence (a bijection between A and B) or a two-fan (v = a and w in B, or v in A and w = b); CSPs built only from them are solvable in linear time (Theorem 7.2.2.3I).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/implicational-constraint/

Concept `implicational-constraint`, type mathematical-object.

# Implicational (0/1/all) constraint

A binary constraint between v and w that is complete (v in A and w in B), a correspondence (a bijection between A and B) or a two-fan (v = a and w in B, or v in A and w = b); CSPs built only from them are solvable in linear time (Theorem 7.2.2.3I).

- **Record**: `implicational-constraint` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/implicational-constraint.toml))
- **Type**: mathematical-object
- **Aliases**: 0/1/all constraint, implicational relation, complete relation, correspondence, two-fan

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 80 (draft pagination); observed): With designated subsets A of D_v and B of D_w, a binary relation is implicational if it is complete (A x B), a correspondence (w = f(v) for a bijection f: A -\> B) or a two-fan ({a} x B together with A x {b}, for designated a in A, b in B). Relations with |A| \<= 1 or |B| \<= 1 count as complete. The class is symmetric under exchanging v and w.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.80
- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 80 (draft pagination); observed): The name 0/1/all: in the 0/1 matrix of the relation every row has no 1, a single 1, or 1s in every column of B, and likewise every column.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.80

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 86 (draft pagination); observed): A binary relation is implicational iff it is closed under a certain ternary polymorphism (exercise 391), which makes the implicational family one of four tractable families characterised by ternary polymorphisms; answer 391 shows a two-fan forces a majority-type operation.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.86; answer 391 p.244 read only

### Cost and measurements

- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 85 (draft pagination); observed): Among the 2^100 binary relations on a 10-element domain, 261,820,760 are implicational (exercise 385).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.85; recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt) from our closed form 1 + (2^m-1)(2^n-1) + sum_k C(m,k)C(n,k)k! + sum_(i,j>=2) C(m,i)C(n,j)ij, which agrees with brute force for every m x n up to 4 x 4 and with answer 385's table (p.241)

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 80 (draft pagination); observed): Fig. 119 shows one relation of each kind with D_v = {0,...,4}, D_w = {0,...,5}: complete with A = {0,2,3,4}, B = {1,4,5}; the correspondence f(0)=3, f(1)=1, f(2)=4, f(4)=2; a two-fan with A = {0,1,3}, a = 3, B = {0,1,3,4,5}, b = 1.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.80; each tested against the definition in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 85 (draft pagination); observed): The correspondence of Fig. 119 is implicational but not connected row convex (its 1s are not kingwise connected), while the complete and two-fan examples are CRC.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.85; recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.80: the constraint family of a tractable class of CSPs ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| → requires | [Theorem 7.2.2.3I (implicational CSPs are solvable in linear time)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/theorem-7-2-2-3i/) | (observed) | pf7a p.80 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| → requires | [Polymorphism of a relation (or of a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/csp-polymorphism/) | (observed) | pf7a p.86: characterised by a ternary polymorphism, exercise 391 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Theorem 7.2.2.3I (implicational CSPs are solvable in linear time)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/theorem-7-2-2-3i/) | (observed) | pf7a p.80 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf7a-tractable-csp](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/pf7a-tractable-csp/) | `research/inventory/pf7a-tractable-csp/` | 4 observation, 1 operation, 1 counterexample | 4 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | broader external class | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.80-82: a constraint language whose CSPs are solvable in linear time; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Analysis of algorithms and problem complexity' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.80-82: CSPs of implicational constraints are solved or proved unsatisfiable in linear time (Theorem I, p.80; linear-time analysis p.82); match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming': ACM CCS 2012 concept id and label as already used and verified in the pinned SKOS file by earlier records (e.g. [`inventory/concepts/definition-7-2-2-3v.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/definition-7-2-2-3v.toml)); not re-read here; basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) p.80: a family of binary constraints for CSP solving; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) concept 'Theory of computation → Logic → Constraint and logic programming' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.80: a family of binary constraints (complete, correspondence, two-fan; '0/1/all'); match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q1128326`](https://www.wikidata.org/wiki/Q1128326) | related | (provisional) | Wikidata item 'constraint satisfaction problem' (mathematical problems defined as a set of objects whose state must satisfy a number of constraints or limitations), enwiki sitelink en:Constraint_satisfaction_problem, fetched from Special:EntityData rev 2552335332 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: a constraint class whose CSPs are a tractable special case of the item |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Constraint_satisfaction_problem`](https://en.wikipedia.org/wiki/Constraint_satisfaction_problem) | related | (provisional) | enwiki sitelink of Wikidata Q1128326 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: a constraint class whose CSPs are a tractable special case of the item |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
