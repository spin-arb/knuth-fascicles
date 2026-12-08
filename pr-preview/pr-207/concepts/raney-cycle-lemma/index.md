# Raney's cycle lemma

> If b1...bN are nonnegative integers with f = N - (b1+...+bN) > 0, exactly f cyclic shifts are valid preorder degree sequences of forests; this gives combinatorial proofs of Catalan formulas and a way to generate random forests with a prescribed degree distribution.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/raney-cycle-lemma/

Concept `raney-cycle-lemma`, type theorem.

# Raney's cycle lemma

If b1...bN are nonnegative integers with f = N - (b1+...+bN) > 0, exactly f cyclic shifts are valid preorder degree sequences of forests; this gives combinatorial proofs of Catalan formulas and a way to generate random forests with a prescribed degree distribution.

- **Record**: `raney-cycle-lemma` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/raney-cycle-lemma.toml))
- **Type**: theorem
- **Aliases**: cycle lemma

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/exercises/), p. 62 (draft pagination); observed): Random forest with n_j nodes of degree j: shuffle a string with those multiplicities, find the f valid shifts in one left-to-right pass, and choose one uniformly; t-ary trees are the case n0 = (t-1)n+1, n_t = n.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz) p.62; answer 61(b,c) p.62

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/exercises/), p. 38 (draft pagination); observed): For nonnegative b1...bN with f = N - b1 - ... - bN \> 0, exactly f of the cyclic shifts b_{j+1}...b_N b_1...b_j are preorder degree sequences of forests (the property of exercise 20).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz) p.38; exercise 61 p.38
- **proof** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/exercises/), p. 62 (draft pagination); observed): With c_j = 1 - b_j \<= 1 extended periodically and partial sums sigma_j, each level x is first reached at a well-defined index j(x), increasing in x with j(x+f) = j(x)+N; the valid shifts are those by j(x) mod N for x = 1..f.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz) p.62; answer 61 p.62

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/exercises/), p. 62 (draft pagination); observed): Alonso, Remy and Schott, Algorithmica 17 (1997), give a more general algorithm; the lemma's history is in answer 2.3.4.4-32.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz) p.62; answer 61 p.62

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Uniformly random binary trees and forests: shape](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/random-binary-tree/) | (observed) | pf4a exercises 60-62 p.15-16, 38 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05A19`](https://zbmath.org/classification/?q=cc%3A05A19) Combinatorial identities, bijective combinatorics | broader external class | (observed) | code and label 'Combinatorial identities, bijective combinatorics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q270513`](https://www.wikidata.org/wiki/Q270513) | related | (observed) | Wikidata item 'Catalan number' (recursive integer sequence), enwiki sitelink en:Catalan_number, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: gives combinatorial proofs of Catalan formulas; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Catalan number' (recursive integer sequence), enwiki sitelink Catalan number, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Catalan_number`](https://en.wikipedia.org/wiki/Catalan_number) | related | (observed) | enwiki sitelink of Wikidata Q270513 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: gives combinatorial proofs of Catalan formulas; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Catalan number' is an article, not a redirect, with wikibase_item=Q270513 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
