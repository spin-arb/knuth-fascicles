# Algorithm 7.2.1.7N (compositions with parts at most q)

> Answer 16's five-step algorithm that visits all compositions of n with every part at most q, in decreasing lexicographic order; Narayana Pandita (1356) gave essentially this procedure with the strings reversed. It makes F^(q)(n+q-1) visits.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-7n/

Concept `algorithm-7-2-1-7n`, type algorithm.

# Algorithm 7.2.1.7N (compositions with parts at most q)

Answer 16's five-step algorithm that visits all compositions of n with every part at most q, in decreasing lexicographic order; Narayana Pandita (1356) gave essentially this procedure with the strings reversed. It makes F^(q)(n+q-1) visits.

- **Record**: `algorithm-7-2-1-7n` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-7n.toml))
- **Type**: algorithm
- **Aliases**: Algorithm N (answer 7.2.1.7-16), Narayana's composition generator

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/exercises/), p. 30 (draft pagination); observed): Input n \>= 1 and q \>= 1. Visits every composition a1 ... at of n with 1 \<= aj \<= q exactly once, in decreasing lexicographic order; for n = 7, q = 3 there are 44, from 331 to 1111111.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.30 (answer 16, steps N1-N5); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) the 44 compositions for n = 7, q = 3 equal the printed list; for q <= 5, n <= 15 every composition is visited once, in decreasing lexicographic order

### How it works

- **method** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/exercises/), p. 30 (draft pagination); observed): Keep the composition in a1..at with a sentinel a0 = 0 and a remainder r. Fill: append as many parts q as fit, then the remainder if positive; visit. Then scan back from the end over trailing 1s; if the scan reaches the sentinel, stop; otherwise decrease that part by one, set r to the total of what follows it plus one, truncate after it, and fill again.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.30 (answer 16)

### Cost and measurements

- **cost** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/exercises/), p. 30 (draft pagination); observed): Visits V(n) = F^(q)(n+q-1) = Theta(alpha_q^n) (qth-order Fibonacci, exercise 5.4.2-7). The tests in the backward scan number X(n) = X(n-1) + ... + X(n-q) + 1 = V(0) + ... + V(n) = (q V(n) + (q-1) V(n-1) + ... + V(n-q+1) - 1)/(q-1); the fill sets a part to q exactly Y(n) = X(n-q) times; the fill finds r = 0 exactly V(n-q) times.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.30 (answer 17, pp.30-31); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) V, X, Y and the r = 0 count instrumented for q = 2..5, n <= 17: all four relations hold when the scan's final test of the sentinel a0 counts as a test

### History

- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/exercises/), p. 30 (draft pagination); observed): Narayana's sutras 79-80 give essentially this procedure with the strings reversed (decreasing colex), calling it a famous method of old dramatic art; no earlier description is known except for q = 2.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz) p.30 (answer 16)

## Where it is treated

| How | Section |
|---|---|
| defined | `pf4b:7.2.1.7:alg-N` (no unit record yet) |
| defined | `v4f4:7.2.1.7:alg-N` (no unit record yet) |
| defined | `v4a:7.2.1.7:alg-N` (no unit record yet) |
| defines (unit record) | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) |
| defines (unit record) | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.7/) |
| defines (unit record) | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Morse code sequence (meters of m beats)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/morse-code-sequence/) | (provisional) | pf4b:7.2.1.7 p.2: q = 2 gives the m-beat sequences ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz)) |
| → attributed-to | `person:narayana-pandita` (no concept record yet) | (observed) | pf4b:7.2.1.7 p.26: exercise 16 is credited to Narayana Pandita, 1356 ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz)) |
| ← generalised by | [Morse code sequence (meters of m beats)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/morse-code-sequence/) | (provisional) | pf4b:7.2.1.7 p.2: Narayana's compositions with parts <= q generalise the q = 2 case ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz)) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.30: an algorithm generating combinatorial patterns; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | related | (provisional) | code and label 'Combinatorial aspects of partitions of integers' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.26: compositions (ordered partitions) of n with bounded parts; match strength is a classification judgement, not yet second-read |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q3302331`](https://www.wikidata.org/wiki/Q3302331) | related | (provisional) | Wikidata item 'composition' (mathematical concept), enwiki sitelink en:Composition_(combinatorics), fetched from Special:EntityData rev 2489321935 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the algorithm visits compositions with bounded parts; the item is compositions in general |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Composition_(combinatorics)`](https://en.wikipedia.org/wiki/Composition_(combinatorics)) | related | (provisional) | enwiki sitelink of Wikidata Q3302331 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the algorithm visits compositions with bounded parts; the item is compositions in general |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
