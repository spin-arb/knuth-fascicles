# Algorithm 7.2.2B (Basic backtrack)

> The generic lexicographic backtrack of Section 7.2.2: for domains Dk and monotone cutoff properties Pl, it visits every x1...xn with Pn true, trying each value of Dl in increasing order at level l, advancing when Pl holds and retreating (with downdating of auxiliary data) when Dl is exhausted.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/algorithm-7-2-2b/

Concept `algorithm-7-2-2b`, type algorithm.

# Algorithm 7.2.2B (Basic backtrack)

The generic lexicographic backtrack of Section 7.2.2: for domains Dk and monotone cutoff properties Pl, it visits every x1...xn with Pn true, trying each value of Dl in increasing order at level l, advancing when Pl holds and retreating (with downdating of auxiliary data) when Dl is exhausted.

- **Record**: `algorithm-7-2-2b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2b.toml))
- **Type**: algorithm
- **Aliases**: Algorithm B, basic backtrack

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/7.2.2/), p. 2 (draft pagination); observed): Input: finite ordered integer domains D1..Dn and cutoff properties P0..Pn as in backtracking (P0 true; Pl+1 implies Pl). Output: visits every x1...xn in D1 x ... x Dn with Pn(x1..xn) true, each exactly once, in lexicographic order.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz) p.2

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/7.2.2/), p. 2 (draft pagination); observed): Five steps: initialise; enter level l (visit if l \> n, else start xl at min Dl); try xl (if Pl holds, update auxiliary data and go deeper); try again (step xl to the next element of Dl); backtrack (go up a level, downdate what the corresponding try step updated, and continue trying there; stop at level 0).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz) p.2, steps B1-B5
- **construction** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/7.2.2/), p. 4 (draft pagination); observed): Algorithm B\* specialises B to n queens with three Boolean arrays: a(j) = 'some xk = j' (size n), b(j) = 'some xk + k - 1 = j' and c(j) = 'some xk - k + n = j' (size 2n-1 each); a trial column t at level l is legal iff a(t), b(t+l-1), c(t-l+n) are all 0; the move sets all three and the retreat clears them in reverse order.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz) p.4, steps B1*-B5*
- **construction** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/7.2.2/), p. 9 (draft pagination); observed): For m x n word rectangles, Algorithm B can keep, for each of the m rows, the trie node a(l,i) reached by the prefix formed by the first l columns; a candidate column word is legal iff every row prefix extends to a trie node (exercise 24).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz) p.9
- **invariant** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/7.2.2/), p. 2 (draft pagination); observed): On entering level l (step B2), Pl-1(x1,...,xl-1) holds.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz) p.2, step B2

### Cost and measurements

- **cost** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/7.2.2/), p. 3 (draft pagination); observed): Step B2 executes once per node of the backtrack tree; e.g. 17 times for 4 queens, 2057 times for 8 queens.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz) p.3
- **cost** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/7.2.2/), p. 4 (draft pagination); observed): For n = 16 queens (tree of 1,141,190,303 nodes): direct sequential comparisons cost about 112 billion mems (about 98 mems per node); Algorithm B\* with arrays a, b, c costs about 34 billion mems (about 30 per node). With n \<= 32 and 64-bit registers the bit vectors can live in registers, leaving about two memory accesses per node.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz) pp.4-5

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:alg-B` (no unit record yet) |
| defined | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4b/7.2.2/) |
| defined | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f5/7.2.2/) |
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf8a/7.2.2.4/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf9b/7.2.2.8/) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/backtracking/) | (observed) | pf5b:7.2.2 p.2 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz)); pf8a:7.2.2.4 p.37 cites Algorithm 7.2.2B ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc8a-ps-gz)) |
| → solves | [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/n-queens-problem/) | (observed) | pf5b:7.2.2 pp.3-5, Algorithm B* ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz)) |
| → solves | [Word rectangles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/word-rectangle/) | (observed) | pf5b:7.2.2 pp.8-9 and exercise 24 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz)) |
| → requires | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/backtrack-tree/) | (observed) | pf5b:7.2.2 p.3: the tree is the trace of step B2 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz)) |
| ← has variant | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/algorithm-7-2-2-1x/) | (provisional) | pf5c:7.2.2.1 pp.1-6 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz)): a backtrack procedure in the framework of Section 7.2.2; Knuth compares it with Algorithms 7.2.2L and 7.2.2W but does not call it a variant of 7.2.2B |
| ← has variant | [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/algorithm-7-2-2e/) | (observed) | pf5b:7.2.2 p.21: looks like Algorithm B but never backtracks ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz)) |
| ← has variant | [Algorithm 7.2.2W (Walker's backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/algorithm-7-2-2w/) | (observed) | pf5b:7.2.2 p.5: 'a variant of Algorithm B' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz)) |
| ← analysed by | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 pp.18-23: running-time estimates of backtrack programs set up as for Algorithm B ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (observed) | MSC2020 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikidata/) | [`Q798554`](https://www.wikidata.org/wiki/Q798554) | broader external class | (observed) | item Q798554, backtracking: class of algorithm (enwiki 'Backtracking', rev 2530029124), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.2: Algorithm B (Basic backtrack) is the method R. J. Walker christened 'backtrack', stated in its most elementary form; an instance of the class; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | broader external class | (observed) | article title is the enwiki sitelink of Q798554 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.2: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
