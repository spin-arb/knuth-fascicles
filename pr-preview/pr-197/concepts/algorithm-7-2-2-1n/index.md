# Algorithm 7.2.2.1N (counting exact covers by bitwise dynamic programming)

> Algorithm N (exercise 40): count exact covers without listing them, by a dynamic program over n-bit item sets, merging partial covers that cover the same set; a bitwise alternative to dancing links.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-2-2-1n/

Concept `algorithm-7-2-2-1n`, type algorithm.

# Algorithm 7.2.2.1N (counting exact covers by bitwise dynamic programming)

Algorithm N (exercise 40): count exact covers without listing them, by a dynamic program over n-bit item sets, merging partial covers that cover the same set; a bitwise alternative to dancing links.

- **Record**: `algorithm-7-2-2-1n` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1n.toml))
- **Type**: algorithm
- **Aliases**: Algorithm N

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/) [§7.2.2.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/7.2.2.1/exercises/), p. 63 (draft pagination); observed): Input: options as n-bit vectors r_1..r_m and a primary-item mask p. Output: the number of solutions. Knuth prints step labels N1-N4 but no title; the title used for this record is ours.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz) p.63

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/) [§7.2.2.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/7.2.2.1/exercises/), p. 64 (draft pagination); observed): Keep a database of pairs (s_j, c_j), s_j a set of items, c_j the number of ways to cover exactly s_j with options seen so far, starting from (0, 1). For each r_k, for every pair with s_j & r_k = 0 insert (s_j + r_k, c_j), adding counts when the set is already present. The answer is the sum of c_j over pairs with s_j & p = p.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz) p.64
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/) [§7.2.2.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/7.2.2.1/exercises/), p. 64 (draft pagination); observed): Improvement: with f_k = r_{k+1} | ... | r_m the OR of future options and u_k = r_k & not f_k (items seen for the last time), discard entries lacking a primary bit of u_k and fold entries on the secondary bits of u_k (answer 40, p.128).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz) p.64

### Cost and measurements

- **cost** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/) [§7.2.2.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/7.2.2.1/exercises/), p. 128 (draft pagination); observed): With the improvement the run ends with at most one entry, and the database never exceeds 2^{nu_k} entries, nu_k the size of the frontier \<p_k r_k f_k\> (bitwise median of the past OR p_k = r_1 | ... | r_{k-1}, r_k and f_k; cf. exercise 7.1.4-55).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz) p.128

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/) [§7.2.2.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/7.2.2.1/exercises/), p. 128 (draft pagination); observed): For n queens as an exact cover problem this is the algorithm of I. Rivin, R. Zabih and J. Lamping, Information Processing Letters 41 (1992), 253-256, who proved the n queens frontier never exceeds 3n items.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz) p.128

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/7.2.2.1/) |
| defined | `v4f5:7.2.2.1:alg-N` (no unit record yet) |
| defined | `v4b:7.2.2.1:alg-N` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4b/7.2.2.1/) |
| defines (unit record) | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f5/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 exercise 40, pp.63-64 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz)): counts its solutions |
| → attributed-to | `person:i-rivin` (no concept record yet) | (observed) | pf5c:7.2.2.1 answer 40, p.128 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz)): printed as 'I. Rivin, R. Zabih, and J. Lamping' for the n queens case |
| → implements | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/bitwise-boolean-operations/) | (observed) | pf5c:7.2.2.1 pp.63-64 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz)): sets as n-bit vectors, AND/OR tests |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (observed) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.63: exercise 40 counts the solutions of an exact cover problem without constructing them; exact enumeration is related, not the algorithm class; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.64: steps N1-N4 are a bitwise combinatorial algorithm on n-bit item sets; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikidata/) | [`Q380679`](https://www.wikidata.org/wiki/Q380679) | broader external class | (observed) | item Q380679, dynamic programming: problem optimization method that simplifies a complicated problem by decomposing it into simpler subproblems recursively (enwiki 'Dynamic programming', rev 2567766024), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.64: the database of pairs (s_j, c_j) holds the number of ways to cover each item set exactly, extended row by row and merged on equal sets: a dynamic program over subsets (the term is not Knuth's on this page); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikipedia/) | [`en:Dynamic_programming`](https://en.wikipedia.org/wiki/Dynamic_programming) | broader external class | (observed) | article title is the enwiki sitelink of Q380679 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.64: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | related | (observed) | item Q388260, exact cover: disjoint family of sets, drawn from a larger collection, with the same union as the whole collection (enwiki 'Exact cover', rev 1941414171), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.63: the algorithm counts the solutions of an exact cover problem; related to the problem, not an instance of it; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikipedia/) | [`en:Exact_cover`](https://en.wikipedia.org/wiki/Exact_cover) | related | (observed) | article title is the enwiki sitelink of Q388260 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.63: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
