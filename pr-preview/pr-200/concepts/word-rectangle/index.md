# Word rectangles

> An m x n array of letters whose n rows are n-letter words and whose m columns are m-letter words from given dictionaries; Section 7.2.2's example of backtracking with very large domains (each column chosen from thousands of words), solved by testing row prefixes in a trie.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/word-rectangle/

Concept `word-rectangle`, type puzzle.

# Word rectangles

An m x n array of letters whose n rows are n-letter words and whose m columns are m-letter words from given dictionaries; Section 7.2.2's example of backtracking with very large domains (each column chosen from thousands of words), solved by testing row prefixes in a trie.

- **Record**: `word-rectangle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/word-rectangle.toml))
- **Type**: puzzle
- **Aliases**: m x n word rectangle

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/), p. 8 (draft pagination); observed): Dictionaries: five-letter words from the 5757 Stanford GraphBase words; other lengths from the Official Scrabble Players Dictionary, 4th ed. (2005), ranked by British National Corpus (2007) frequency. OSPD4 has 101, 1004, 4002, 8887, 15727, 23958, 29718, 29130, 22314, 16161, 11412 words of lengths 2..12.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) p.8 footnote

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/exercises/), p. 28 (draft pagination); observed): Cell-by-cell filling (mn levels, one letter per level) with compressed tries for both row and column words, a node stored as consecutive (character, link) pairs ending in (0,0): all 5 x 6 rectangles in about 400 gigamems, 6 x 5 in about 380 (McIlroy 1975).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) exercise 28 p.28; answer p.39
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5c/7.2.2.1/), p. 27 (draft pagination); observed): Algorithm C (exact covering with colors) readily generates the word rectangles of Section 7.2.2.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5c-ps-gz) p.27
- **construction** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/), p. 8 (draft pagination); observed): Row words live in a trie with one 26-entry node per legitimate l-letter prefix (0 \<= l \<= n); for n = 6 the trie holds 15,727 words in 23,667 nodes. Entries of a node at depth n-1 give the rank of the completed word rather than a child node.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) p.8
- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5c/7.2.2.1/), p. 30 (draft pagination); observed): 4 x 5 rectangles with at most eight distinct letters (columns from the 1000 most common four-letter words, rows from WORDS(2000)) as an MCC problem: row and column items with words' cells as colored secondary items, letter items #A..#Z and an item # of multiplicity 8; six solutions exist, and the nonsharp preference heuristic is needed to avoid binary branching on #A..#Z.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5c-ps-gz) pp.30-31

### Results

- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/), p. 8 (draft pagination); observed): Encoding for 5 x 6: column l is the xl-th most common five-letter word, 1 \<= xl \<= 5757 (WORDS(5757) of the Stanford GraphBase), l = 1..6, so 5757^6 ~ 3.64e22 candidate sequences; Pl requires every row's first l letters to be a prefix of a six-letter word.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) pp.8-9

### Cost and measurements

- **cost** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/), p. 9 (draft pagination); observed): Plain trie method (exercise 24) about 19 teramems. Indexing the five-letter words by letter-in-position lowers the average candidates per level to (5757.0, 1697.9, 844.1, 273.5, 153.5, 100.8) and the total to 1.15 teramems (exercise 25); exercise 28 is faster still.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) p.9
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/), p. 9 (draft pagination); observed): There are exactly 625,415 valid 5 x 6 word rectangles under these conventions; the search-tree profile is (1, 5757, 2458830, 360728099, 579940198, 29621728, 625415), so only 360,728,099 of the 5757^3 ~ 1.9e11 choices of x1x2x3 give valid six-letter-word prefixes.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) p.9
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/exercises/), p. 28 (draft pagination); observed): 5 x 6 rectangles: exactly 1618 of the 625,415 contain a repeated word. Larger: 5 x 7 and 5 x 8 examples exist, exactly two 5 x 9 rectangles, and no 5 x 10, under the section's dictionary conventions.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) exercise 29 p.28; answer p.39
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/exercises/), p. 28 (draft pagination); observed): 6 x 5 (transposed) search: profile (1, 15727, 8072679, 630967290, 90962081, 625415), average candidates per level (15727.0, 4321.6, 1749.7, 450.4, 286.0), total about 18.3 teramems.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) exercise 27 p.28; answer p.39
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/exercises/), p. 28 (draft pagination); observed): Symmetric word squares (rows equal columns): 541,968 of size 5 x 5 from WORDS(5757) with one compressed trie in about 120 megamems, six of them within WORDS(500); 27 also have words on both diagonals; there are 622,544 unsymmetric 5 x 5 squares. Over OSPD4, sizes 2 x 2 .. 8 x 8 give 717, 120386, 2784632, 6571160, 1117161, 13077, 6 symmetric squares and none larger.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) exercise 30 p.28; answer p.39

### Limitations

- **limitation** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/exercises/), p. 28 (draft pagination); observed): Reversed ('colex') dictionaries shrink the tries (6-letter trie 6347 -\> 5188 nodes, compressed 5-letter trie 63060 -\> 56064) but slow the 6 x 5 search from 380 to 825 gigamems.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) exercise 33 p.28; answer p.40

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/exercises/), p. 28 (draft pagination); observed): Word squares are ancient (the SATOR square, found at Pompeii, has fourfold symmetry); the first 6 x 6 appeared in Notes and Queries (1859, W. Winthrop); Dudeney built 7 x 7 squares from 1896; M. D. McIlroy first used computers (Word Ways 8, 1975), then double word squares (Word Ways 9, 1976).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) exercise 32 p.28; answer p.40

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/) |
| defined | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f5/7.2.2/) |
| defined | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4b/7.2.2/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5c/7.2.2.1/) |
| occurs | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f5/7.2.2.1/) |
| occurs | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.8-9 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz)) |
| ← solved by | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 pp.8-9 and exercise 24 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.8-9 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-corrections-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/prefascicle-corrections-second-reader/) | `research/crosswalk/prefascicle-corrections-second-reader/` | 5 observation, 1 negative | 2 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |
| [printed-pf5-pf6-draft-unknowns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf5-pf6-draft-unknowns/) | `research/inventory/printed-pf5-pf6-draft-unknowns/` | 4  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | broader external class | (observed) | MSC2020 'Recreational mathematics'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Word_square`](https://en.wikipedia.org/wiki/Word_square) | narrower external class | (observed) | title judgement (a word square is the square, symmetric special case); verify the article exists and matches; second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader:) article title is the enwiki sitelink of Q2940408 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.8: match corrected from broadMatch to narrowMatch: an m x n word rectangle has n-letter rows and m-letter columns; word squares, including the symmetric squares of exercise 30 (p.28), are the m = n case, so the external entry is narrower, as the first reader's own note ('the square, symmetric special case') says; kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) article 'Word square' body read in its raw wikitext (rev 1334683626, sha256 c2391092e546…, 2026-12-08; [`research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv)); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz), sha256 0e8695be…, digest checked) p.8: p.8: an m x n word rectangle has n-letter rows and m-letter columns, so the word square is its m = n case; the article (raw wikitext read) is about word squares and has a 'Word rectangles' subsection treating rectangles as a variant; as a whole narrower; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q2940408`](https://www.wikidata.org/wiki/Q2940408) | narrower external class | (observed) | Wikidata item 'word square' (reads both horizonally and vertically), enwiki sitelink en:Word_square, fetched from Special:EntityData rev 2498781225 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:Word_square facet (broadMatch); second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader:) item Q2940408, word square: reads both horizonally and vertically (enwiki 'Word square', rev 2498781225), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.8: match corrected from broadMatch to narrowMatch: as for the Wikipedia facet: the saved item 'word square' (reads both horizontally and vertically) is the square case of a word rectangle; kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) item Q2940408 'word square' (reads both horizonally and vertically; aliases none; enwiki 'Word square', rev 2498781225) in this reading's Special:EntityData answer ([`research/crosswalk/prefascicle-corrections-second-reader/data/wikidata-items.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikidata-items.json)); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz), sha256 0e8695be…, digest checked) p.8: the item 'word square' (fresh Special:EntityData answer, no rectangle alias) is the m = n case; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
