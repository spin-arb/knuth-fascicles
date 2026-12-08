# Morse code sequence (meters of m beats)

> A sequence of short (one-beat) and long (two-beat) symbols with a fixed total number m of beats; there are F(m+1) of them. Indian prosodists listed, ranked and unranked them, finding the Fibonacci numbers; Hindenburg's school later generated them as the terms of continuants.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/morse-code-sequence/

Concept `morse-code-sequence`, type mathematical-object.

# Morse code sequence (meters of m beats)

A sequence of short (one-beat) and long (two-beat) symbols with a fixed total number m of beats; there are F(m+1) of them. Indian prosodists listed, ranked and unranked them, finding the Fibonacci numbers; Hindenburg's school later generated them as the terms of continuants.

- **Record**: `morse-code-sequence` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/morse-code-sequence.toml))
- **Type**: mathematical-object
- **Aliases**: m-beat rhythm, Fibonacci meter, Pingala-Hemachandra rhythms, matra-vrtta

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/), p. 2 (draft pagination); observed): Treating a short syllable as one beat and a long syllable as two, the patterns with exactly m beats are Morse code sequences of length m; there are F(m+1) of them (exercise 4.5.3-32), 21 for m = 7, listed as (2). Their study led Indian prosodists to the Fibonacci numbers.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.2 (display (2)); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) count F(m+1) for m = 1..15

### How it works

- **method** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/), p. 2 (draft pagination); observed): Unranking (Prakrta Paingala, c. 1320): to find the kth pattern, start from m shorts, write d = F(m+1) - k as a greedy sum of Fibonacci numbers F(j1) + ... + F(jt), and for each j replace the two shorts at beats j-1, j by a long. Example: the 5th pattern of (2) uses 21 - 5 = 16 = F7 + F4.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.2; recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) the rule is a bijection k -> pattern for every m <= 12 and its inverse is ranking; for m = 7 it lists the 21 sequences in colex order with long before short

### Cost and measurements

- **data** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/exercises/), p. 28 (draft pagination); observed): Exercise 3: the millionth 30-beat meter in this colex ranking corresponds to F31 - 10^6 = F28 + F22 + F20 + F18 + F16 + F14 + F9, and the pattern whose longs sit at F5, F8, F10, F16, F18, F27, F30 has rank F31 - (sum) = 314159.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.28 (answer 3); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) F31 = 1346269; both decompositions and the rank 314159 agree; unranking 10^6 and ranking the result return 10^6

### History

- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/), p. 2 (draft pagination); observed): Narayana Pandita generalized to compositions of m with parts \<= q, meeting the qth-order Fibonacci numbers later used in polyphase sorting, with ranking and unranking (exercise 16).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.2
- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/), p. 22 (draft pagination); observed): Hindenburg's school: H. A. Rothe found how to step from a Morse code sequence to its lexicographic successor or predecessor, and J. C. Burkhardt generated them by number of dashes; their aim was listing the terms of the continuant K(x1, ..., xn), Eq. 4.5.3-(4).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.22; recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) K(x1..xn) has F(n+1) terms for n = 1..14

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Algorithm 7.2.1.7N (compositions with parts at most q)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-1-7n/) | (provisional) | pf4b:7.2.1.7 p.2: Narayana's compositions with parts <= q generalise the q = 2 case ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz)) |
| ← generalised by | [Algorithm 7.2.1.7N (compositions with parts at most q)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-1-7n/) | (provisional) | pf4b:7.2.1.7 p.2: q = 2 gives the m-beat sequences ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz)) |
| ← approached by | [Ranking and unranking of poetic meters (Indian prosody)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/indian-prosody-ranking/) | (provisional) | pf4b:7.2.1.7 p.2: the m-beat ranking of Prakrta Paingala extends the n-syllable ranking ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf4b-history-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/pf4b-history-concepts/) | `research/inventory/pf4b-history-concepts/` | – | 3 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`11B39`](https://zbmath.org/classification/?q=cc%3A11B39) Fibonacci and Lucas numbers and polynomials and generalizations | related | (provisional) | code and label 'Fibonacci and Lucas numbers and polynomials and generalizations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.2: the m-beat sequences number F(m+1) and their ranking uses Fibonacci sums; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | broader external class | (provisional) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.2: exact count F(m+1) of the m-beat sequences; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`01A32`](https://zbmath.org/classification/?q=cc%3A01A32) History of Indian mathematics | related | (provisional) | code and label 'History of Indian mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz), sha256 95204027…) pp.1-2: Indian prosody as the source of the concept; match strength is a classification judgement, not yet second-read |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q47577`](https://www.wikidata.org/wiki/Q47577) | related | (provisional) | Wikidata item 'Fibonacci number' (integer in the infinite Fibonacci sequence), enwiki sitelink en:Fibonacci_number, fetched from Special:EntityData rev 2547940216 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: there are F(m+1) Morse code sequences of m beats |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Fibonacci_number`](https://en.wikipedia.org/wiki/Fibonacci_number) | related | (provisional) | enwiki sitelink of Wikidata Q47577 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: there are F(m+1) Morse code sequences of m beats |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q15904388`](https://www.wikidata.org/wiki/Q15904388) | related | (provisional) | Wikidata item 'Sanskrit prosody' (Vedic-era study of poetic metre and verse, one of six Vedangas), enwiki sitelink en:Sanskrit_prosody, fetched from Special:EntityData rev 2517487104 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the meters were studied in Sanskrit prosody |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Sanskrit_prosody`](https://en.wikipedia.org/wiki/Sanskrit_prosody) | related | (provisional) | enwiki sitelink of Wikidata Q15904388 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the meters were studied in Sanskrit prosody |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
