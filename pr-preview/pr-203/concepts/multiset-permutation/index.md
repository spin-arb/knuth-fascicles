# Permutation of a multiset

> An arrangement in a row of all the elements of a multiset, equal elements being indistinguishable; Algorithm 7.2.1.2L visits them in lexicographic order. (s,t)-combinations as bit strings and partitions of n via the rim are both permutations of a two-letter multiset.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-permutation/

Concept `multiset-permutation`, type mathematical-object.

# Permutation of a multiset

An arrangement in a row of all the elements of a multiset, equal elements being indistinguishable; Algorithm 7.2.1.2L visits them in lexicographic order. (s,t)-combinations as bit strings and partitions of n via the rim are both permutations of a two-letter multiset.

- **Record**: `multiset-permutation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/multiset-permutation.toml))
- **Type**: mathematical-object
- **Aliases**: multiset permutation, permutations of {n1*x1,...,nt*xt}

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/) [§7.2.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/), p. 1 (draft pagination); observed): Algorithm L takes a1 \<= ... \<= an and visits all permutations of the multiset {a1,...,an} in lexicographic order; for {1,2,2,3} there are 12 of them, beginning 1223, 1232, 1322.
  Evidence: [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.1

### How it works

- **construction** ([pf3a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/) [§7.2.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/), p. 4 (draft pagination); observed): (s,t)-combinations in bit-string form are exactly the permutations of the multiset {s\*0, t\*1}, so Algorithm L generates them.
  Evidence: [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.4
- **construction** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 5 (draft pagination); observed): Partitions of n correspond one-to-one to the permutations of {n\*0, n\*1} with exactly n inversions (the rim's bit string).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.5

## Where it is treated

| How | Section |
|---|---|
| defined | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/) |
| defined | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/) |
| defined | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/) |
| occurs | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) |
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/) |
| occurs | v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.3/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← specialised by | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/combination/) | (observed) | pf3a p.4: (s,t)-combinations as bit strings are the permutations of the multiset {s*0, t*1} |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all3-pre.ps.gz:13`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-pre-ps-gz-13) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/) | p. 34, in exercise 22 | notation | Exercise 22 renames its summation variable from k to p throughout its displayed formulas, avoiding a clash (paired with the same change to answer 22 on p.601, same day). | (observed) |
| [`all3-pre.ps.gz:96`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-pre-ps-gz-96) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/) | p. 601, in answer 22 | notation | Answer 22 renames its variable from k to p in seven places (paired with exercise 22 on p.34, same day). | (observed) |
| [`all3-prepre.ps.gz:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-28) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/) | p. 23, from line -4 and continuing into page 24 | history | A history paragraph is rewritten: Mersenne stated the rule for counting permutations of a multiset (Harmonie Universelle, 1636) with a melody example, and Prestet's 1675 Elemens gave the general rule. | (observed) |
| [`err3-1e.ps.gz:32`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-32) | v3e1 | p. 32, line 3 of exercise 15 | typo | In exercise 15 a sum of multiplicities equals n, not m. | (observed) |
| [`err3-1e.ps.gz:34`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-34) | v3e1 | p. 34, new exercises | new-exercise | New exercises 21-23 on multiset permutations: counting with bounded descents, a correspondence and weighted sums over two-line forms, and DNA strands recombined at random differ more often in an even number of places. | (observed) |
| [`err3-1e.ps.gz:35`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-35) | v3e1 | p. 34, new exercise | new-exercise | New exercise 24: sorting two-line arrays with respect to a relation on pairs, generalizing the intercalation-product factorization (Theorem A). | (observed) |
| [`err3-1e.ps.gz:472`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-472) | v3e1 | p. 583, last three lines of answer 16 | history | Answer 16's attribution is corrected to F. Franklin (1882), with MacMahon's multiset formula (1916). | (provisional) |
| [`err3-1e.ps.gz:476`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-476) | v3e1 | p. 584, new answers | answer | New answers 21-23: counts with bounded descents, the correspondence and weighted sums for multiset permutations, and the DNA parity result. | (observed) |
| [`err3-1e.ps.gz:477`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-477) | v3e1 | p. 584, new answer | answer | New answer 24: sorting two-line arrays with respect to a relation (Guo-Niu Han). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | broader external class | (observed) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: permutations and words (pf2b p.1); second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Permutations, words, matrices' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.1 (sha256 78f5235f…, fetched afresh, digest checked): Algorithm L visits all permutations of a multiset, e.g. of {1,2,2,3}; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q161519`](https://www.wikidata.org/wiki/Q161519) | broader external class | (provisional) | Wikidata item 'permutation' (change of ordering in a (mathematical) set), enwiki sitelink en:Permutation, fetched from Special:EntityData rev 2573815137 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: a permutation of a multiset |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Permutation`](https://en.wikipedia.org/wiki/Permutation) | broader external class | (provisional) | enwiki sitelink of Wikidata Q161519 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: a permutation of a multiset |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q864377`](https://www.wikidata.org/wiki/Q864377) | related | (provisional) | Wikidata item 'multiset' (set (in mathematics) with repetitions allowed), enwiki sitelink en:Multiset, fetched from Special:EntityData rev 2556376707 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: permutations of a multiset |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Multiset`](https://en.wikipedia.org/wiki/Multiset) | related | (provisional) | enwiki sitelink of Wikidata Q864377 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: permutations of a multiset |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
