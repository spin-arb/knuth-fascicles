# Clause learning (conflict analysis)

> Turn each conflict into a new clause implied by the current ones, by resolving the conflict clause with the reasons of its latest literals until one literal of the current level remains.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/clause-learning/

Concept `clause-learning`, type technique.

# Clause learning (conflict analysis)

Turn each conflict into a new clause implied by the current ones, by resolving the conflict clause with the reasons of its latest literals until one literal of the current level remains.

- **Record**: `clause-learning` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/clause-learning.toml))
- **Type**: technique
- **Aliases**: learned clause, conflict clause, backjumping, learned-clause minimisation

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 63 (draft pagination); observed): A conflict clause on level d has the form ~l OR ~a1 OR ... OR ~ak with l and all a_i on the trail, l and at least one a_i on level d, l rightmost on the trail; l is not the decision, so it has a reason l OR ~a'1 OR ... OR ~a'k'.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.63
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 64 (draft pagination); observed): Learned clauses need not contain any decision variable (exercise 255), and may be long even when the input clauses are short.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.64

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 63 (draft pagination); observed): Resolve the conflict clause with the reason of its rightmost level-d literal; while the result still contains more than one literal of level d, repeat. The end result ~l' OR ~b1 OR ... OR ~br has exactly one literal l' on level d and the b's on lower levels.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.63
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 64 (draft pagination); observed): Backjump: discard trail levels above d' = the highest level among b1...br and append ~l' to level d' with the learned clause as its reason; propagation resumes as if the clause had always been present. On waerden(3,3;9), the conflict of trail (113) yields the clause 46, and level 2's decision on x9 proves to have been unnecessary (trail (114)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.64
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 64 (draft pagination); observed): Efficient construction: stamp the literals of the conflict clause with a fresh number s, collect the lower-level ones (above level 0) as the b's, count the stamped level-d literals, and walk back along the trail: at each stamped L_t, if the count exceeds 1, stamp the literals of its reason the same way; when the count reaches 1, L_t is the literal l'.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.64
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 65 (draft pagination); observed): Redundant literals: a literal of the learned clause whose reason's other literals are all already in the clause can be resolved away. A 22-literal clause (115) learned on waerden(3,10;97) shrinks by more than half to (116); there learned clauses averaged 19.9 literals before and 11.2 after, and the solver ran about 33% faster (exercise 257).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.65

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 63 (draft pagination); observed): The learned clause is implied by the existing clauses and contains none of them: every subclause of it would already have forced something at a lower level. Since only finitely many clauses exist, learning must eventually find a solution or learn the empty clause.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.63

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Resolution (inference rule on clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/resolution-rule/) | (observed) | pf6a p.63 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/satisfiability-problem/) | (observed) | pf6a p.62-63 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-2c/) | (observed) | pf6a p.68 step C7 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2I (Satisfiability by clause learning; Cook's Method I)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-2i/) | (observed) | pf6a p.61-62 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Conflict-driven clause learning (CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/conflict-driven-clause-learning/) | (observed) | pf6a p.63 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:103`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f6-textxt-103) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/) | p. 184, line 2 of exercise 521 | exercise | Reverses the instruction on line 2 of exercise 521: a learned clause is to be kept, not forgotten. | (observed) |
| [`err4f6.textxt:44`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f6-textxt-44) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/) | p. 65, replacement for last line of Table 3 | table | Replaces the last line of Table 3 with a note spelling out the previously learned clause denoted ** (seventeen literals). | (observed) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p63, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68V15`](https://zbmath.org/classification/?q=cc%3A68V15) Theorem proving (automated and interactive theorem provers, deduction, resolution, etc.) | related | (observed) | code and label 'Theorem proving (automated and interactive theorem provers, deduction, resolution, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p63, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | related | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p63, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q4839679`](https://www.wikidata.org/wiki/Q4839679) | related | (observed) | Wikidata item 'backjumping' (in backtracking algorithms, technique that reduces search space), enwiki sitelink en:Backjumping, fetched from Special:EntityData rev 2565083233 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: alias 'backjumping'; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'backjumping' (in backtracking algorithms, technique that reduces search space), enwiki sitelink Backjumping, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | [`en:Backjumping`](https://en.wikipedia.org/wiki/Backjumping) | related | (observed) | enwiki sitelink of Wikidata Q4839679 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: alias 'backjumping'; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Backjumping' is an article, not a redirect, with wikibase_item=Q4839679 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
