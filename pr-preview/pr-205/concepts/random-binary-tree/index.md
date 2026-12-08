# Uniformly random binary trees and forests: shape

> Uniform distribution on the C_n n-node binary trees (or forests); 7.2.1.6 measures the average depth of each node by position and concludes that a random binary tree is on average the lower half of an ellipse n wide and 4 sqrt(n/pi) deep.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/random-binary-tree/

Concept `random-binary-tree`, type mathematical-object.

# Uniformly random binary trees and forests: shape

Uniform distribution on the C_n n-node binary trees (or forests); 7.2.1.6 measures the average depth of each node by position and concludes that a random binary tree is on average the lower half of an ellipse n wide and 4 sqrt(n/pi) deep.

- **Record**: `random-binary-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/random-binary-tree.toml))
- **Type**: mathematical-object
- **Aliases**: random Catalan tree, shape of a random binary tree

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4a/7.2.1.6/), p. 12 (draft pagination); observed): Ways to sample: rank a random N with Algorithm U (poor once C_n is large, n \> 32 or so); Algorithm W's worm walk; Remy's growth (Algorithm R) in linked form; or the cycle-lemma conversions of exercises 60-62.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4a-ps-gz) p.12; pp.12-16

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4a/7.2.1.6/), p. 15 (draft pagination); observed): Hence the average shape is approximately the lower half of an ellipse n units wide and 4 sqrt(n/pi) levels deep (Ruskey, SIAM J. Algebraic and Discrete Methods 1 (1980)).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4a-ps-gz) p.15
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4a/7.2.1.6/), p. 15 (draft pagination); observed): Average depth of external node m = theta n is 8 sqrt(theta(1-theta)n/pi) - 1 + O(1/sqrt n); for internal node m the same with -1 replaced by -3 (exact formulas in exercises 58-59).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4a-ps-gz) p.15; eq. (31); exercises 58-59 p.37-38

### Cost and measurements

- **data** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4a/7.2.1.6/), p. 15 (draft pagination); observed): Figs. 37 and 38 superimpose all 50-node binary trees drawn with internal node m (symmetric order) at x = m and external node m at x = m + 0.5; the root is most likely to be node 1 or n and least likely to be floor((n+1)/2) or ceil((n+1)/2).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4a-ps-gz) p.15; Figs. 37-38 (pp.14-15)

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Catalan numbers C_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/catalan-number/) | (observed) | pf4a pp.12-15 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6R (Growing a random binary tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-1-6r/) | (observed) | pf4a p.17 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6W (Uniformly random strings of nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-1-6w/) | (observed) | pf4a p.13 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4a-ps-gz)) |
| ← approached by | [Raney's cycle lemma](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/raney-cycle-lemma/) | (observed) | pf4a exercises 60-62 p.15-16, 38 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all3-prepre.ps.gz:464`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#all3-prepre-ps-gz-464) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v3/) | p. 713, lines 6--8 of answer 49 | answer | Answer 49 credits Bruce Reed and Michael Drmota (JACM 2003) with the average height alpha ln n - (3 alpha ln ln n)/(2 alpha - 2) + O(1) and O(1) variance. | (provisional) |
| [`all4a-pre.ps.gz:445`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#all4a-pre-ps-gz-445) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/) | p. 802, end of answer 91 | bibliography | Answer 91 adds a reference on random free trees: H. S. Wilf, Journal of Algorithms 2 (1981). | (observed) |
| [`err3-1e.ps.gz:323`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err3-1e-ps-gz-323) | v3e1 | p. 451, new exercise | new-exercise | New exercise 44: the average height of a random binary search tree. | (observed) |
| [`err3-1e.ps.gz:633`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err3-1e-ps-gz-633) | v3e1 | p. 674, new answer | answer | New answer 44: history of random binary search tree height, ending with Devroye and Reed's average height and variance. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | broader external class | (observed) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`05C80`](https://zbmath.org/classification/?q=cc%3A05C80) Random graphs (graph-theoretic aspects) | related | (observed) | code and label 'Random graphs (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10003752.10010061.10010064` | related | (observed) | concept 'Theory of computation → Randomness, geometry and discrete structures → Generating random combinatorial structures' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q751292`](https://www.wikidata.org/wiki/Q751292) | close match | (observed) | Wikidata item for the English Wikipedia article 'Random binary tree' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'random binary tree' (binary tree selected at random), enwiki sitelink Random binary tree, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | `en:Random binary tree` | close match | (observed) | article title confirmed as a sitelink of Q751292 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Random binary tree' is an article, not a redirect, with wikibase_item=Q751292 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
