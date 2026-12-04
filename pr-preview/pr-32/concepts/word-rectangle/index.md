# Word rectangles

> An m x n array of letters whose n rows are n-letter words and whose m columns are m-letter words from given dictionaries; Section 7.2.2's example of backtracking with very large domains (each column chosen from thousands of words), solved by testing row prefixes in a trie.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/word-rectangle/

Concept `word-rectangle`, type puzzle.

# Word rectangles

An m x n array of letters whose n rows are n-letter words and whose m columns are m-letter words from given dictionaries; Section 7.2.2's example of backtracking with very large domains (each column chosen from thousands of words), solved by testing row prefixes in a trie.

- **Record**: `word-rectangle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/word-rectangle.toml))
- **Type**: puzzle
- **Aliases**: m x n word rectangle

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |
| uses (unit record) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.8-9 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← solved by | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 pp.8-9 and exercise 24 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.8-9 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) | broader external class | (observed) | MSC2020 'Recreational mathematics'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikipedia/) | [`en:Word_square`](https://en.wikipedia.org/wiki/Word_square) | broader external class | (provisional) | title judgement (a word square is the square, symmetric special case); verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
