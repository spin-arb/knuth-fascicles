# Algorithm 7.2.2.3V (visiting every solution to a CSP)

> Visits all solutions of a CSP in lexicographic order, with polynomial delay whenever relations can be represented so that fixing a variable and testing emptiness are polynomial, as for NU- and Maltsev-closed CSPs and for tractable cores.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2-3v/

Concept `algorithm-7-2-2-3v`, type algorithm.

# Algorithm 7.2.2.3V (visiting every solution to a CSP)

Visits all solutions of a CSP in lexicographic order, with polynomial delay whenever relations can be represented so that fixing a variable and testing emptiness are polynomial, as for NU- and Maltsev-closed CSPs and for tractable cores.

- **Record**: `algorithm-7-2-2-3v` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-3v.toml))
- **Type**: algorithm
- **Aliases**: Algorithm V (Section 7.2.2.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 106 (draft pagination); observed): Given a representation S_j of T_j = T_0 ∩ (v_1 = a_1) ∩ ... ∩ (v_j = a_j) for the solution set T_0, with S empty iff T empty and a way to pass from S to the representation of T with one more variable fixed, visit every solution in lexicographic order.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.106

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 106 (draft pagination); observed): V1 sets a_1..a_n to zeros and builds S_0..S_n; V2 visits a_1..a_n if S_n is nonempty; V3 finds the largest j with S_(j-1) nonempty and a_j \< d-1, terminating if none; V4 increments a_j, zeroes a_(j+1)..a_n, updates S_j..S_n and returns to V2.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.106

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 106 (draft pagination); observed): Polynomial delay holds for the stub-based CSPs of Algorithms M and N, and for any tractable Gamma that is a core, since a tractable core has a WNU polymorphism (exercise 443) and WNU-closure survives fixing a variable; Theorem 7.2.2.3D supplies the polynomial tests.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.106

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 106 (draft pagination); observed): For a tractable non-core such as Y = {001,010,100,222} it would solve NP-complete problems by ignoring the all-2 solution; yet for Y+ = Y together with all eight tuples over {2,3}, visiting with polynomial delay is possible because the solutions are so numerous (exercise 475); Knuth calls Y+ purely academic.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.106

## Where it is treated

| How | Section |
|---|---|
| defined | `pf7a:7.2.2.3:alg-V` (no unit record yet) |
| defined | `v4f7:7.2.2.3:alg-V` (no unit record yet) |
| defines (unit record) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.106: enumerating all solutions ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → requires | [Theorem 7.2.2.3D (the CSP dichotomy theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-2-2-3d/) | (observed) | pf7a p.106 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Maltsev operation (and Maltsev stubs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/maltsev-operation/) | (observed) | pf7a p.106: Algorithms M and N supply Algorithm V's representations ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | broader external class | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.106: polynomial-delay enumeration of CSP solutions; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Analysis of algorithms and problem complexity' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.106: visits every solution in lexicographic order with polynomial-time delay between visits, given polynomial operations for fixing a variable; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming': ACM CCS 2012 concept id and label as already used and verified in the pinned SKOS file by earlier records (e.g. [`inventory/concepts/definition-7-2-2-3v.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/definition-7-2-2-3v.toml)); not re-read here; basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) p.106: enumerating solutions of a CSP; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) concept 'Theory of computation → Logic → Constraint and logic programming' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.106: enumerates the solutions of a CSP (steps V1-V4); match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q1128326`](https://www.wikidata.org/wiki/Q1128326) | related | (provisional) | Wikidata item 'constraint satisfaction problem' (mathematical problems defined as a set of objects whose state must satisfy a number of constraints or limitations), enwiki sitelink en:Constraint_satisfaction_problem, fetched from Special:EntityData rev 2552335332 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the algorithm visits CSP solutions; the item is the problem |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Constraint_satisfaction_problem`](https://en.wikipedia.org/wiki/Constraint_satisfaction_problem) | related | (provisional) | enwiki sitelink of Wikidata Q1128326 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the algorithm visits CSP solutions; the item is the problem |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
