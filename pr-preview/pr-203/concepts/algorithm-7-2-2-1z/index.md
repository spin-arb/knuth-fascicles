# Algorithm 7.2.2.1Z (dancing with ZDDs)

> Algorithm Z: Algorithm C turned into a ZDD constructor, memoising residual subproblems by signature so that repeated subproblems are solved once; outputs a ZDD of all solutions.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-1z/

Concept `algorithm-7-2-2-1z`, type algorithm.

# Algorithm 7.2.2.1Z (dancing with ZDDs)

Algorithm Z: Algorithm C turned into a ZDD constructor, memoising residual subproblems by signature so that repeated subproblems are solved once; outputs a ZDD of all solutions.

- **Record**: `algorithm-7-2-2-1z` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1z.toml))
- **Type**: algorithm
- **Aliases**: Algorithm Z, DLX6 (Knuth's CWEB implementation)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/), p. 56 (draft pagination); observed): Input: an XCC problem as for Algorithm C. Output: a free ZDD for the family of solutions, as branch instructions I_j = (not o_j ? l_j : h_j) built bottom-up with I_s the root; s = 1 and root 0 if there are no solutions. Exercise 253 makes it count solutions instead or as well.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz) p.56

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/), p. 56 (draft pagination); observed): A memo cache of signatures S\[t\] with subZDD roots Z\[t\]. Z2 computes the signature of the current residual problem; on a cache hit it reuses Z\[t\] without searching; otherwise it searches as in C and stores the new root in Z7. Without secondary items the signature is the bit vector of still-active items (exercise 254 handles secondary items). Steps Z5/Z6 use the uncoloured cover/hide/uncover/unhide.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz) p.56
- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/), p. 58 (draft pagination); observed): For a signature whose branch item i has successful options o_1..o_k with subZDDs zeta_1..zeta_k, the output is the chain 'o_k ? zeta_k : ... o_2 ? zeta_2 : o_1 ? zeta_1 : bottom': one visible node per successful signature (possibly many parents) and k - 1 invisible single-parent nodes.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz) p.58

### Cost and measurements

- **cost** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/), p. 57 (draft pagination); observed): Perfect matchings of K_N, branching on the smallest uncovered item: C(N-l, l) signatures at level l, F_{N+1} cache entries in all; the ZDD for even N has sum_l (N-1-2l) C(N-l,l) + 2 nodes, about (N/sqrt5) F_{N+1}; time Theta(N^2 phi^N) versus Theta((N/e)^{N/2}) for Algorithm X. Values checked: 99 nodes for N = 8 (p.58), 10,228 for N = 16 (research/inventory/concepts-dancing-links/check_formulas.py).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz) p.57
- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/), p. 57 (draft pagination); observed): K16 (2,027,025 matchings): Algorithm X about 360 M-mems and 6 KB; Algorithm Z about 2 M-mems, 2.5 MB, 10,228-node ZDD. K32 (191,898,783,962,510,625 matchings): X about 34 thousand peta-mems and 25 KB; Z about 16 G-mems, 85 MB, 48-meganode ZDD.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz) p.57

### Limitations

- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/), p. 58 (draft pagination); observed): Little gain without repeated subproblems: Langford n = 14 (no solutions) 15 -\> 11 G-mems; n = 16 counted in 450 versus 1153 G-mems but with 20 GB and a 500-million-node ZDD; not the method of choice for n queens or word packing (exercise 263). The output ZDD can far exceed the cache (p.57).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz) p.58

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/), p. 59 (draft pagination); observed): Dancing with ZDDs was introduced by M. Nishino, N. Yasuda, S. Minato and M. Nagata (AAAI 31, 2017, 868-874) for the all-primary case; CWEB program DLX6 (2019) implements Algorithm 7.2.2.1Z.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz) p.59; programs.html entry DLX6 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv))

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz)): every step slightly different from the corresponding step of C; only Z2 substantially |
| → implements | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/zero-suppressed-decision-diagram/) | (observed) | pf5c:7.2.2.1 pp.55-56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz)) |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 p.56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz)); programs.html entry DLX6 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv)) |
| → attributed-to | `person:m-nishino` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.59 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz)): M. Nishino, N. Yasuda, S. Minato, M. Nagata, AAAI 31 (2017), 868-874 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-dancing-links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/concepts-dancing-links/) | `research/inventory/concepts-dancing-links/` | 4 observation, 1 operation, 1 obstruction, 1 conjecture, 1 unknown | – |
| [initial-research-surface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/initial-research-surface/) | `research/inventory/initial-research-surface/` | 23 observation, 5 operation, 4 oracle, 4 counterexample, 3 conjecture, 2 obstruction, 1 unknown | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.56: Algorithm Z outputs a ZDD and keeps a memo cache of signatures: data structures are related, not its class; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.56: Algorithm Z (Dancing with ZDDs) is Algorithm C turned into a ZDD constructor for an XCC problem: a combinatorial algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q8069463`](https://www.wikidata.org/wiki/Q8069463) | related | (observed) | item Q8069463, Zero-suppressed decision diagram: kind of binary decision diagram (enwiki 'Zero-suppressed decision diagram', rev 2568977732), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.56: the algorithm outputs a free ZDD for the sets of options that satisfy the problem; it constructs instances of the item; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Zero-suppressed_decision_diagram`](https://en.wikipedia.org/wiki/Zero-suppressed_decision_diagram) | related | (observed) | article title is the enwiki sitelink of Q8069463 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.56: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
