# Direct encoding (CSP to SAT)

> Encode each CSP variable v by one Boolean v_a = [v = a] per domain value, with at-least-one and at-most-one clauses, and each constraint by one preclusion clause per forbidden tuple.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/csp-direct-encoding/

Concept `csp-direct-encoding`, type technique.

# Direct encoding (CSP to SAT)

Encode each CSP variable v by one Boolean v_a = [v = a] per domain value, with at-least-one and at-most-one clauses, and each constraint by one preclusion clause per forbidden tuple.

- **Record**: `csp-direct-encoding` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/csp-direct-encoding.toml))
- **Type**: technique
- **Aliases**: direct encoding

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 39 (draft pagination); observed): For a ternary variable v: Boolean v_j = \[v = j\]; one clause v0 OR v1 OR v2 (at least one value, eq. (66)) and three binary clauses forbidding two values (at most one, eq. (67)).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.39
- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 46 (draft pagination); observed): For a general (table) constraint: each nogood, a tuple of values that violates the constraint, gives a preclusion (or conflict) clause made of the complemented literals of that tuple; this works for k-ary constraints as directly as for binary ones. Nonequality of ternary u, v has three nogoods.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.46

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 48 (draft pagination); observed): Encoded projections: projecting a k-ary relation onto pairs and adding preclusions for the forbidden pairs approximates it; for (78) the three binary projections need 3 + 3 + 1 preclusions and admit one extra triple (011), so one more ternary preclusion (eq. (86)) recovers the relation.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.48

### Cost and measurements

- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 48 (draft pagination); observed): Exercise 256: about 1.2% of ternary relations on ternary domains equal the join of their binary projections (a lossless join dependency); of the other 98.8%, nearly half need five or fewer extra preclusions (exercise 257).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.48
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 48 (draft pagination); observed): For n queens (exercise 7.2.2.2-400) the direct encoding is preferable for finding one solution, the support encoding for finding all; the two may also be used together.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.48

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 47 (draft pagination); observed): The ternary relation R(u,v,w) with seven allowed triples (eq. (78)) has 27 - 7 = 20 nogoods and so 20 preclusion clauses (eq. (79)) besides the per-variable clauses.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.47

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 48 (draft pagination); observed): The direct encoding is smallest when nogoods are few and is usually not forcing: asserting ~u0 in (79) lets unit propagation deduce nothing.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.48

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Translating CSP to SAT (domain encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/csp-sat-translation/) | (observed) | pf7a p.39, p.46 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| → applied-to | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.46 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.39, p.46: an encoding of CSP variables and constraints as SAT clauses (at-least-one, at-most-one, preclusion clauses); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.39: the clauses are input to a SAT solver; CCS's only SAT-solving concept sits under Hardware validation, but its label names SAT solving (as judged in [`research/crosswalk/pf6a-msc-ccs-second-reading`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf6a-msc-ccs-second-reading)); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q1128326`](https://www.wikidata.org/wiki/Q1128326) | related | (provisional) | Wikidata item 'constraint satisfaction problem' (mathematical problems defined as a set of objects whose state must satisfy a number of constraints or limitations), enwiki sitelink en:Constraint_satisfaction_problem, fetched from Special:EntityData rev 2552335332 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: an encoding of CSPs into SAT |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Constraint_satisfaction_problem`](https://en.wikipedia.org/wiki/Constraint_satisfaction_problem) | related | (provisional) | enwiki sitelink of Wikidata Q1128326 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: an encoding of CSPs into SAT |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
