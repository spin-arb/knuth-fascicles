# Indicator problem I_k(Gamma)

> The CSP whose solutions are the k-ary polymorphisms of a set of relations Gamma: one variable per argument k-tuple with domain D, and one constraint per relation R and k x m matrix of R's tuples. Its solutions also supply gadgets that express new relations from Gamma.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/csp-indicator-problem/

Concept `csp-indicator-problem`, type problem.

# Indicator problem I_k(Gamma)

The CSP whose solutions are the k-ary polymorphisms of a set of relations Gamma: one variable per argument k-tuple with domain D, and one constraint per relation R and k x m matrix of R's tuples. Its solutions also supply gadgets that express new relations from Gamma.

- **Record**: `csp-indicator-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/csp-indicator-problem.toml))
- **Type**: problem
- **Aliases**: indicator problem, gadget construction via indicator problems

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 87 (draft pagination); observed): For Gamma on D = {0..d-1}, I_k(Gamma) has d^k variables \[x_1..x_k\] with domain D; each m-ary R in Gamma with t tuples contributes t^k m-ary constraints, one per k x m matrix with rows in R, requiring the column-named variables to form a tuple of R. A constraint whose matrix repeats a column has fewer than t ways to be met.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.87

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 96 (draft pagination); observed): The closure of Gamma, Inv(Pol(Gamma)), is the set of relations obtainable as gadgets from Gamma (exercise 409); an equivalent relational-clone description uses the empty and full unary relations, products, projections and equality selections, operations familiar from database joins.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.96

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 88 (draft pagination); observed): S_{0,2,3} = 'x + y + z != 1' = {000,011,101,110,111} has exactly nine ternary polymorphisms: 0, 1, x, y, z and the ORs of two or three variables. Columns \[001\]\[010\]\[011\] of I_3 give R-hat = {000,011,101,111}, so I_3 is a gadget for R-hat from R, simplifying to R-hat(x,y,z) = R(x,y,z) & R(x,z,z).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.88; recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)
- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 89 (draft pagination); observed): M = {000,001,011,111} (x \<= y \<= z) has 20 ternary polymorphisms, more than R's 9, so no gadget for R exists in terms of M; I_4({R}) has 17 solutions and its columns \[0101\]\[1010\]\[1100\] give the clause T = 'not (x'y'z)' with T(x,y,z) = exists v,w: R(v,w,z) R(v,x,x) R(w,y,y), while R = T(x,y,z) T(y,z,x) T(z,x,y).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.89; all recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)
- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 90 (draft pagination); observed): With S = {001,010,100} (one-in-three), the four solutions of I_4({S}) give the 5-ary relation {11001,00100,00111,11101} as columns \[1001\]\[1001\]\[0111\]\[0010\]\[1011\], using 12 auxiliary variables.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.90; recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.87: the indicator problem is itself a CSP ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| → solves | [Polymorphism of a relation (or of a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/csp-polymorphism/) | (observed) | pf7a p.87: its solutions are the k-ary polymorphisms ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Polymorphism of a relation (or of a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/csp-polymorphism/) | (observed) | pf7a p.87 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Potent set of relations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/potent-relation-set/) | (observed) | pf7a p.90 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Theorem 7.2.2.3F (one indicator problem decides potency)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/theorem-7-2-2-3f/) | (observed) | pf7a p.91 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`08A70`](https://zbmath.org/classification/?q=cc%3A08A70) Applications of universal algebra in computer science | broader external class | (observed) | code and label 'Applications of universal algebra in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.87-90: computing polymorphisms and gadgets of constraint languages; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Applications of universal algebra in computer science' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.87-90: the indicator problem I_k(Gamma) is a CSP whose solutions are the k-ary polymorphisms of Gamma and which yields gadgets (pp.87-88): universal algebra applied to computing; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming': ACM CCS 2012 concept id and label as already used and verified in the pinned SKOS file by earlier records (e.g. [`inventory/concepts/definition-7-2-2-3v.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/definition-7-2-2-3v.toml)); not re-read here; basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) p.87: a CSP constructed from a constraint language; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) concept 'Theory of computation → Logic → Constraint and logic programming' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.87: 'the problem of finding all polymorphisms for a given CSP is itself a CSP, called the indicator problem'; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q1128326`](https://www.wikidata.org/wiki/Q1128326) | broader external class | (provisional) | Wikidata item 'constraint satisfaction problem' (mathematical problems defined as a set of objects whose state must satisfy a number of constraints or limitations), enwiki sitelink en:Constraint_satisfaction_problem, fetched from Special:EntityData rev 2552335332 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the indicator problem is itself a CSP |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Constraint_satisfaction_problem`](https://en.wikipedia.org/wiki/Constraint_satisfaction_problem) | broader external class | (provisional) | enwiki sitelink of Wikidata Q1128326 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the indicator problem is itself a CSP |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
