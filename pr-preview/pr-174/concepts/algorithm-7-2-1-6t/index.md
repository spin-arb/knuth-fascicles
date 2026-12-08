# Algorithm 7.2.1.6T (Ternary tree preorder codes, answer 20)

> Answer to exercise 20(b): Algorithm P adapted to list the preorder degree sequences b1...b_{3n+1} of all ternary trees with n internal nodes; Zaks notes index codes z with z_{k-1} < z_k <= 3k-2 are simpler still.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-1-6t/

Concept `algorithm-7-2-1-6t`, type algorithm.

# Algorithm 7.2.1.6T (Ternary tree preorder codes, answer 20)

Answer to exercise 20(b): Algorithm P adapted to list the preorder degree sequences b1...b_{3n+1} of all ternary trees with n internal nodes; Zaks notes index codes z with z_{k-1} < z_k <= 3k-2 are simpler still.

- **Record**: `algorithm-7-2-1-6t` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6t.toml))
- **Type**: algorithm
- **Aliases**: Algorithm T (7.2.1.6, answer 20)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/exercises/), p. 49 (draft pagination); observed): Treat 3 as '(' and 0 as ')': the same right-to-left scan and spread as Algorithm P with stride 3, over N = 3n+1 positions.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz) p.49; answer 20(b) p.49

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/exercises/), p. 49 (draft pagination); observed): Exercise 20(a), generalising Lemma 2.3.1P: a sequence is the preorder degree sequence of an extended tree iff its running count of 'slots' stays positive until the end (proved by induction).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz) p.49; answer 20 p.49
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/exercises/), p. 36 (draft pagination); observed): Ternary trees with n internal nodes number binom(3n,n)/(2n+1) (exercise 36's hint).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz) p.36; exercise 36 p.36

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/exercises/), p. 49 (draft pagination); observed): S. Zaks, Theoretical Comp. Sci. 10 (1980).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz) p.49

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-T` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-T` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.1.6P (Nested parentheses in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-1-6p/) | (observed) | pf4a answer 20 p.49 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/oeis/) | [`A001764`](https://oeis.org/A001764) | related | (observed) | entry name 'a(n) = binomial(3*n,n)/(2*n+1) (enumerates ternary trees and also noncrossing trees).' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: entry and name re-read in the pinned file (oeis.org entry JSON, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikidata/) | [`Q7263850`](https://www.wikidata.org/wiki/Q7263850) | related | (observed) | Wikidata item for the English Wikipedia article 'Ternary tree' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'ternary tree' (tree data structure in which each node has at most three child nodes, usually distinguished as "left", “mid” and "right"), enwiki sitelink Ternary tree, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikipedia/) | `en:Ternary tree` | related | (observed) | article title confirmed as a sitelink of Q7263850 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Ternary tree' is an article, not a redirect, with wikibase_item=Q7263850 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
