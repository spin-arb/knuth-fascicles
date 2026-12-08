# Conflict-driven clause learning (CDCL)

> SAT solving by building a trail of decisions and forced literals, learning a clause from each conflict and backjumping, instead of exploring a backtrack tree.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/conflict-driven-clause-learning/

Concept `conflict-driven-clause-learning`, type technique.

# Conflict-driven clause learning (CDCL)

SAT solving by building a trail of decisions and forced literals, learning a clause from each conflict and backjumping, instead of exploring a backtrack tree.

- **Record**: `conflict-driven-clause-learning` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/conflict-driven-clause-learning.toml))
- **Type**: technique
- **Aliases**: CDCL solver, trail, decision level

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 62 (draft pagination); observed): A trail L0 L1 ... L(F-1) is a sequence of strictly distinct literals falsifying no clause. A literal forced by a clause l OR ~a1 OR ... OR ~ak whose a's are on the trail is appended with that clause as its reason; otherwise a new literal is chosen heuristically as a decision (reason Lambda). Decisions split the trail into levels with boundaries 0 = i0 \<= i1 \< i2 \< ...; level 0 holds literals forced by unit clauses, and every other level starts with exactly one decision.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.62
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 63 (draft pagination); observed): l depends directly on l' if the reason of l contains ~l'; 'depends on' is the transitive closure. A literal can depend only on earlier literals, and a literal forced at level d \> 0 depends directly on some literal of level d, hence on the d-th decision.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.63

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 63 (draft pagination); observed): On a conflict (some literal and its complement both forced) learn a clause by conflict analysis, backjump to the highest level of the learned clause's other literals, and assert the clause's remaining literal there.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.63
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 65 (draft pagination); observed): Unit propagation, where most of the time goes, uses two watched literals per clause: a clause need not be examined until one of its first two literals becomes false; then a non-false replacement is sought, and only if none exists does the clause propagate or conflict.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.65

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 63 (draft pagination); observed): waerden(3,3;9): decisions ~6, ~9, ~4 and propagations 3, 5, 8, 2, ~7 lead to forcing both 2 and ~2 (table (113)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.63

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 62 (draft pagination); observed): The idea of learning from unsuccessful choices, rediscovered in the 1990s, proved revolutionary: significant industrial instances with thousands or millions of variables became feasible.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.62

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Clause learning (conflict analysis)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/clause-learning/) | (observed) | pf6a p.63 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| → requires | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/unit-propagation/) | (observed) | pf6a p.62 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| → requires | [Watched literals (lazy clause data structure)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/watched-literals/) | (observed) | pf6a p.65-66 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/satisfiability-problem/) | (observed) | pf6a p.62 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-2c/) | (observed) | pf6a p.62-68 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Purging learned clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/clause-purging/) | (observed) | pf6a p.71 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Literal flushing and restarts in CDCL](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/sat-restarts/) | (observed) | pf6a p.75 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:212`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4b-textxt-212) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4b/) | p. 598, replacement for second paragraph of answer 263 | algorithm | Replaces the second paragraph of answer 263 with a corrected procedure for entering step C7 from C4: stamping the clause's literals, scanning the trail back from the latest of their positions, and locating the literal l'. | (observed) |
| [`err4f6.textxt:44`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f6-textxt-44) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/) | p. 65, replacement for last line of Table 3 | table | Replaces the last line of Table 3 with a note spelling out the previously learned clause denoted ** (seventeen literals). | (observed) |
| [`err4f6.textxt:46`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f6-textxt-46) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/) | p. 66, new sentence at bottom of page | new-text | Adds a sentence at the bottom of page 66: the 'reason' for a literal's current value is kept in a variable R_l. | (observed) |
| [`err4f6.textxt:48`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f6-textxt-48) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/) | p. 68, line $-2$ | algorithm | Corrects an assignment on the last lines of page 68 (Algorithm C): the trail gets the complemented literal, and the variable's VAL is set to 2d plus the literal's sign bit. | (observed) |
| [`err4f6.textxt:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f6-textxt-64) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/) | p. 129, line 11 | typo | In the history, the adjective 'conflict-driven' loses its hyphen. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading) corrected relatedMatch to broadMatch: CDCL is a family of SAT solvers (p.62), as DPLL is; dpll-procedure and Algorithm C carry broadMatch to 68R07 and this record's own CCS SAT facet is broadMatch, so relatedMatch understates it; further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf6a ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz), sha256 a2004921…, digest checked) p.62: p.62 names the new methods CDCL solvers, a kind of SAT solver; the satisfiability class is broader; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p62, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikidata/) | [`Q17008878`](https://www.wikidata.org/wiki/Q17008878) | exact match | (observed) | Wikidata item 'Conflict Driven Clause Learning' (SAT solving algorithm), enwiki sitelink en:Conflict-driven_clause_learning, fetched from Special:EntityData rev 2565970888 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the item is CDCL, the record's concept; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Conflict Driven Clause Learning' (SAT solving algorithm), enwiki sitelink Conflict-driven clause learning, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikipedia/) | [`en:Conflict-driven_clause_learning`](https://en.wikipedia.org/wiki/Conflict-driven_clause_learning) | exact match | (observed) | enwiki sitelink of Wikidata Q17008878 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the item is CDCL, the record's concept; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Conflict-driven clause learning' is an article, not a redirect, with wikibase_item=Q17008878 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
