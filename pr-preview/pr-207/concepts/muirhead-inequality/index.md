# Muirhead's inequality

> For partitions alpha and beta of n with m parts, the symmetric mean of x^alpha is at least that of x^beta for all nonnegative x exactly when alpha majorizes beta; Muirhead's 1903 paper is the earliest known appearance of majorization.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/muirhead-inequality/

Concept `muirhead-inequality`, type theorem.

# Muirhead's inequality

For partitions alpha and beta of n with m parts, the symmetric mean of x^alpha is at least that of x^beta for all nonnegative x exactly when alpha majorizes beta; Muirhead's 1903 paper is the earliest known appearance of majorization.

- **Record**: `muirhead-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/muirhead-inequality.toml))
- **Type**: theorem
- **Aliases**: symmetrical means inequality

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/), p. 24 (draft pagination); observed): Exercise 58 (symmetrical means): (1/m!) sum over permutations of x_p1^a1...x_pm^am \>= the same with b's, for all x \>= 0, iff alpha majorizes beta.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.24
- **proof** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/), p. 61 (draft pagination); observed): Answer 58: necessity by setting x_1 = ... = x_k = x, the rest 1, and letting x grow; sufficiency by checking one covering step, where the difference is a nonnegative sum.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.61

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/), p. 61 (draft pagination); observed): R. F. Muirhead, Proc. Edinburgh Math. Soc. 21 (1903); an equivalent definition by M. O. Lorenz (1905).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.61

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/majorization/) | (observed) | pf3b:7.2.1.4 p.24 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz)): the condition |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 58](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/#ex-58-about) | establishes | prove | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`26D15`](https://zbmath.org/classification/?q=cc%3A26D15) Inequalities for sums, series and integrals | broader external class | (observed) | code and label 'Inequalities for sums, series and integrals' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: inequalities for sums; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Inequalities for sums, series and integrals' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.24 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.61 (sha256 27406c17…, fetched afresh, digest checked): exercise 58 compares symmetrical means, sums of monomials in nonnegative x; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05A20`](https://zbmath.org/classification/?q=cc%3A05A20) Combinatorial inequalities | related | (observed) | code and label 'Combinatorial inequalities' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: combinatorial inequalities; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial inequalities' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.61 (sha256 27406c17…, fetched afresh, digest checked): answer 58 proves it through majorization of partitions; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q930173`](https://www.wikidata.org/wiki/Q930173) | exact match | (provisional) | Wikidata item 'Muirhead's inequality' (theorem), enwiki sitelink en:Muirhead's_inequality, fetched from Special:EntityData rev 2523564672 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Muirhead's_inequality`](https://en.wikipedia.org/wiki/Muirhead's_inequality) | exact match | (provisional) | enwiki sitelink of Wikidata Q930173 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
