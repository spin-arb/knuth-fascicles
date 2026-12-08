# Langford pairs

> Arrange two copies of each of 1..n in a row of 2n so that the two k's have exactly k entries between them. In 7.2.2 it is recast as a permutation problem on {1..n} union {-1..-n} and solved by Algorithm 7.2.2L, whose list-undo step is the germ of dancing links.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/langford-pairs/

Concept `langford-pairs`, type problem.

# Langford pairs

Arrange two copies of each of 1..n in a row of 2n so that the two k's have exactly k entries between them. In 7.2.2 it is recast as a permutation problem on {1..n} union {-1..-n} and solved by Algorithm 7.2.2L, whose list-undo step is the germ of dancing links.

- **Record**: `langford-pairs` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/langford-pairs.toml))
- **Type**: problem
- **Aliases**: Langford pairing, Langford-Skolem problem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): Duality: if x1...x2n is a solution so is its dual -x^R = (-x2n)...(-x1); breaking this symmetry halves the search.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz) pp.6, 8
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 1 (draft pagination); observed): Chapter 7 opens with the problem: place 1,1,...,n,n in a row with exactly k entries between the two k's; it illustrates the five basic questions of combinatorics (existence, construction, enumeration, generation, optimization).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.1
- **assumption** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): In Algorithm 7.2.2L the negative sign on a second copy is what records that the entry was forced; dropping the signs breaks the retreat step L5.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz) exercise 17 p.27; answer p.37

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/exercises/), p. 28 (draft pagination); observed): Symmetry breaking between a solution and its dual -x^R: for odd n, the value n sits in the first half (xk = n for some k \<= floor(n/2)) of exactly one of the two; for even n the same test applies to n - 1. Built into Algorithm 7.2.2L with forced placements so that exactly one of each dual pair is visited.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz) exercise 21 p.28; answer p.38
- **method** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 2 (draft pagination); observed): Polynomial algebra counts L_n in O(4^n n) operations (exercise 6), far faster than generate-and-count by dancing links (about 3200 mems per solution at n = 16).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.2
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 6 (draft pagination); observed): As SAT: the exact cover problem (11) for n = 3 becomes the 32 clauses langford(3) (14); langford(n) is satisfiable iff n mod 4 is 0 or 3.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.6

### Results

- **theorem** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 2 (draft pagination); observed): Parity: the two copies of an odd value occupy slots of equal parity and of an even value slots of opposite parity, so solutions exist only when n = 4m-1 or 4m; Roy O. Davies gave a construction for those n (exercise 1).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.2
- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): Permutation form: find permutations x1...x2n of {1..n} union {-1..-n} such that xj = k implies xj+k+1 = -k (1 \<= j \<= 2n, 1 \<= k \<= n); the negative entry marks the second copy.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz) p.6
- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/), p. 7 (draft pagination); observed): Forced placement: k can be placed at position l only if l + k + 1 \<= 2n, so k must appear among x1..x(2n-k-1); e.g. for n = 4 the value 4 must lie in {x1, x2, x3}.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz) p.7

### Cost and measurements

- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/), p. 7 (draft pagination); observed): Search effort for n = 17 (Algorithm L and its refinements): 1.29 trillion nodes plain, 330 billion with forced placements, 160 billion with symmetry breaking.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz) pp.7-8
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/exercises/), p. 28 (draft pagination); observed): Loose Langford pairs (the two copies of k separated by floor(3k/2) - 1 entries instead of k): 1, 1, 0, 2, 4, 20, 0, 156, 516, 2008, 0, 52536, 297800, 1767792, 0, 75678864 solutions for n = 1..16; none when n mod 4 = 3 by a parity argument; n = 15 was also shown impossible by search (397 million nodes, 9.93 gigamems).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz) exercise 22 p.28; answer p.38
- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 2 (draft pagination); observed): Counts up to reversal: L3 = 1, L4 = 1, L7 = 26, L8 = 150, L11 = 17,792, L12 = 108,144, L15 = 39,809,640, L16 = 326,721,800, L19 = 256,814,891,280, L20 = 2,636,337,861,200, L23 and L24 (Krajecki, Jaillet, Bui 2004-05); a heuristic suggests L_n is roughly of order (4n/e^3)^(n+1/2) when nonzero (exercise 5).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.2; L_n for n = 3..8 and 11 recomputed by exhaustive search in [`research/inventory/pf0a-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/checks-run.txt)

### Examples

- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): n = 4 has exactly two solutions, 2 3 4 -2 1 -3 -1 -4 and 4 1 3 -1 2 -4 -3 -2, which are duals of each other.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz) p.6
- **example** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 2 (draft pagination); observed): Optimization variants: a balanced arrangement of order 16 of minimum width 7, the maximum of the sum of k a_k (5268, attained by 12,016 pairings), and the lexicographically smallest and largest pairings for n = 24.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) pp.2-3 (read, not recomputed)

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): Section 7.2.2 says the problem was discussed at the very beginning of Chapter 7 (the Chapter 7 introduction, now pinned as pre-fascicle 0a: pf0a:7 pp.1-3).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz) p.6
- **history** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 8 (draft pagination); observed): Skolem used Langford sequences to build Steiner triple systems (1958); E. J. Groth applied them to multiplier circuit design in the 1960s.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.8

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) |
| occurs | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2/) |
| occurs | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |
| occurs | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.6-8 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz)) |
| → counts | `oeis:A014552` (no concept record yet) | (observed) | OEIS A014552 counts solutions up to reversal; pf5b counts both a solution and its dual (n=4: 2 = 2 x a(4)) ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)) |
| ← solved by | [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2l/) | (observed) | pf5b:7.2.2 p.7 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.6-8 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Langford clauses langford(n) and langford'(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/langford-clauses/) | (observed) | pf6a p.5 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:232`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-232) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 515, line -2 of answer 8 | cross-ref | In answer 8, Skolem's variant of the problem becomes the problem of exercise 2. | (observed) |
| [`all4a-pre.ps.gz:14`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-14) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 3, replacement for display (4) | math | Display (4), a long letter sequence used as an opening example, is replaced by a corrected sequence. | (observed) |
| [`all4a-pre.ps.gz:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-51) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 36, line 2 of exercise 5 | exercise | Exercise 5's condition is reworded: exactly k entries that are not k appear between the two k's (instead of saying the two k's are k positions apart). | (observed) |
| [`err4b.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4b-textxt-41) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/) | p. 112, the line before {\eq(108)} | wording | Before equation (108), the 'remarkable pairing' is named a Langford pairing. | (observed) |
| [`err4f5.textxt:59`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f5-textxt-59) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/) | p. 110, line 1 after {\eq(108)} | wording | Line 1 after (108): the period ending a statement about Sigma_1 and Sigma_2 becomes an exclamation mark. | (observed) |
| [`err4f6.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f6-textxt-12) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/) | p. vii, lines 3 and 11 | exercise | The Section 7.2.2.1 exercise printed in the preface for future inclusion in Fascicle 5 (Langford pairs as exact cover) gets its final number 15 in place of the placeholder 00, in two places. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/pf0a-facets-second-reader/) | `research/crosswalk/pf0a-facets-second-reader/` | 2 observation | 3 |
| [prefascicle-corrections-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/prefascicle-corrections-second-reader/) | `research/crosswalk/prefascicle-corrections-second-reader/` | 5 observation, 1 negative | 2 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [pf0a-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf0a-concepts/) | `research/inventory/pf0a-concepts/` | 5 observation, 1 handoff | 3 |
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |
| [printed-pf0-handoff-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-handoff-locators/) | `research/inventory/printed-pf0-handoff-locators/` | – | 2 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/oeis/) | [`A014552`](https://oeis.org/A014552) | close match | (observed) | A014552 counts Langford pairings up to reversal, a(4) = 1; Section 7.2.2 counts both members of a dual pair (two for n = 4); pinned in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (oeis) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q3503249`](https://www.wikidata.org/wiki/Q3503249) | exact match | (observed) | item Q3503249 labelled 'Langford pairing' with sitelink enwiki 'Langford pairing' in the saved Special:EntityData answer ([`research/crosswalk/pf0a-facets-second-reader/data/items-Q3503249.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader/data/items-Q3503249.json)); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.1, p.2: arrangements of two copies of each of 1..n with k numbers between the two k's; the pinned item is 'Langford pairing' with enwiki 'Langford pairing', the same arrangement; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | broader external class | (observed) | MSC2020 'Permutations, words, matrices'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | broader external class | (observed) | MSC2020 'Recreational mathematics'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Langford_pairing`](https://en.wikipedia.org/wiki/Langford_pairing) | exact match | (observed) | article title is the enwiki sitelink of Q3503249 in the saved Special:EntityData answer ([`research/crosswalk/pf0a-facets-second-reader/data/items-Q3503249.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader/data/items-Q3503249.json)); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) pp.1-2: the Langford pairs arrangement; added by second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader); placement is a classification judgement (one reader), article body not read; further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) article 'Langford pairing' body read in its raw wikitext (rev 1373078054, sha256 28e9eca86d0b…, 2026-12-08; [`research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv)); read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…, digest checked) p.1: p.1: 2n numbers 1,1,...,n,n in a row with exactly k numbers between the two k's; the article (raw wikitext read) defines the Langford pairing the same way, the two copies of k being k units apart; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
