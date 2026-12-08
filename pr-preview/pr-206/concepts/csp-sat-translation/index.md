# Translating CSP to SAT (domain encodings)

> Represent multivalued CSP variables by Boolean variables and constraints by clauses so that a SAT solver can decide the CSP; Knuth compares nine encodings of ternary nonequality and measures them on graph-colouring benchmarks.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/csp-sat-translation/

Concept `csp-sat-translation`, type technique.

# Translating CSP to SAT (domain encodings)

Represent multivalued CSP variables by Boolean variables and constraints by clauses so that a SAT solver can decide the CSP; Knuth compares nine encodings of ternary nonequality and measures them on graph-colouring benchmarks.

- **Record**: `csp-sat-translation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/csp-sat-translation.toml))
- **Type**: technique
- **Aliases**: CSP to SAT, SAT encodings of CSPs

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 40 (draft pagination); observed): Table 2 gives nine clause encodings of the constraint u != v for ternary u and v: direct, multivalued, log, binary, support, weakened, reduced, prefix and order; each has clauses for u alone, for v alone, and for u and v together.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.40
- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 41 (draft pagination); observed): Multivalued encoding: the direct encoding without the at-most-one clauses (a solution with two values set still yields valid ones). Binary encoding: like the log encoding but accepting both 11 and 00 for value 0, so six quadruples must be forbidden. Reduced encoding: the most economical, eight permitted values of u0u1v0v1 each forcing u != v (exercise 219). Weakened and prefix encodings are defined in exercise 218.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.41

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 42 (draft pagination); observed): Clique hints: for each triangle u-v-w add one clause per colour saying some vertex of the triangle has it (eq. (69), for direct, multivalued and support encodings; other encodings in exercise 228). With hints the order-9 times become prefix 4.8, log 5.8, reduced 6.5, multivalued 7.5, direct 7.9, support 9.6, weakened 39.2 gigamems.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.42
- **construction** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 41 (draft pagination); observed): Sierpinski gasket graph S(3)_n (Fig. 113): 3^(n-1) triangles with ternary labels, corners pasted by a relabelling rule, (3^n + 3)/2 vertices; its 3-colouring is essentially unique (exercise 221). The pinched graph additionally identifies corners 0...0 and 1...1 and is not 3-colourable.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.41
- **construction** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 44 (draft pagination); observed): Sierpinski simplex graphs S(d)_n paste d^(n-1) d-cliques and have (d^n + d)/2 vertices (Fig. 114); S(4)_n is the Sierpinski tetrahedron graph, used by A. G. Bell in kite designs (1903). For even d the augmented graph adds edges from 0...0 to each j...j and is not d-colourable for n \> 1 (eq. (72)).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.44

### Cost and measurements

- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 42 (draft pagination); observed): Plain backtracking colours S(3)_{n+1} in about 3 + sqrt 5 (about 5.24) times the time for S(3)_n (exercise 226 links this to Fibonacci numbers).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.42
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 42 (draft pagination); observed): Proving the pinched gasket of order 9 uncolourable with Algorithm 7.2.2.2C (median of nine runs, gigamems): log 8.1, reduced 8.6, prefix 11.2, direct 12.0, multivalued 13.1, support 13.3, weakened 27.0, binary 338.0.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.42
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 43 (draft pagination); observed): With default parameters the prefix encoding's time grows by more than a factor 15 per order (1.36K at n = 3 up to 1460G at n = 11), far worse than backtracking's 3 + sqrt 5; Algorithm 7.2.2.1X does n = 11 in 2.34G, over 600 times faster. With parameters found by F. Stappers using ParamILS (eq. (71)) the times drop to 13.2G at n = 11, a ratio near 3 + sqrt 5; that instance has 3^11 + 1 = 177148 variables and 4\*3^11 + 6 = 708594 clauses.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.43
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 44 (draft pagination); observed): Armin Biere's Kissat (2022 experiments) also shows growth of order (3 + sqrt 5)^n on the pinched gaskets; Knuth concludes that this kind of clause learning does not break that asymptotic barrier.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.44
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 44 (draft pagination); observed): Flower snark line graphs L(J_q) (fsnark(q) with clique hints), q = 99, megamems: log 240, reduced 305, prefix 339, weakened 402, direct 448, multivalued 520, support 1091; log-encoded times grow roughly quadratically in q (249M at q = 99 to 630G at q = 6399), contrary to the linear growth seen in Fig. 92 for q \<= 99.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.44
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 45 (draft pagination); observed): For d = 4 with d-clique hints the ranking is roughly direct ~ multivalued ~ order \< reduced \< support \< log ~ weakened (exercise 244); direct-encoding times 57.8K, 1.99M, 23.8M, 1.16G, 135G for n = 3..7, while the backtrack tree already has about 10^13 nodes at n = 4. For d = 5 the reduced encoding wins (156M, 1.78G, 17.9G, 172G for n = 3..6) and the log encoding is outclassed.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.45

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 41 (draft pagination); observed): Colouring a graph with d colours is exactly the CSP with domains {0,...,d-1} and constraints u != v on the edges, so every encoding applies to graph colouring; S. Prestwich (LNCS 2919, 2004) compared the first seven encodings, generalised to d colours, using WalkSAT.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.41
- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 43 (draft pagination); observed): On the small pinched gasket the CDCL solver's first learned clause says that colour 2 at vertex 0202 forces colour 2 at vertex 0122, derived via the clique hint; after 21 learned clauses it reaches the empty clause.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.43

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 44 (draft pagination); observed): Why encodings rank differently on similar colouring families, and how the solver's parameters should be adapted to each encoding, is not understood.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.44

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.39 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| → requires | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/satisfiability-problem/) | (observed) | pf7a p.39 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| → requires | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2c/) | (observed) | pf7a pp.42-43 (the solver of the experiments) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [Direct encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/csp-direct-encoding/) | (observed) | pf7a p.39, p.46 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [Log encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/csp-log-encoding/) | (observed) | pf7a p.39 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [Order encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/csp-order-encoding/) | (observed) | pf7a p.41, p.46 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [Support encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/csp-support-encoding/) | (observed) | pf7a p.41, p.47 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.39: 'we can formulate any CSP as a satisfiability problem, and use the extremely well-developed SAT solvers'; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05C15`](https://zbmath.org/classification/?q=cc%3A05C15) Coloring of graphs and hypergraphs | related | (observed) | code and label 'Coloring of graphs and hypergraphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.41-42: CSP with constraints u != v is 'precisely the problem of coloring a graph with d colors'; the encodings are compared on 3-colouring Sierpinski gasket graphs; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.42: encodings measured by running Algorithm 7.2.2.2C on the clauses; CCS's only SAT-solving concept, under Hardware validation; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003639` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph coloring' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.41-42: graph colouring is the benchmark CSP for the nine encodings; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q875276`](https://www.wikidata.org/wiki/Q875276) | related | (provisional) | Wikidata item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink en:Boolean_satisfiability_problem, fetched from Special:EntityData rev 2572851062 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the translation targets SAT |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Boolean_satisfiability_problem`](https://en.wikipedia.org/wiki/Boolean_satisfiability_problem) | related | (provisional) | enwiki sitelink of Wikidata Q875276 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the translation targets SAT |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q1128326`](https://www.wikidata.org/wiki/Q1128326) | related | (provisional) | Wikidata item 'constraint satisfaction problem' (mathematical problems defined as a set of objects whose state must satisfy a number of constraints or limitations), enwiki sitelink en:Constraint_satisfaction_problem, fetched from Special:EntityData rev 2552335332 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the translation's source problem |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Constraint_satisfaction_problem`](https://en.wikipedia.org/wiki/Constraint_satisfaction_problem) | related | (provisional) | enwiki sitelink of Wikidata Q1128326 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the translation's source problem |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q504843`](https://www.wikidata.org/wiki/Q504843) | related | (provisional) | Wikidata item 'graph coloring' (assignment of colors to elements of a graph subject to certain constraints), enwiki sitelink en:Graph_coloring, fetched from Special:EntityData rev 2547633277 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the record names graph colouring as the benchmark CSP family |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Graph_coloring`](https://en.wikipedia.org/wiki/Graph_coloring) | related | (provisional) | enwiki sitelink of Wikidata Q504843 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the record names graph colouring as the benchmark CSP family |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
