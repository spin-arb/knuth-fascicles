# Constraint satisfaction problem (CSP)

> Find values for variables, each drawn from its own finite domain, so that every constraint (a relation on a subset of the variables, its scope) is satisfied; the subject of Section 7.2.2.3.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/constraint-satisfaction-problem/

Concept `constraint-satisfaction-problem`, type problem.

# Constraint satisfaction problem (CSP)

Find values for variables, each drawn from its own finite domain, so that every constraint (a relation on a subset of the variables, its scope) is satisfied; the subject of Section 7.2.2.3.

- **Record**: `constraint-satisfaction-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/constraint-satisfaction-problem.toml))
- **Type**: problem
- **Aliases**: CSP, Constraint satisfaction

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 50 (draft pagination); observed): Search-tree view: each node a carries current domains D_{a,v} contained in its parent's; a node with an empty domain fails; branching is either d-way on a branch variable (one child per remaining value) or binary on v = a (children with D_v = {a} and D_v minus a). A variable assigned at a node or an ancestor is inactive; a node solves the CSP iff no active variable remains, and assigned values must satisfy every constraint whose variables are all assigned.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.50
- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 50 (draft pagination); observed): A binding is a pair (v, a) with a in v's domain; it is an assignment when a has been assigned to v.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.50
- **assumption** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 56 (draft pagination); observed): Knuth's moral from his experiments: a CSP solver should usually maintain forward consistency throughout the search, and think twice before paying for domain consistency.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.56

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 38 (draft pagination); observed): Knuth's four general routes to a new CSP: (1) a tailored standalone backtrack program (Algorithm 7.2.2B remains the method of choice for simple or unstructured tasks; refinements such as backmarking, exercise 306); (2) formulate it as an XCC problem and use Section 7.2.2.1's solvers (exercises 4, 44, 69; car sequencing as MCC, exercise 20); (3) formulate it as SAT and use Section 7.2.2.2's solvers, often best when one solution suffices; (4) use a purpose-built CSP solver.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.38
- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 57 (draft pagination); observed): Current domains must be updated on assignment and restored on backtrack: copying all domains per level is usually too costly; the common approach is Floyd's reversible memory, a trail of (variable, old value) pairs, optionally with stamps that suppress redundant trail entries (Fig. 117).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.57
- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 58 (draft pagination); observed): With values renumbered 0..d-1, a domain needs four operations: membership, deletion (with later undeletion), size, and iteration. For d \<= 64 a bit vector BITS(v) does all four with bitwise operations (size by sideways addition, iteration by extracting the lowest 1-bit); with only binary constraints, forward consistency after v \<- a is one AND per neighbour w with a precomputed row C_{v,a,w} of the constraint matrix (eq. (100)).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.58
- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 58 (draft pagination); observed): A doubly linked list per variable (PREV/NEXT in an array of d+1 entries, entry d the list head, plus a membership bit array IN_v) supports the four operations, and the dancing-links protocol makes undeletion trivial (eqs. (101)-(105)).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.58
- **construction** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 54 (draft pagination); observed): Every XCC problem is a CSP: the variables are the primary items, the domain of item i is the set of options containing i, and two assignments are allowed together iff the options are equal or meet only in secondary items with the same explicit colour (compatibility, eq. (92)). The bindings are the pairs (i, o) with i in o.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.54

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 49 (draft pagination); observed): Deciding whether a set of constraints is inconsistent (has no solution) is coNP-complete, so the practical aim is subproblems that are not easily shown inconsistent; degrees of consistency trade checking cost against pruning.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.49

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 49 (draft pagination); observed): Four ternary variables w, x, y, z with six binary constraints (eq. (87)): propagation alone (z != 1, then x != 0, y != 2, z != 0 so z = 2, then w != 0, y != 0, x != 1, w != 2) leaves the unique solution wxyz = 1212 without trying the 81 possibilities.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.49

### History

- **history** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 38 (draft pagination); observed): Knuth notes in a footnote that he still turns to Algorithm 7.2.2B about once a month, customising it, after some 60 years of experience.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.38

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/xcc-problem/) | (observed) | pf7a p.38 (any CSP can be formulated as XCC) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/satisfiability-problem/) | (observed) | pf7a p.39 (any CSP can be formulated as SAT) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| → requires | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/backtracking/) | (observed) | pf7a p.38, p.50 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| → requires | [Reversible memory: UNDO stack with stamping](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/reversible-memory-stack/) | (provisional) | judgement: the trail of pf7a p.57 is Floyd's reversible memory of Eq. 7.2.2-(24); second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader), p.57: kept provisional: p.57 presents Floyd's reversible memory (the trail) as 'one of the most common approaches' to updating and restoring current domains in a solver, not as needed to understand the problem; the relation belongs to CSP solving by backtracking, not to the problem |
| ← solved by | [Algorithm D (Domain filtering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-3d/) | (provisional) | judgement: it establishes domain consistency or detects inconsistency, a partial solution of the CSP; second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader), p.52: kept provisional: second reader disagrees with 'solves': Algorithm D 'attempts to reduce the domains' and ends with wipeout or domain consistency (p.52); it does not compute the CSP's solutions, so 'computes the problem's answer' does not hold; its observed 'implements domain-filtering' already records its role |
| ← solved by | [Algorithm 7.2.2.3N (near unanimity CSP solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-3n/) | (observed) | pf7a p.102: f-invariant CSPs ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.3V (visiting every solution to a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-3v/) | (observed) | pf7a p.106: enumerating all solutions ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [Connected row convex (CRC) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/connected-row-convex-constraint/) | (observed) | pf7a p.84 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Direct encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/csp-direct-encoding/) | (observed) | pf7a p.46 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [Indicator problem I_k(Gamma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/csp-indicator-problem/) | (observed) | pf7a p.87: the indicator problem is itself a CSP ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Log encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/csp-log-encoding/) | (observed) | pf7a p.39 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Order encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/csp-order-encoding/) | (observed) | pf7a p.46 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Polymorphism of a relation (or of a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/csp-polymorphism/) | (observed) | pf7a p.86 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Translating CSP to SAT (domain encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/csp-sat-translation/) | (observed) | pf7a p.39 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Support encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/csp-support-encoding/) | (observed) | pf7a p.47 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Definition V (viable and weakly viable bindings; forward and domain consistency)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/definition-7-2-2-3v/) | (observed) | pf7a p.50 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [WTD (weighted) variable ordering, dom/wdeg](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dom-wdeg-heuristic/) | (observed) | pf7a p.68 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Domain filtering (constraint propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/domain-filtering/) | (observed) | pf7a pp.49-53 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Dynamic ordering of choices](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dynamic-variable-ordering/) | (observed) | pf7a pp.65-69 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Domain consistency (DC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/generalized-arc-consistency/) | (observed) | pf7a pp.50-56 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [Implicational (0/1/all) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/implicational-constraint/) | (observed) | pf7a p.80: the constraint family of a tractable class of CSPs ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [Max-closed constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/max-closed-constraint/) | (observed) | pf7a p.82 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sparse-set/) | (observed) | pf7a pp.59-60 (domain representation) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| ← generalised by | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.28 and exercise 100 (p.70, answer p.142) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.38-39: general approaches to a new CSP: tailored backtracking, XCC, SAT, purpose-built CSP solvers from the constraint-processing community; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | related | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.38: combinatorial instances throughout (subgraph isomorphism, colouring, graceful labelling, car sequencing); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.39: the problem of 'a large community of researchers in constraint processing'; CSP solvers are its tools; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10010147.10010178.10010205.10010207` | related | (observed) | concept 'Computing methodologies → Artificial intelligence → Search methodologies → Discrete space search' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.50: solving a CSP is viewed as a search tree over finite current domains; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1128326`](https://www.wikidata.org/wiki/Q1128326) | exact match | (provisional) | Wikidata item 'constraint satisfaction problem' (mathematical problems defined as a set of objects whose state must satisfy a number of constraints or limitations), enwiki sitelink en:Constraint_satisfaction_problem, fetched from Special:EntityData rev 2552335332 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the item is the record's concept (label and enwiki title equal the record's label) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Constraint_satisfaction_problem`](https://en.wikipedia.org/wiki/Constraint_satisfaction_problem) | exact match | (provisional) | enwiki sitelink of Wikidata Q1128326 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the item is the record's concept (label and enwiki title equal the record's label) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
