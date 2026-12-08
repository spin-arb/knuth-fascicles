# Algorithm 7.2.2W (Walker's backtrack)

> R. J. Walker's organisation of backtracking: on entering a node at level l it computes, all at once, the whole set Sl of values x in Dl for which Pl(x1,...,xl-1,x) holds, then repeatedly takes and removes the smallest element of Sl, instead of testing the elements of Dl one at a time.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7-2-2w/

Concept `algorithm-7-2-2w`, type algorithm.

# Algorithm 7.2.2W (Walker's backtrack)

R. J. Walker's organisation of backtracking: on entering a node at level l it computes, all at once, the whole set Sl of values x in Dl for which Pl(x1,...,xl-1,x) holds, then repeatedly takes and removes the smallest element of Sl, instead of testing the elements of Dl one at a time.

- **Record**: `algorithm-7-2-2w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2w.toml))
- **Type**: algorithm
- **Aliases**: Algorithm W, Walker's method

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/7.2.2/), p. 5 (draft pagination); observed): Sl = { x in Dl : Pl(x1,...,xl-1,x) }, computed on entry to each node at level l.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz) p.5
- **contract** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/7.2.2/), p. 5 (draft pagination); observed): Same input and output as Algorithm 7.2.2B: visits every x1...xn with Pn(x1..xn) true, for domains Dk and monotone cutoffs Pl.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz) p.5
- **assumption** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/7.2.2/), p. 5 (draft pagination); observed): Pays off when some cutoff properties let all candidates at a level be filtered together rather than piecemeal for each x in Dl.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz) p.5

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/7.2.2/), p. 5 (draft pagination); observed): Four steps: initialise; enter level l (visit if l \> n, else compute Sl); if Sl is nonempty take xl = min Sl, update and go deeper; on retreat to level l, downdate, delete xl from Sl and try to advance again.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz) p.5, steps W1-W4

### Results

- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/7.2.2/), p. 5 (draft pagination); observed): For n queens: Sl = U minus Al minus Bl minus Cl with U = {1..n}, Al = {xj : 1 \<= j \< l}, Bl = {xj + j - l : 1 \<= j \< l}, Cl = {xj - j + l : 1 \<= j \< l}. With Al, Bl, Cl kept as n-bit vectors, passing to level l+1 is a few bitwise operations (shifting the diagonal vectors by one place) and nothing needs downdating on retreat (exercise 10).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz) p.5

### Cost and measurements

- **cost** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/7.2.2/), p. 5 (draft pagination); observed): n = 16 queens: about 9.1 gigamems, about 8 mems per node (versus about 30 for Algorithm B\* and 98 for naive comparisons).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz) p.5

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): Walker's 1950s programs; machine-oriented form in Proc. Symposia in Applied Math. 10 (1960), 91-94, which also noted extension to variable-length patterns. In 1960 Walker confirmed Q(n) for n \<= 12 on the SWAC at UCLA with this method and computed Q(13).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz) pp.5-6, 25-26

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:alg-W` (no unit record yet) |
| defined | `v4f5:7.2.2:alg-W` (no unit record yet) |
| defined | `v4b:7.2.2:alg-W` (no unit record yet) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5b/7.2.2/) |
| defines (unit record) | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4b/7.2.2/) |
| defines (unit record) | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f5/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 p.5: 'a variant of Algorithm B' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz)) |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/backtracking/) | (observed) | pf5b:7.2.2 p.5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz)) |
| → solves | [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/n-queens-problem/) | (observed) | pf5b:7.2.2 p.5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz)) |
| → attributed-to | `person:robert-j-walker` (no concept record yet) | (observed) | pf5b:7.2.2 p.5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:17`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4b-textxt-17) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4b/) | p. 33, in step W4 | algorithm | Appends 'otherwise stop' to step W4 of Walker's backtrack, matching steps B5 and B5*. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q798554`](https://www.wikidata.org/wiki/Q798554) | broader external class | (observed) | item Q798554, backtracking: class of algorithm (enwiki 'Backtracking', rev 2530029124), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.5: Walker's backtrack computes the whole set S_l on entry to each node; 'he used the following variant of Algorithm B'; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | broader external class | (observed) | article title is the enwiki sitelink of Q798554 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.5: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
