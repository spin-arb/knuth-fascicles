# Nim sum (bitwise exclusive or)

> The bitwise exclusive or x ^ y of nonnegative integers, named for its role in Nim, where a position is lost exactly when the piles' nim sum is zero.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/nim-sum/

Concept `nim-sum`, type mathematical-object.

# Nim sum (bitwise exclusive or)

The bitwise exclusive or x ^ y of nonnegative integers, named for its role in Nim, where a position is lost exactly when the piles' nim sum is zero.

- **Record**: `nim-sum` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/nim-sum.toml))
- **Type**: mathematical-object
- **Aliases**: xor, exclusive or, x ^ y

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/7.1.3/), p. 2 (draft pagination); observed): x ^ y, the bitwise XOR of nonnegative integers, called the nim sum because of its role in the game of Nim (pf1a p.2). A Nim position with piles a1..ak is lost for the player to move iff a1 ^ ... ^ ak = 0 (exercise 9, answer citing Bouton 1901-02). Grundy-value rule (exercise 8, Sprague 1936 / Grundy 1939): if x = mex S and y = mex T then x ^ y = mex((S ^ y) U (x ^ T)), so two piles of sizes x and y play like one pile of size x ^ y.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz) p.2

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/7.1.3/exercises/), p. 71 (draft pagination); observed): Mex characterisation behind Nim (answer 9): a nonnegative k \< x XOR y exists iff there is i \< x with i XOR y \< x XOR y or j \< y with x XOR j \< x XOR y; so piles x and y are equivalent to one pile x XOR y, and k piles to one pile a_1 XOR ... XOR a_k.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz) p.71 (answer 9)
- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/7.1.3/), p. 2 (draft pagination); observed): Algebra: associative, commutative, x ^ x = 0, x ^ 0 = x; the additive group of Conway's field (exercise 10).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz) p.2
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/7.1.3/exercises/), p. 71 (draft pagination); observed): Exercise 8 (Sprague-Grundy rule): x XOR y is not in (S XOR y) U (x XOR T) since x not in S, y not in T; and for k \< x XOR y, compare binary strings at the leftmost bit where k and x XOR y differ: that bit is 1 in exactly one of x, y, say x, and then k XOR y \< x, so k XOR y lies in S and k in S XOR y. Credited to Sprague (Tohoku Math. J. 41, 1936) and Grundy (Eureka 2, 1939).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz) p.71 (answer 8)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.2 (x ^ y is called the nim sum) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Nim (game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/nim/) | (observed) | pf1a exercise 9 p.52; answer 9 p.71 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |
| → requires | [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/minimal-excludant/) | (observed) | pf1a exercise 8 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Nim multiplication (Conway's field)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/nim-multiplication/) | (observed) | pf1a exercise 10 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Nim (game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/nim/) | (observed) | pf1a exercise 9 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/oeis/) | [`A003987`](https://oeis.org/A003987) | exact match | (observed) | OEIS A003987 name 'Table of n XOR m (or Nim-sum of n and m) read by antidiagonals with m>=0, n>=0.' read 2026-12-08 (oeis.org JSON); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: nim sum, the bitwise XOR named after the game Nim; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: OEIS A003987 name read 2026-12-04: 'Table of n XOR m (or Nim-sum of n and m) read by antidiagonals with m>=0, n>=0.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`91A46`](https://zbmath.org/classification/?q=cc%3A91A46) Combinatorial games | related | (observed) | code and label 'Combinatorial games' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: nim sum, the bitwise XOR named after the game Nim; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Combinatorial games' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q498186`](https://www.wikidata.org/wiki/Q498186) | broader external class | (observed) | item Q498186 'exclusive or', enwiki sitelink 'Exclusive or', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: nim sum, the bitwise XOR named after the game Nim; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Exclusive or' is about Q498186 ('exclusive or') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | [`en:Exclusive_or`](https://en.wikipedia.org/wiki/Exclusive_or) | broader external class | (observed) | 'Exclusive or' is the enwiki sitelink of Q498186 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: nim sum, the bitwise XOR named after the game Nim; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q2392819`](https://www.wikidata.org/wiki/Q2392819) | related | (observed) | item Q2392819 'nimber', enwiki sitelink 'Nimber', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: nim sum, the bitwise XOR named after the game Nim; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Nimber' is about Q2392819 ('nimber') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | [`en:Nimber`](https://en.wikipedia.org/wiki/Nimber) | related | (observed) | 'Nimber' is the enwiki sitelink of Q2392819 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: nim sum, the bitwise XOR named after the game Nim; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
