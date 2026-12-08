# Algorithm 7.2.2.2I (Satisfiability by clause learning; Cook's Method I)

> Extend a partial assignment literal by literal; when both values of the newest literal falsify clauses, learn their resolvent and back up to where it bites.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-2-2i/

Concept `algorithm-7-2-2-2i`, type algorithm.

# Algorithm 7.2.2.2I (Satisfiability by clause learning; Cook's Method I)

Extend a partial assignment literal by literal; when both values of the newest literal falsify clauses, learn their resolvent and back up to where it bites.

- **Record**: `algorithm-7-2-2-2i` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2i.toml))
- **Type**: algorithm
- **Aliases**: Method I, Method IA

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 61 (draft pagination); observed): Input: m nonempty clauses on x1...xn. Output: either a proof of unsatisfiability (the empty clause is derived) or strictly distinct literals l1...ln satisfying all clauses; resolvents are appended as new clauses C(m+1), ... along the way.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.61

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 61 (draft pagination); observed): Choose a new literal l_d. If some clause C_i is falsified, flip l_d to ~l_d; if some clause C_j is then falsified, add the resolvent C_i \<\> C_j (on the variable of l_d) as a new clause, stop if it is empty, otherwise set d to the largest t with ~l_t in the new clause and repeat the test with the new clause in the role of C_i.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.61
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 61 (draft pagination); observed): The three 'let' choices (next literal, falsified C_i, falsified C_j) are free, so Algorithm I is a family of algorithms. Cook's Method IA picks the literal occurring most often among the currently unsatisfied clauses that have fewest unspecified literals; on clauses (112) it sets 3, 2, 1, finds ~1~2~3 false, flips to ~1, finds 1~2 false and learns ~2~3.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.61
- **invariant** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 61 (draft pagination); observed): At the flip: ~l_d is in C_i and C_i is a subset of {~l1,...,~ld}, while no clause is contained in {~l1,...,~l(d-1)}.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.61

### Results

- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 61 (draft pagination); observed): Termination: each resolvent C_i \<\> C_j lies inside {~l1,...,~l(d-1)}, so it is subsumed by no earlier clause; hence no clause is generated twice and only finitely many clauses exist.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.61

### Cost and measurements

- **cost** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 62 (draft pagination); observed): It handles the anti-maximal-element clauses (99)-(101) in polynomial time (exercise 251), beating every backtrack-based method (Theorem R); Reckhow's experiments (Ph.D. thesis, Toronto, 1976, 81-84) found relatively short refutations.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.62

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 62 (draft pagination); observed): On large problems it fills memory with learned clauses and offers no efficient way to manage them, so it was not seen as practical.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.62

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 61 (draft pagination); observed): Shown by Stephen Cook to his students at Toronto in January 1972 ('Method I'); unpublished for more than forty years. Cook aimed to minimise resolution steps, not running time.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.61

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:alg-I` (no unit record yet) |
| defined | `v4b:7.2.2.2:alg-I` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/satisfiability-problem/) | (observed) | pf6a p.61 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz)) |
| → implements | [Clause learning (conflict analysis)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/clause-learning/) | (observed) | pf6a p.61-62 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz)) |
| → implements | [Resolution (inference rule on clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/resolution-rule/) | (observed) | pf6a p.61 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz)) |
| ← has variant | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-2-2c/) | (provisional) | judgement: both learn clauses by resolution from conflicts (pf6a p.62) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p61, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68V15`](https://zbmath.org/classification/?q=cc%3A68V15) Theorem proving (automated and interactive theorem provers, deduction, resolution, etc.) | related | (observed) | code and label 'Theorem proving (automated and interactive theorem provers, deduction, resolution, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p61, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p61, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q1051925`](https://www.wikidata.org/wiki/Q1051925) | related | (observed) | Wikidata item 'resolution' (in logic, rule of inference), enwiki sitelink en:Resolution_(logic), fetched from Special:EntityData rev 2463938210 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: relation implements:resolution-rule; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'resolution' (in logic, rule of inference), enwiki sitelink Resolution (logic), not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Resolution_(logic)`](https://en.wikipedia.org/wiki/Resolution_(logic)) | related | (observed) | enwiki sitelink of Wikidata Q1051925 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: relation implements:resolution-rule; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Resolution (logic)' is an article, not a redirect, with wikibase_item=Q1051925 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
