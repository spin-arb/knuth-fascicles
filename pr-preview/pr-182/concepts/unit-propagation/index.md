# Unit propagation

> Repeatedly assert the remaining literal of any clause whose other literals are all false, before branching.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/unit-propagation/

Concept `unit-propagation`, type technique.

# Unit propagation

Repeatedly assert the remaining literal of any clause whose other literals are all false, before branching.

- **Record**: `unit-propagation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/unit-propagation.toml))
- **Type**: technique
- **Aliases**: forced moves from unit clauses, Boolean constraint propagation

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 31 (draft pagination); observed): A unit clause (l) forces l to be true, so no two-way branch is needed while one exists; a literal is forced when the current assignment L reduces some clause C to C|L = (l).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.31
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 36 (draft pagination); observed): Its speed dominates practical performance: high-speed propagation of the consequences of each new value is 'extremely important', which justifies data structures designed for it.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.36

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 37 (draft pagination); observed): Eager binary propagation (eq. (62)): units arise from binary clauses, so keep for each literal l the list BIMP(l) of literals implied by l; breadth-first over a stack R: push l, then for each newly stacked literal push every not-yet-fixed member of its BIMP list, jumping to a changeable CONFLICT step if an implied literal is already false.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.37

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/), p. 31 (draft pagination); observed): Unit clauses are almost ubiquitous in practice; with forced moves the actual search trees often have only dozens of branch nodes instead of thousands or millions.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz) p.31

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/satisfiability-problem/) | (observed) | pf6a p.31 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| → requires | [Watched literals (lazy clause data structure)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/watched-literals/) | (provisional) | judgement: one of the two mechanisms the pages give (lazy watches, eager BIMP tables) |
| ← implemented by | [Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/algorithm-7-2-2-2d/) | (observed) | pf6a p.32-33 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/algorithm-7-2-2-2l/) | (observed) | pf6a p.36-37 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Algorithm 7.2.2.2S (Survey propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/algorithm-7-2-2-2s/) | (observed) | pf6a p.93 (applied to the reduced problem) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Conflict-driven clause learning (CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/conflict-driven-clause-learning/) | (observed) | pf6a p.62 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← required by | [DPLL algorithm (SAT by partial assignment and backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/dpll-procedure/) | (observed) | pf6a p.32 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Lookahead (for SAT branching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/lookahead-sat-solving/) | (observed) | pf6a p.41 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Certificate of unsatisfiability (reverse unit propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/rup-certificate/) | (observed) | pf6a p.70 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Theorem 7.2.2.2G (learned clauses form a certificate of unsatisfiability)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/theorem-7-2-2-2g/) | (observed) | pf6a p.70 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Watched literals (lazy clause data structure)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/watched-literals/) | (observed) | pf6a p.32 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:75`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/errata/#err4b-textxt-75) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4b/) | p. 215, line $-7$ | wording | Glosses unit clauses as the clauses of size 1. | (observed) |
| [`err4b.textxt:221`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/errata/#err4b-textxt-221) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4b/) | p. 632, in answer 410 | answer | Three corrections in answer 410: an index (x_2 for x_1), the subscripts s_i, and an added pair of unit clauses after which unit propagation and pure-literal removal shrink the encoding. | (observed) |
| [`err4f6.textxt:169`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/errata/#err4f6-textxt-169) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f6/) | p. 261, line 1 of answer 385 | math | Line 1 of answer 385 adds the condition 'when l in C' to the unit-propagation derivation of the empty clause. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p31, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | related | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p31, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikidata/) | [`Q1307834`](https://www.wikidata.org/wiki/Q1307834) | exact match | (observed) | Wikidata item 'Unit propagation' (procedure of automated theorem proving), enwiki sitelink en:Unit_propagation, fetched from Special:EntityData rev 1752527097 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the item is unit propagation, the record's concept; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Unit propagation' (procedure of automated theorem proving), enwiki sitelink Unit propagation, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikipedia/) | [`en:Unit_propagation`](https://en.wikipedia.org/wiki/Unit_propagation) | exact match | (observed) | enwiki sitelink of Wikidata Q1307834 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the item is unit propagation, the record's concept; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Unit propagation' is an article, not a redirect, with wikibase_item=Q1307834 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
