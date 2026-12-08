# Satisfiability threshold (phase transition of random k-SAT)

> The clause density alpha_k at which random k-SAT abruptly turns from almost surely satisfiable to almost surely unsatisfiable.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/sat-threshold/

Concept `sat-threshold`, type mathematical-object.

# Satisfiability threshold (phase transition of random k-SAT)

The clause density alpha_k at which random k-SAT abruptly turns from almost surely satisfiable to almost surely unsatisfiable.

- **Record**: `sat-threshold` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sat-threshold.toml))
- **Type**: mathematical-object
- **Aliases**: phase transition, crossover point, satisfiability threshold alpha_k

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 50 (draft pagination); observed): alpha_k = lim_{n -\> infinity} S_{k,n}/n (eq. (81)), where S_{k,n} is the expected stopping time of random kSAT on n variables.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.50

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 51 (draft pagination); observed): Proved bounds for k = 3 (eq. (82)): liminf S_{3,n}/n \>= 3.52 and limsup S_{3,n}/n \<= 4.49 (Kaporis, Kirousis and Lalas, Random Structures & Algorithms 28 (2006); Diaz, Kirousis, Mitsche and Perez-Gimenez, Theor. Comp. Sci. 410 (2009)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.51
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 51 (draft pagination); observed): Sharp threshold (Friedgut, J. Amer. Math. Soc. 12 (1999)): for k \>= 2 there are functions alpha_k(n) with S_k(floor((alpha_k(n) - eps) n), n) -\> 1 and S_k(floor((alpha_k(n) + eps) n), n) -\> 0 for every eps \> 0 (eq. (83)); they need not converge and might oscillate like the wobble function of 5.2.2-(47).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.51
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 51 (draft pagination); observed): alpha_2 = 1 (Theorem C); in the author's trial of 1000 random 2SAT problems on a million variables, 999 were satisfiable with 960,000 clauses and none with 1,040,000.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.51

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 50 (draft pagination); observed): Selman, Mitchell and Levesque (Artificial Intelligence 81 (1996), 17-29) observed a dramatic drop in satisfiability of random 3SAT beyond about 4.27n clauses, sharpening as n grows (Fig. 46).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.50
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 51 (draft pagination); observed): Hardness peaks at the threshold: for large n, random 3SAT with 4.3n clauses typically takes orders of magnitude longer than with 4n or 4.6n; rare unsatisfiable instances with about 3.9n clauses are tougher still.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.51
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 51 (draft pagination); observed): Estimates: alpha_3 = 4.26675 +- 0.00015 from survey-propagation heuristics (Mertens, Mezard and Zecchina, RSA 28 (2006)); alpha_4 ~ 9.931, alpha_5 ~ 21.12, alpha_6 ~ 43.37, alpha_7 ~ 87.79; alpha_k = Theta(2^k) (exercise 195), and alpha_k is a constant for all sufficiently large k (Ding, Sly and Sun, STOC 47 (2015)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.51

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/), p. 51 (draft pagination); observed): As of the draft, the existence of the limit alpha_k is unproved in general (in particular for k = 3) despite overwhelming empirical evidence.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz) p.51

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Random k-SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/random-k-sat/) | (observed) | pf6a p.50 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz)) |
| → analyses | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/satisfiability-problem/) | (observed) | pf6a p.51 (hardness near the threshold) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Survey propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/survey-propagation/) | (observed) | pf6a p.91 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Theorem 7.2.2.2C (the 2SAT threshold is 1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/theorem-7-2-2-2c/) | (observed) | pf6a p.51-52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:136`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f6-textxt-136) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f6/) | p. 221, replacement for last line of answer 195 | bibliography | Replaces the last line of answer 195 with a citation of Coja-Oghlan and Panagiotou, Advances in Math. 288 (2016), 985-1068. | (observed) |
| [`err4f6.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f6-textxt-39) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f6/) | p. 51, the line after {\eq(82)} | bibliography | Adds a citation (M. Hajiaghayi and G. B. Sorkin, arXiv math/0310193, 2003) ahead of Kaporis et al. in the bracketed references after (82) on random 3SAT thresholds. | (observed) |
| [`err4f6.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f6-textxt-40) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f6/) | p. 51, line $-9$ | bibliography | Fills in the page numbers (59-68) for a STOC 2015 paper previously cited as 'to appear'. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`68Q87`](https://zbmath.org/classification/?q=cc%3A68Q87) Probability in computer science (algorithm analysis, random structures, phase transitions, etc.) | broader external class | (observed) | code and label 'Probability in computer science (algorithm analysis, random structures, phase transitions, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading) corrected closeMatch to broadMatch: closeMatch claims near coextension, but 68Q87 is the whole of probability in computer science, of which phase transitions are one listed topic; the k-SAT threshold of pp.50-52 is a special case; further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label 'Probability in computer science (algorithm analysis, random structures, phase transitions, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf6a ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc6a-ps-gz), sha256 a2004921…, digest checked) pp.50-51: pp.50-51 discuss the 'phase transition' of random k-SAT and its satisfiability threshold; phase transitions are one listed topic of 68Q87, broader; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | related | (observed) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p50, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/acm-ccs-2012/) | `10003752.10010061` | broader external class | (observed) | concept 'Theory of computation → Randomness, geometry and discrete structures' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p50, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikidata/) | [`Q875276`](https://www.wikidata.org/wiki/Q875276) | related | (observed) | Wikidata item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink en:Boolean_satisfiability_problem, fetched from Special:EntityData rev 2572851062 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the threshold between satisfiable and unsatisfiable random k-SAT; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink Boolean satisfiability problem, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikipedia/) | [`en:Boolean_satisfiability_problem`](https://en.wikipedia.org/wiki/Boolean_satisfiability_problem) | related | (observed) | enwiki sitelink of Wikidata Q875276 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the threshold between satisfiable and unsatisfiable random k-SAT; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Boolean satisfiability problem' is an article, not a redirect, with wikibase_item=Q875276 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
