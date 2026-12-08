# Purging learned clauses

> Periodically discard about half of the learned clauses, keeping those with small literal block distance and, among ties, high clause activity.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/clause-purging/

Concept `clause-purging`, type technique.

# Purging learned clauses

Periodically discard about half of the learned clauses, keeping those with small literal block distance and, among ties, high clause activity.

- **Record**: `clause-purging` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/clause-purging.toml))
- **Type**: technique
- **Aliases**: clause deletion, clause database reduction, clause activity

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 71 (draft pagination); observed): Learned clauses steer the search but slow down propagation, since each must be watched; certificates show many are never needed again.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.71

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 74 (draft pagination); observed): Ranking (author's implementation): RANGE(c) = min(floor(16(p + alpha q)), 255) from the clause's signature (p,q), 0 \<= alpha \<= 1 (eq. (123)); RANGE = 0 for reasons and 256 for clauses satisfied at level 0. With m_j clauses of range j and capacity T, take the largest j \<= 256 with m_j \> 0 and s_j = m_0 + ... + m_(j-1) \<= T (124); keep all clauses of range \< j plus T - s_j tie-breakers of range j.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.74
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 74 (draft pagination); observed): Clause activity (125): ACT(c) = sum over the conflicts i that c helped resolve of varrho^(-i), damping varrho (normally 0.999) independent of the variable-activity factor; in the example the 45 most active of the 59 tie candidates include 8 of the 10 that later proved useful.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.74
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 74 (draft pagination); observed): Schedule: M_p = Delta_p initially; after each purge Delta_p += delta_p and M_p += Delta_p. With Delta_p = 10000 and delta_p = 100, purges occur after about 10000, 20100, 30300, 40600, ..., k Delta_p + C(k,2) delta_p learned clauses, and the kth round starts with about 2 Delta_p + 2k delta_p = 20000 + 200k clauses (exercise 289).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.74

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 72 (draft pagination); observed): waerden(3,10;97): never purging, a run learns about 48 thousand clauses in about 800 megamems; with M_p = 10000 it learns about 50 thousand in about 500 megamems and rarely holds more than 10 thousand in memory.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.72
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 72 (draft pagination); observed): At the first purge (10002 learned, 6252 still present after the discarding of exercise 271), lengths ran from 2 to 24 with median 11; 12 clauses were reasons for trail literals and may not be purged; the target keeps at most 3126, so 3114 of the other 6240 must go.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.72
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 75 (draft pagination); observed): waerden(3,13;160): with purging (Delta_p = 10000, delta_p = 100) 132 gigamems, 9.5 million clauses learned, 503 thousand MEM cells; without purging 7.1 million learned but 4307 gigamems and 102 million cells.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.75

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 74 (draft pagination); observed): With alpha = 15/16 (which favours small p + q and, for equal p + q, small p) and the waerden data, clauses with p = 1, 2, 3, 4, 5 are kept when q \<= 5, 4, 3, 2, 0: s_95 = 12 + 3069 clauses, 45 short of T = 3126, so 45 tie-breakers are taken from the 59 clauses with RANGE 95, (p,q) = (5,1).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.74

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Literal block distance (signature of a learned clause)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/literal-block-distance/) | (observed) | pf6a p.72-74 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Conflict-driven clause learning (CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/conflict-driven-clause-learning/) | (observed) | pf6a p.71 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-2c/) | (observed) | pf6a p.71-75 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Literal block distance (signature of a learned clause)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/literal-block-distance/) | (observed) | pf6a p.72 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:103`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f6-textxt-103) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/) | p. 184, line 2 of exercise 521 | exercise | Reverses the instruction on line 2 of exercise 521: a learned clause is to be kept, not forgotten. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p71, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | related | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p71, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q17008878`](https://www.wikidata.org/wiki/Q17008878) | related | (observed) | Wikidata item 'Conflict Driven Clause Learning' (SAT solving algorithm), enwiki sitelink en:Conflict-driven_clause_learning, fetched from Special:EntityData rev 2565970888 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: relation applied-to:conflict-driven-clause-learning; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Conflict Driven Clause Learning' (SAT solving algorithm), enwiki sitelink Conflict-driven clause learning, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Conflict-driven_clause_learning`](https://en.wikipedia.org/wiki/Conflict-driven_clause_learning) | related | (observed) | enwiki sitelink of Wikidata Q17008878 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: relation applied-to:conflict-driven-clause-learning; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Conflict-driven clause learning' is an article, not a redirect, with wikibase_item=Q17008878 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
