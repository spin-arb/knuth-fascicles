# Langford pairs

> Arrange two copies of each of 1..n in a row of 2n so that the two k's have exactly k entries between them. In 7.2.2 it is recast as a permutation problem on {1..n} union {-1..-n} and solved by Algorithm 7.2.2L, whose list-undo step is the germ of dancing links.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/langford-pairs/

Concept `langford-pairs`, type problem.

# Langford pairs

Arrange two copies of each of 1..n in a row of 2n so that the two k's have exactly k entries between them. In 7.2.2 it is recast as a permutation problem on {1..n} union {-1..-n} and solved by Algorithm 7.2.2L, whose list-undo step is the germ of dancing links.

- **Record**: `langford-pairs` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/langford-pairs.toml))
- **Type**: problem
- **Aliases**: Langford pairing, Langford-Skolem problem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): Duality: if x1...x2n is a solution so is its dual -x^R = (-x2n)...(-x1); breaking this symmetry halves the search.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz) pp.6, 8
- **assumption** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): In Algorithm 7.2.2L the negative sign on a second copy is what records that the entry was forced; dropping the signs breaks the retreat step L5.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz) exercise 17 p.27; answer p.37

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/7.2.2/exercises/), p. 28 (draft pagination); observed): Symmetry breaking between a solution and its dual -x^R: for odd n, the value n sits in the first half (xk = n for some k \<= floor(n/2)) of exactly one of the two; for even n the same test applies to n - 1. Built into Algorithm 7.2.2L with forced placements so that exactly one of each dual pair is visited.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz) exercise 21 p.28; answer p.38

### Results

- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): Permutation form: find permutations x1...x2n of {1..n} union {-1..-n} such that xj = k implies xj+k+1 = -k (1 \<= j \<= 2n, 1 \<= k \<= n); the negative entry marks the second copy.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz) p.6
- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/7.2.2/), p. 7 (draft pagination); observed): Forced placement: k can be placed at position l only if l + k + 1 \<= 2n, so k must appear among x1..x(2n-k-1); e.g. for n = 4 the value 4 must lie in {x1, x2, x3}.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz) p.7

### Cost and measurements

- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/7.2.2/), p. 7 (draft pagination); observed): Search effort for n = 17 (Algorithm L and its refinements): 1.29 trillion nodes plain, 330 billion with forced placements, 160 billion with symmetry breaking.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz) pp.7-8
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/7.2.2/exercises/), p. 28 (draft pagination); observed): Loose Langford pairs (the two copies of k separated by floor(3k/2) - 1 entries instead of k): 1, 1, 0, 2, 4, 20, 0, 156, 516, 2008, 0, 52536, 297800, 1767792, 0, 75678864 solutions for n = 1..16; none when n mod 4 = 3 by a parity argument; n = 15 was also shown impossible by search (397 million nodes, 9.93 gigamems).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz) exercise 22 p.28; answer p.38

### Examples

- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): n = 4 has exactly two solutions, 2 3 4 -2 1 -3 -1 -4 and 4 1 3 -1 2 -4 -3 -2, which are duals of each other.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz) p.6

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): Section 7.2.2 says the problem was discussed at the very beginning of Chapter 7 (the Chapter 7 introduction, not among the pinned free sources here).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz) p.6

## Where it is treated

| How | Section |
|---|---|
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5b/7.2.2/) |
| defines (unit record) | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf0a/7/) |
| uses (unit record) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.6-8 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz)) |
| → counts | `oeis:A014552` (no concept record yet) | (observed) | OEIS A014552 counts solutions up to reversal; pf5b counts both a solution and its dual (n=4: 2 = 2 x a(4)) ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)) |
| ← solved by | [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/algorithm-7-2-2l/) | (observed) | pf5b:7.2.2 p.7 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.6-8 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:232`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/errata/#all4a-pre-ps-gz-232) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/v4a/) | p. 515, line -2 of answer 8 | cross-ref | In answer 8, Skolem's variant of the problem becomes the problem of exercise 2. | (provisional) |
| [`all4a-pre.ps.gz:14`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/errata/#all4a-pre-ps-gz-14) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/v4a/) | p. 3, replacement for display (4) | math | Display (4), a long letter sequence used as an opening example, is replaced by a corrected sequence. | (observed) |
| [`all4a-pre.ps.gz:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/errata/#all4a-pre-ps-gz-51) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/v4a/) | p. 36, line 2 of exercise 5 | exercise | Exercise 5's condition is reworded: exactly k entries that are not k appear between the two k's (instead of saying the two k's are k positions apart). | (observed) |
| [`err4b.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/errata/#err4b-textxt-41) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/v4b/) | p. 112, the line before {\eq(108)} | wording | Before equation (108), the 'remarkable pairing' is named a Langford pairing. | (observed) |
| [`err4f5.textxt:59`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/errata/#err4f5-textxt-59) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/v4f5/) | p. 110, line 1 after {\eq(108)} | wording | Line 1 after (108): the period ending a statement about Sigma_1 and Sigma_2 becomes an exclamation mark. | (observed) |
| [`err4f6.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/errata/#err4f6-textxt-12) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/v4f6/) | p. vii, lines 3 and 11 | exercise | The Section 7.2.2.1 exercise printed in the preface for future inclusion in Fascicle 5 (Langford pairs as exact cover) gets its final number 15 in place of the placeholder 00, in two places. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/classifications/oeis/) | [`A014552`](https://oeis.org/A014552) | close match | (observed) | A014552 counts Langford pairings up to reversal, a(4) = 1; Section 7.2.2 counts both members of a dual pair (two for n = 4); pinned in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (oeis) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/classifications/wikidata/) | [`Q3503249`](https://www.wikidata.org/wiki/Q3503249) | exact match | (provisional) | Wikidata search API 2026-12-04: label 'Langford pairing' ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)); entity not pinned |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | broader external class | (observed) | MSC2020 'Permutations, words, matrices'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | broader external class | (observed) | MSC2020 'Recreational mathematics'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
