# Algorithm 7.2.2C (Four-letter commafree codes)

> A backtrack that finds every commafree code of g four-letter words over an m-letter alphabet containing 0001 or 0010, branching on cyclic classes in dynamic order, colouring every word green (chosen), red (excluded) or blue (undecided), maintaining seven sequential prefix/suffix/class lists per word

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2c/

Concept `algorithm-7-2-2c`, type algorithm.

# Algorithm 7.2.2C (Four-letter commafree codes)

A backtrack that finds every commafree code of g four-letter words over an m-letter alphabet containing 0001 or 0010, branching on cyclic classes in dynamic order, colouring every word green (chosen), red (excluded) or blue (undecided), maintaining seven sequential prefix/suffix/class lists per word with inverse lists, a 'poison list' lookahead, and all state changes recorded on an UNDO stack with stamping.

- **Record**: `algorithm-7-2-2c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2c.toml))
- **Type**: algorithm
- **Aliases**: Algorithm C (Section 7.2.2)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 13 (draft pagination); observed): Word states: GREEN (2) = tentatively a codeword; RED (0) = excluded, either incompatible with the green words or already fully explored as green; BLUE (1) = undecided. Initially all words are blue except the m^2 periodic words, which are permanently red. A word x = x1x2x3x4 is identified with alpha = (x1x2x3x4) in radix m.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) p.13
- **contract** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 17 (draft pagination); observed): Input: alphabet size m \<= 7 and goal g with L - m(m-1) \<= g \<= L, L = (m^4 - m^2)/4 (the number of aperiodic cyclic classes). Output: all commafree sets of g four-letter words that include 0001 or 0010 (the other two members of class \[0001\] are covered by left-right reflection).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) pp.14, 17
- **assumption** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 17 (draft pagination); observed): MEM holds M = floor(23.5 m^4) 16-bit cells; UNDO entries pack (address \<\< 16) + value since addresses and values fit 16 bits; the UNDO stack's maximum size is hard to predict.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) pp.16-17

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 16 (draft pagination); observed): Poison list lookahead: every green word x1x2x3x4 contributes the forbidden suffix/prefix pairs (\*x1x2x3, x4\*\*\*), (\*\*x1x2, x3x4\*\*), (\*\*\*x1, x2x3x4\*). An entry with green words on both sides means failure (backtrack); green on one side only turns all blue words on the other side red; an entry with an empty side is discarded. At most 3(m^4 - m^2)/4 entries; two cells each.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) pp.16-17
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 18 (draft pagination); observed): Because a full code of size L is impossible for m = 4, a class may be omitted: a move may be 'x \< 0' (omit class c), allowed only while the slack s = L - g is positive and not at level 1. Free classes are kept as a sequential list FREE with inverse IFREE, deleted with the permutation-preserving delete so that retreat only increments the count. Level states (u, s, move) are saved in arrays U, S, X, C.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) pp.17-18, steps C1-C6
- **construction** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 13 (draft pagination); observed): Each blue word sits in seven lists: P1, P2, P3 (blue words sharing its first 1, 2, 3 letters), S1, S2, S3 (sharing its last 1, 2, 3 letters) and CL (blue words in its cyclic class). The lists are unordered sequential lists in MEM at offsets 2m^4, 5m^4, ..., 20m^4, each with an inverse list (at offset - m^4 + alpha) and a TAIL cell (at offset + m^4 + key); the apparatus occupies 22m^4 cells (13,750 when m = 5). A list containing a green word is 'closed' (TAIL set to HEAD - 1) and no longer maintained.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) pp.13-14, Tables 1-2

### Cost and measurements

- **cost** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 18 (draft pagination); observed): m = 4: proving no solution for g = 60, 59, 58 takes 13, 177 and 2380 megamems; finding the 1152 solutions for g = 57 takes about 22,800 megamems. Search trees have roughly 14, 240, 3700 and 38,000 thousand nodes, most activity at levels 30 +- 10; the UNDO stack never exceeds 2804 entries and the poison list never more than 12.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) p.18

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), p. 18 (draft pagination); observed): Knuth developed Algorithm C after pencil-and-paper random trials (the Monte Carlo method of Algorithm 7.2.2E) suggested the prefix/suffix lists.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz) p.18

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:alg-C` (no unit record yet) |
| defined | `v4f5:7.2.2:alg-C` (no unit record yet) |
| defined | `v4b:7.2.2:alg-C` (no unit record yet) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/) |
| defines (unit record) | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/7.2.2/) |
| defines (unit record) | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/commafree-code/) | (observed) | pf5b:7.2.2 p.17 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz)) |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.16-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz)) |
| → implements | [Reversible memory: UNDO stack with stamping](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/reversible-memory-stack/) | (observed) | pf5b:7.2.2 p.18 steps C3, C5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz)) |
| → implements | [Dynamic ordering of choices](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/dynamic-variable-ordering/) | (observed) | pf5b:7.2.2 p.18 step C2 and exercise 44 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz)) |
| → implements | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/sparse-set/) | (observed) | read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.13: a list holding a full permutation with its inverse list, deletion by swapping with the TAIL element and reactivation by TAIL <- TAIL + 1 (pp.12-13), the paired permutation and inverse arrays of the sparse-set record; Algorithm C's MEM lists and FREE/IFREE arrays use it (pp.13, 17-18); Knuth's heading is 'Sequential allocation redux', so the name stays ours (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader); first reading: pf5b:7.2.2 pp.12-13, 18: sequential lists with inverse lists and permutation-preserving deletion, the structure the sparse-set record names (our identification; Knuth's term here is 'sequential allocation redux') ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz))) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:107`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-107) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/) | p. 212, line 1 of answer 44 | algorithm | Answer 44, line 1: an initial value m+1 becomes 5. | (observed) |
| [`err4f5.textxt:108`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-108) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/) | p. 213, line $-5$ of answer 45 | algorithm | Answer 45, line -5: a jump target C6 becomes C5. | (observed) |
| [`err4f5.textxt:25`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-25) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/) | p. 40, line 5 after the table | math | Line 5 after the table of memory offsets: adds an S3OFF term and corrects the CLOFF formula to include a factor 4. | (observed) |
| [`err4f5.textxt:26`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-26) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/) | p. 43, line 2 | algorithm | Corrects the stated consequence: we mustn't proceed, rather than we must backtrack. | (observed) |
| [`err4f5.textxt:27`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-27) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/) | p. 44, line 2 of step C6 | algorithm | Algorithm C step C6: the update of f is an increment, not a decrement. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`94A45`](https://zbmath.org/classification/?q=cc%3A94A45) Prefix, length-variable, comma-free codes | related | (observed) | MSC2020 'Prefix, length-variable, comma-free codes'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q798554`](https://www.wikidata.org/wiki/Q798554) | broader external class | (observed) | item Q798554, backtracking: class of algorithm (enwiki 'Backtracking', rev 2530029124), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.17: Algorithm C is the backtrack program for four-letter commafree codes announced under 'Backtracking through commafree codes' (p.16); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | broader external class | (observed) | article title is the enwiki sitelink of Q798554 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.17: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q16769588`](https://www.wikidata.org/wiki/Q16769588) | related | (observed) | item Q16769588, comma-free code: block code in which no concatenation of two codewords contains a valid codeword that overlaps both (enwiki 'Comma-free code', rev 2393742624), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.17: Algorithm C finds all sets of g four-letter words that are commafree; an algorithm about the object, not the object; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Comma-free_code`](https://en.wikipedia.org/wiki/Comma-free_code) | related | (observed) | article title is the enwiki sitelink of Q16769588 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.17: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
