# DPLL algorithm (SAT by partial assignment and backtracking)

> Solve SAT by extending a partial assignment one literal at a time, setting forced literals before any two-way branch, and backtracking when a clause is falsified.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/dpll-procedure/

Concept `dpll-procedure`, type technique.

# DPLL algorithm (SAT by partial assignment and backtracking)

Solve SAT by extending a partial assignment one literal at a time, setting forced literals before any two-way branch, and backtracking when a clause is falsified.

- **Record**: `dpll-procedure` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dpll-procedure.toml))
- **Type**: technique
- **Aliases**: DPLL, Davis-Putnam-Logemann-Loveland procedure

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 32 (draft pagination); observed): 'DPLL algorithm' now names SAT solving by partial assignment and backtracking in general, after Davis, Putnam, Logemann and Loveland.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.32

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 27 (draft pagination); observed): Recursive skeleton B(F) (eq. (56)): return the empty set if F is empty; return failure if F contains the empty clause; otherwise pick a literal l of F and recurse on F|l, adding l to a successful answer, and if that fails recurse on F|~l, adding ~l; if both fail, fail.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.27
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 32 (draft pagination); observed): The original program recognised clauses shrinking to size 1 and literals no longer occurring in unsatisfied clauses, put their variables on a 'ready list', and fixed them before any two-way branching.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.32

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 32 (draft pagination); observed): First computer SAT solver: M. Davis, G. Logemann and D. Loveland, CACM 5 (1962), 394-397, building on Davis and H. Putnam, JACM 7 (1960), 201-215; memory was so scarce that each search-tree node's data was written to magnetic tape and restored from the latest tape records on backtracking.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.32

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/backtracking/) | (observed) | pf6a p.27-28 (backtracking applied to clauses) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/satisfiability-problem/) | (observed) | pf6a p.32 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| → requires | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/unit-propagation/) | (observed) | pf6a p.32 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-2d/) | (observed) | pf6a p.32-33 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-2l/) | (observed) | pf6a p.38 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p32, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | related | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p32, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p32, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | broader external class | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p32, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q2030088`](https://www.wikidata.org/wiki/Q2030088) | exact match | (observed) | Wikidata item 'DPLL algorithm' (algorithm for solving the CNF-SAT problem), enwiki sitelink en:DPLL_algorithm, fetched from Special:EntityData rev 2553235178 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the item is the DPLL algorithm, the record's concept; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'DPLL algorithm' (algorithm for solving the CNF-SAT problem), enwiki sitelink DPLL algorithm, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | [`en:DPLL_algorithm`](https://en.wikipedia.org/wiki/DPLL_algorithm) | exact match | (observed) | enwiki sitelink of Wikidata Q2030088 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the item is the DPLL algorithm, the record's concept; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'DPLL algorithm' is an article, not a redirect, with wikibase_item=Q2030088 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
