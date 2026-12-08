# The tot-tibi problem (Proteus verse enumeration)

> How many of the 8! orderings of the words of Bauhuis's Latin hexameter 'Tot tibi sunt dotes, Virgo, quot sidera caelo' still scan as a hexameter? Prestet, Wallis, Leibniz, Whitworth and Hartley gave 2196, 3276, 3096, 2580 and 2880; James Bernoulli's 3312, found by what is now the backtrack method, i

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tot-tibi-problem/

Concept `tot-tibi-problem`, type puzzle.

# The tot-tibi problem (Proteus verse enumeration)

How many of the 8! orderings of the words of Bauhuis's Latin hexameter 'Tot tibi sunt dotes, Virgo, quot sidera caelo' still scan as a hexameter? Prestet, Wallis, Leibniz, Whitworth and Hartley gave 2196, 3276, 3096, 2580 and 2880; James Bernoulli's 3312, found by what is now the backtrack method, is correct.

- **Record**: `tot-tibi-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/tot-tibi-problem.toml))
- **Type**: puzzle
- **Aliases**: Bauhuis's verse, Proteus verses, permutable poetry, scannable permutations of 'Tot tibi sunt dotes'

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/), p. 15 (draft pagination); observed): Words and quantities (23): tot, sunt, quot long; dotes, caelo long-long; sidera long-short-short; tibi short-short or short-long; Virgo long-long or long-short. A hexameter (22) is four feet each dactyl (long-short-short) or spondee (long-long), a dactyl, then a spondee or trochee: 32 patterns.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.15 (displays (22)-(23))

### How it works

- **method** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/), p. 17 (draft pagination); observed): Bernoulli succeeded by an exhaustive, carefully indented case analysis that is the backtrack method; the problem is a special case of exact cover (Section 7.2.2).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.17

### Cost and measurements

- **data** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/exercises/), p. 31 (draft pagination); observed): Exactly 3312 permutations scan (answer 21): 2304 with tibi short-short and Virgo long-long and 432 with tibi short-long and Virgo long-short, when the fifth foot does not start inside a word, plus 576 where it starts in the middle of caelo, dotes or Virgo.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.31 (answer 21); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) brute force over all 40320 orders gives 3312, split 2736 = 2304 + 432 with no word broken at the fifth foot and 576 with one

### Examples

- **example** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/exercises/), p. 31 (draft pagination); observed): Exercise 20: the 1617 Dresden verse 'Dant tria jam Dresdae ...' (Kleppis) has 24480 scannable permutations, against Leibniz's 45870.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.31 (answer 20); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) 24480 by brute force, under our own assignment of syllable quantities (Dant, jam, ceu, sol, dat long; tria short-short; Dresdae, lucem long-long; lumina long-short-short), which the draft does not print

### History

- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/), p. 16 (draft pagination); observed): Puteanus (1617) printed 1022 permutations (one per star in Ptolemy's catalogue; actually 1020 distinct), 139 of them with tibi short-long (verses 329 and 1022 of display (20)); Prestet 2196 (1675) then 3276 (1689); Wallis 3096 (1685); an anonymous reviewer, almost certainly Leibniz, 2580 (1686); Whitworth and Hartley 2880 (1902); Bernoulli 3312 (1692 lecture, proof in Ars Conjectandi 1713).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.16 (pp.14-17; answers 19, 22); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) all seven verses of (20) and the original (19) scan; only 329 and 1022 need tibi short-long

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/backtracking/) | (observed) | pf4b:7.2.1.7 p.17: Bernoulli's derivation adhered to the backtrack method ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz)) |
| → reduces-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/exact-cover-problem/) | (observed) | pf4b:7.2.1.7 p.17: readily solved as a special case of exact cover ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz)) |
| → attributed-to | `person:james-bernoulli` (no concept record yet) | (observed) | pf4b:7.2.1.7 p.16: first correct count, 3312 ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf4b-history-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf4b-history-concepts/) | `research/inventory/pf4b-history-concepts/` | – | 3 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | broader external class | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.15: counting permutations of eight words subject to a metrical pattern; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`01A45`](https://zbmath.org/classification/?q=cc%3A01A45) History of mathematics in the 17th century | related | (provisional) | code and label 'History of mathematics in the 17th century' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz), sha256 95204027…) pp.14-17: 1617-1713 attempts; match strength is a classification judgement, not yet second-read |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q798554`](https://www.wikidata.org/wiki/Q798554) | related | (provisional) | Wikidata item 'backtracking' (class of algorithm), enwiki sitelink en:Backtracking, fetched from Special:EntityData rev 2530029124 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: Bernoulli's count was found by the backtrack method |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | related | (provisional) | enwiki sitelink of Wikidata Q798554 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: Bernoulli's count was found by the backtrack method |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
