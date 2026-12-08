# Algorithm 7.2.2L (Langford pairs)

> A backtrack that visits all Langford pairings of order n in lexicographic order, keeping the still-unused values in a singly linked list p0 p1 ... pn and removing a value k by pj <- pk; on retreat the single assignment pj <- k restores it, because pk was untouched meanwhile. Knuth calls this the ger

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2l/

Concept `algorithm-7-2-2l`, type algorithm.

# Algorithm 7.2.2L (Langford pairs)

A backtrack that visits all Langford pairings of order n in lexicographic order, keeping the still-unused values in a singly linked list p0 p1 ... pn and removing a value k by pj <- pk; on retreat the single assignment pj <- k restores it, because pk was untouched meanwhile. Knuth calls this the germ of dancing links.

- **Record**: `algorithm-7-2-2l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2l.toml))
- **Type**: algorithm
- **Aliases**: Algorithm L

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/7.2.2/), p. 7 (draft pagination); observed): Visits, in lexicographic order, all sequences x1...x2n that are permutations of {1..n} union {-1..-n} with xj = k implying xj+k+1 = -k (Langford pairings of order n, with the second copy of k marked negative).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz) pp.6-7

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/7.2.2/), p. 7 (draft pagination); observed): At level l skip positions already holding a negative value; try each k in the list with l + k + 1 \<= 2n and position l+k+1 empty; placing k writes xl = k, xl+k+1 = -k, remembers the list predecessor j in yl and deletes k by pj \<- pk. Retreat clears both positions and reinserts k by pj \<- k.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz) p.7, steps L1-L5
- **invariant** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): When choosing xl, if the positive values not yet in x1...xl-1 are k1 \< ... \< kt, then p0 = k1, p(k1) = k2, ..., p(kt-1) = kt, p(kt) = 0.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz) p.6
- **invariant** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/7.2.2/), p. 7 (draft pagination); observed): Undo correctness: between the deletion pj \<- pk and its undo pj \<- k, the cell pk is never changed, so restoring pj alone re-links k (the dancing-links principle).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz) p.7

### Cost and measurements

- **cost** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/7.2.2/), p. 7 (draft pagination); observed): n = 17: plain Algorithm L has about 1.29 trillion nodes and 25.0 teramems (19.4 mems per node); with the forced-value cutoff of exercise 20, 330 billion nodes and 8.1 teramems (24.4 mems per node); additionally excluding duals (exercise 21), 160 billion nodes and 3.94 teramems (24.6 mems per node).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz) pp.7-8
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/7.2.2/), p. 7 (draft pagination); observed): Solutions appear at depth n of the search tree although each has 2n entries (negative entries are passed over, not chosen).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz) p.7

### Limitations

- **limitation** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/7.2.2/), p. 7 (draft pagination); observed): Without further cutoffs L makes false starts: value k can occupy position l only if l + k + 1 \<= 2n, so if k is still unused when l reaches 2n - k - 1 it is forced; exercise 20 adds this cutoff.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz) p.7

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:alg-L` (no unit record yet) |
| defined | `v4f5:7.2.2:alg-L` (no unit record yet) |
| defined | `v4b:7.2.2:alg-L` (no unit record yet) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5b/7.2.2/) |
| defines (unit record) | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4b/7.2.2/) |
| defines (unit record) | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f5/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/langford-pairs/) | (observed) | pf5b:7.2.2 p.7 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz)) |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.6-7 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz)) |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/dancing-links/) | (observed) | pf5b:7.2.2 p.7: the undo pj <- k is 'the germ of an idea called dancing links' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz)) |
| → variant-of | [Algorithm 7.2.1.2X (Lexicographic permutations with restricted prefixes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-1-2x/) | (observed) | pf5b:7.2.2 p.6: 'a Langford-inspired adaptation of Algorithm 7.2.1.2X' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | related | (observed) | MSC2020 'Permutations, words, matrices'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikidata/) | [`Q798554`](https://www.wikidata.org/wiki/Q798554) | broader external class | (observed) | item Q798554, backtracking: class of algorithm (enwiki 'Backtracking', rev 2530029124), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.7: Algorithm L visits all Langford solutions lexicographically with a Backtrack step L5; a backtrack program; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | broader external class | (observed) | article title is the enwiki sitelink of Q798554 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.7: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikidata/) | [`Q3503249`](https://www.wikidata.org/wiki/Q3503249) | related | (observed) | item Q3503249, Langford pairing: Sequence of integers (enwiki 'Langford pairing', rev 2336042988), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.7: Algorithm L (Langford pairs) enumerates the Langford pairings; an algorithm about the object; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikipedia/) | [`en:Langford_pairing`](https://en.wikipedia.org/wiki/Langford_pairing) | related | (observed) | article title is the enwiki sitelink of Q3503249 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.7: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
