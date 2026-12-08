# Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)

> Watched-literal backtracking that branches only after a cyclic scan of the unset variables finds no unit clause.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2-2d/

Concept `algorithm-7-2-2-2d`, type algorithm.

# Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)

Watched-literal backtracking that branches only after a cyclic scan of the unset variables finds no unit clause.

- **Record**: `algorithm-7-2-2-2d` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2d.toml))
- **Type**: algorithm
- **Aliases**: Algorithm 7.2.2.2D (Davis-Putnam SAT solver)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 34 (draft pagination); observed): Move codes as in A except that 4 and 5 now mean 'forced by a unit clause'; the number of two-way branch nodes is the number of times a code 0 or 1 is set.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.34
- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 33 (draft pagination); observed): Input: nonempty clauses on x1...xn with watch lists. Output: a solution iff the clauses are satisfiable; progress in indices h1...hn (x_{h_d} is set at depth d) and move codes m0...mn.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.33

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 33 (draft pagination); observed): Walk around the ring from the tail asking, for each variable, whether either of its literals is now a unit (exercise 129's test yields f = \[2h unit\] + 2\[2h+1 unit\]). Both units: conflict, backtrack. One unit: set it as a forced move (code 4 or 5). Only if a full circuit finds no unit, branch two ways on the first ring variable with Algorithm B's polarity rule. The chosen variable leaves the ring, its value is set and the watches on its false literal are moved (exercise 130). On backtracking, variables regain the unset state and re-enter the ring at the left when their watch lists are nonempty.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.33
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 32 (draft pagination); observed): Active ring: a circular list, via NEXT, of the unset variables whose watch lists are not both empty, with tail t and head h = NEXT(t) (t = 0 when empty).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.32

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 34 (draft pagination); observed): langford(5) (213 clauses, 480 cells, 28 variables): A 5379+108952 mems, 10552 bytes, 705 nodes; B 1206+30789 mems, 4320 bytes, 771 nodes; D 1417+28372 mems, 4589 bytes, 11 nodes (first figure = initialisation mems).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.34
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 35 (draft pagination); observed): langford(9) (1722 clauses, 3702 cells, 104 variables): A 332.0 Mmu, 1,405,230 nodes; B 53.4 Mmu, 1,654,352 nodes; D 23.4 Mmu, 6093 nodes. langford(13) (5875 clauses, 228 variables): A 2699.1 Gmu, 8.7 giganodes; B 305.2 Gmu, 10.6 giganodes; D 71.7 Gmu, 14.0 meganodes. Satisfiable langford(16) (11494 clauses, 352 variables): A 11262.6 Mmu, 28.8 meganodes; B 932.1 Mmu, 40.9 meganodes; D 4.9 Mmu, 167 nodes.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.35
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 35 (draft pagination); observed): waerden(3,10;97) (2779 unsatisfiable clauses, 97 variables): A 150.9 Gmu, 106.7114 meganodes; B 6.2 Gmu, 106.7116 meganodes; D 1430.4 Gmu, 102.7 meganodes. Satisfiable waerden(3,10;96) (2721 clauses, 96 variables): A 96.9 Mmu, 72.9 kilonodes; B 12.4 Mmu, 207.7 kilonodes; D 57962.8 Mmu, 4447.7 kilonodes.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.35

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 32 (draft pagination); observed): Trace on waerden(3,3;9) (32 clauses, table (59)): the ring starts as (1234567), since 8 and 9 are not watched; the scan continues cyclically after the last forced variable so that recently examined clauses are not revisited at once.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.32
- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 34 (draft pagination); observed): On langford(5) a code string 1255555555555555114545545 occurs (eq. (60)): only four two-way branches among many forced moves.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.34

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/), p. 35 (draft pagination); observed): Each node is expensive; when unit clauses do not shrink the search tree (waerden(3,10;97), waerden(3,10;96)) D loses badly, e.g. 1430.4 Gmu against B's 6.2 Gmu.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz) p.35

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/satisfiability-problem/) | (observed) | pf6a p.33 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.2B (Satisfiability by watching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2-2b/) | (observed) | pf6a p.32 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz)) |
| → implements | [Watched literals (lazy clause data structure)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/watched-literals/) | (observed) | pf6a p.32 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz)) |
| → implements | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/unit-propagation/) | (observed) | pf6a p.32-33 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz)) |
| → implements | [DPLL algorithm (SAT by partial assignment and backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/dpll-procedure/) | (observed) | pf6a p.32-33 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Resolution refutation (proof of unsatisfiability by resolution)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/resolution-refutation/) | (observed) | pf6a p.55 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:125`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f6-textxt-125) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f6/) | p. 209, replacement for answer 128 | answer | Replaces answer 128 with a corrected trace table (active ring, values of x1-x4, units, choice and changed clauses). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p33, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p33, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | broader external class | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p33, match agreed |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:DPLL_algorithm`](https://en.wikipedia.org/wiki/DPLL_algorithm) | close match | (observed) | title judgement; verify the article exists and matches; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'DPLL algorithm' is an article, not a redirect, with wikibase_item=Q2030088 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree with a note: a cyclic-scan variant of DPLL; broadMatch would also be defensible ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q2030088`](https://www.wikidata.org/wiki/Q2030088) | close match | (observed) | Wikidata item 'DPLL algorithm' (algorithm for solving the CNF-SAT problem), enwiki sitelink en:DPLL_algorithm, fetched from Special:EntityData rev 2553235178 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:DPLL_algorithm facet (closeMatch); second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'DPLL algorithm' (algorithm for solving the CNF-SAT problem), enwiki sitelink DPLL algorithm, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree with a note: a cyclic-scan variant of DPLL; broadMatch would also be defensible ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
