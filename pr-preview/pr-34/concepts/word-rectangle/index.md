# Word rectangles

> An m x n array of letters whose n rows are n-letter words and whose m columns are m-letter words from given dictionaries; Section 7.2.2's example of backtracking with very large domains (each column chosen from thousands of words), solved by testing row prefixes in a trie.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/concepts/word-rectangle/

Concept `word-rectangle`, type puzzle.

# Word rectangles

An m x n array of letters whose n rows are n-letter words and whose m columns are m-letter words from given dictionaries; Section 7.2.2's example of backtracking with very large domains (each column chosen from thousands of words), solved by testing row prefixes in a trie.

- **Record**: `word-rectangle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/word-rectangle.toml))
- **Type**: puzzle
- **Aliases**: m x n word rectangle

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5b/7.2.2/), p. 8 (draft pagination); observed): Dictionaries: five-letter words from the 5757 Stanford GraphBase words; other lengths from the Official Scrabble Players Dictionary, 4th ed. (2005), ranked by British National Corpus (2007) frequency. OSPD4 has 101, 1004, 4002, 8887, 15727, 23958, 29718, 29130, 22314, 16161, 11412 words of lengths 2..12.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/sources/#src-fasc5b-ps-gz) p.8 footnote

### How it works

- **construction** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5b/7.2.2/), p. 8 (draft pagination); observed): Row words live in a trie with one 26-entry node per legitimate l-letter prefix (0 \<= l \<= n); for n = 6 the trie holds 15,727 words in 23,667 nodes. Entries of a node at depth n-1 give the rank of the completed word rather than a child node.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/sources/#src-fasc5b-ps-gz) p.8

### Results

- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5b/7.2.2/), p. 8 (draft pagination); observed): Encoding for 5 x 6: column l is the xl-th most common five-letter word, 1 \<= xl \<= 5757 (WORDS(5757) of the Stanford GraphBase), l = 1..6, so 5757^6 ~ 3.64e22 candidate sequences; Pl requires every row's first l letters to be a prefix of a six-letter word.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/sources/#src-fasc5b-ps-gz) pp.8-9

### Cost and measurements

- **cost** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5b/7.2.2/), p. 9 (draft pagination); observed): Plain trie method (exercise 24) about 19 teramems. Indexing the five-letter words by letter-in-position lowers the average candidates per level to (5757.0, 1697.9, 844.1, 273.5, 153.5, 100.8) and the total to 1.15 teramems (exercise 25); exercise 28 is faster still.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/sources/#src-fasc5b-ps-gz) p.9
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5b/7.2.2/), p. 9 (draft pagination); observed): There are exactly 625,415 valid 5 x 6 word rectangles under these conventions; the search-tree profile is (1, 5757, 2458830, 360728099, 579940198, 29621728, 625415), so only 360,728,099 of the 5757^3 ~ 1.9e11 choices of x1x2x3 give valid six-letter-word prefixes.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/sources/#src-fasc5b-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5b/7.2.2/) |
| uses (unit record) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.8-9 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/sources/#src-fasc5b-ps-gz)) |
| ← solved by | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 pp.8-9 and exercise 24 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.8-9 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) | broader external class | (observed) | MSC2020 'Recreational mathematics'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-34/classifications/wikipedia/) | [`en:Word_square`](https://en.wikipedia.org/wiki/Word_square) | broader external class | (provisional) | title judgement (a word square is the square, symmetric special case); verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
