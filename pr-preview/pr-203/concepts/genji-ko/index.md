# Genji-ko diagrams (set partitions of five)

> A Japanese incense game (from about 1500) whose 52 outcomes are the set partitions of five scents, each drawn as a diagram of five vertical bars joined by horizontals and named after a chapter of the Tale of Genji; the earliest known systematic use of set partitions. The 42 diagrams without crossing

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/genji-ko/

Concept `genji-ko`, type historical-note.

# Genji-ko diagrams (set partitions of five)

A Japanese incense game (from about 1500) whose 52 outcomes are the set partitions of five scents, each drawn as a diagram of five vertical bars joined by horizontals and named after a chapter of the Tale of Genji; the earliest known systematic use of set partitions. The 42 diagrams without crossings correspond to Catalan objects.

- **Record**: `genji-ko` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/genji-ko.toml))
- **Type**: historical-note
- **Aliases**: genji-ko, Genji incense game, genji-mon

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/), p. 17 (draft pagination); observed): Five incense packets burned in turn; guests guess which are the same, i.e. which of the Bell(5) = 52 partitions of {1,...,5} was chosen. Each partition is a diagram of five vertical lines, blocks joined across the top (Fig. 47, read right to left: 12|345, 124|35, 1|24|35). Each of the 52 is named after a chapter of the Tale of Genji (25), in no logical order.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.17 (Fig. 47, display (25)); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) Bell(5) = 52

### Results

- **theorem** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/), p. 23 (draft pagination); observed): The 42 genji-ko diagrams of (25) with no intersecting lines correspond to the 5-node binary trees and forests (noncrossing partitions are Catalan-counted, C5 = 42), a fact learned only in the 20th century.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.23; recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) 42 noncrossing partitions of {1..5}

### Examples

- **example** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/exercises/), p. 32 (draft pagination); observed): Exercise 27 asks how many partitions have a diagram with at most one crossing; the answer notes the diagrams must be made precise (all lines of a block of equal height) and that noncrossing ones number C_n.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.32 (answer 27)

### History

- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/), p. 18 (draft pagination); observed): Japanese followers: Matsunaga found the Bell-number recurrence (26) and counts by block sizes; Arima's Shuki Sanpo (1769) solves Bell(n) = 678570 for n = 11; Saka (1782) found the recurrence (27) for Stirling subset numbers and tabulated n \<= 11; Honda's recursive listing is exercise 24.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.18 (pp.18); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) Bell(11) = 678570

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/set-partition/) | (observed) | pf4b:7.2.1.7 p.17: the 52 partitions of a 5-set ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz)) |
| → counts | [Bell numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bell-number/) | (provisional) | pf4b:7.2.1.7 p.17: 52 = Bell(5) outcomes ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz)) |
| → exemplifies | [Catalan numbers C_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/catalan-number/) | (observed) | pf4b:7.2.1.7 p.23: the 42 noncrossing diagrams ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz)) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`01A27`](https://zbmath.org/classification/?q=cc%3A01A27) History of Japanese mathematics | broader external class | (provisional) | code and label 'History of Japanese mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz), sha256 95204027…) pp.17-18: the game, its diagrams and the Japanese work it inspired; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A18`](https://zbmath.org/classification/?q=cc%3A05A18) Partitions of sets | related | (provisional) | code and label 'Partitions of sets' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.17: diagrams of all set partitions of {1..5}; match strength is a classification judgement, not yet second-read |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/oeis/) | [`A016098`](https://oeis.org/A016098) | related | (observed) | OEIS A016098 name read 2026-12-08: 'Number of crossing set partitions of {1,2,...,n}.' ([`research/inventory/pf4b-history-concepts/data/oeis-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/oeis-20261208.json)); its comments cite the genji-ko chapter heads for Bell(5) = 52 and their crossing cases; pf4b p.23 counts the 42 noncrossing ones, the complement (52 - 42 = 10 crossing) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1797580`](https://www.wikidata.org/wiki/Q1797580) | related | (provisional) | Wikidata item 'kōdō' (art of appreciating Japanese incense), enwiki sitelink en:Kōdō, fetched from Special:EntityData rev 2343949727 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: genji-ko is a game of kodo, the item's art of Japanese incense; the record does not name kodo, so not broadMatch |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Kōdō`](https://en.wikipedia.org/wiki/Kōdō) | related | (provisional) | enwiki sitelink of Wikidata Q1797580 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: genji-ko is a game of kodo, the item's art of Japanese incense; the record does not name kodo, so not broadMatch |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
