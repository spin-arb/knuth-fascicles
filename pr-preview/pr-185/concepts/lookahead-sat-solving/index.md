# Lookahead (for SAT branching)

> Before branching, tentatively assert candidate literals and propagate, to find forced literals, conflicts and autarkies and to score how much each choice would simplify the problem.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/lookahead-sat-solving/

Concept `lookahead-sat-solving`, type technique.

# Lookahead (for SAT branching)

Before branching, tentatively assert candidate literals and propagate, to find forced literals, conflicts and autarkies and to score how much each choice would simplify the problem.

- **Record**: `lookahead-sat-solving` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lookahead-sat-solving.toml))
- **Type**: technique
- **Aliases**: lookahead SAT solver, failed-literal detection

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 40 (draft pagination); observed): Spending a hundred times as much work per node pays when it shrinks the search tree a thousandfold.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.40

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 40 (draft pagination); observed): Three stages: preselecting promising free variables by cheap scores, nesting the candidates so they can share implied computation, and exploring each candidate's immediate consequences.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.40
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 42 (draft pagination); observed): Failed literal: if propagating l leads to a contradiction, ~l must hold whenever the clauses are satisfiable; it is forced (made proto true) at once.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.42
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 43 (draft pagination); observed): Windfall: a ternary clause (~L OR u OR v) whose L became true and u false as consequences of asserting l0 yields the binary clause (~l0 OR v) for the current subproblem.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.43
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 45 (draft pagination); observed): Necessary assignment: a literal implied both by l0 (through lookahead) and by ~l0 (through BIMP) is forced.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.45

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 39 (draft pagination); observed): With all lookahead heuristics (L+) against none (L0): waerden(3,10;97) 772 Mmu vs 391 Gmu; rand(3,420,100,0) 19 nodes vs 7489 nodes.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.39

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/), p. 40 (draft pagination); observed): The recommended procedure follows Marijn Heule's lookahead solver march as it existed in 2013.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz) p.40

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/satisfiability-problem/) | (observed) | pf6a p.39-40 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| → requires | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/unit-propagation/) | (observed) | pf6a p.41 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| → requires | [Autarky](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/autarky/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| → specialises | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/backtracking/) | (provisional) | judgement: the lookahead idea of Section 7.2.2 (pf5b p.10) specialised to clauses |
| ← implemented by | [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-2l/) | (observed) | pf6a p.39-40 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2X (Lookahead for Algorithm L)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-2x/) | (observed) | pf6a p.40-44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2Y (Double lookahead for Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-2y/) | (observed) | pf6a p.45 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:134`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f6-textxt-134) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/) | p. 214, in answer 153 | algorithm | Refines the heap advice in answer 153: index from 0, with the heap condition r(CAND[k]) <= min of its two children CAND[2k+1], CAND[2k+2], citing Section 5.2.3. | (observed) |
| [`err4f6.textxt:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f6-textxt-28) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/) | p. 41, line 8 after {\eq(67)} | math | In the worked heuristic-score computation after (67), the product h(3)h(6) becomes h(4)h(6). | (observed) |
| [`err4f6.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f6-textxt-29) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/) | p. 41, lines 4--8 after {\eq(67)} | math | Lines 4-8 after (67): the products in the worked heuristic computation take complemented literals (h(2-bar)h(3-bar), h(3-bar)h(5-bar), ...) and an equals sign becomes approximately-equals. | (observed) |
| [`err4f6.textxt:30`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f6-textxt-30) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/) | p. 42, line 5 after {\eq(70)} | math | Adds a missing term h(3-bar)h(4-bar) to the heuristic sum five lines after (70). | (observed) |
| [`err4f6.textxt:31`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f6-textxt-31) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/) | p. 43, in {\eq(71)} | math | Corrects the index range in display (71): the condition 1 < j < E becomes 1 <= j < E. | (observed) |
| [`err4f6.textxt:32`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f6-textxt-32) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/) | p. 43, line 1 after {\eq(71)} | typo | Plural fix on the line after (71): 'proto truth' becomes 'proto truths'. | (observed) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p40, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p40, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10010147.10010178.10010205.10010206` | related | (observed) | concept 'Computing methodologies → Artificial intelligence → Search methodologies → Heuristic function construction' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p40, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q6674930`](https://www.wikidata.org/wiki/Q6674930) | close match | (observed) | Wikidata item 'Look-ahead' (subprocedure that attempts to predict the effects of choosing a branching variable to evaluate or one of its values), enwiki sitelink en:Look-ahead_(backtracking), fetched from Special:EntityData rev 2257021446 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the item is look-ahead in backtracking (predicting a branch's effect); the record is its SAT form; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Look-ahead' (subprocedure that attempts to predict the effects of choosing a branching variable to evaluate or one of its values), enwiki sitelink Look-ahead (backtracking), not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | [`en:Look-ahead_(backtracking)`](https://en.wikipedia.org/wiki/Look-ahead_(backtracking)) | close match | (observed) | enwiki sitelink of Wikidata Q6674930 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the item is look-ahead in backtracking (predicting a branch's effect); the record is its SAT form; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Look-ahead (backtracking)' is an article, not a redirect, with wikibase_item=Q6674930 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
