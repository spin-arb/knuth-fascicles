# Algorithm 7.2.2B (Basic backtrack)

> The generic lexicographic backtrack of Section 7.2.2: for domains Dk and monotone cutoff properties Pl, it visits every x1...xn with Pn true, trying each value of Dl in increasing order at level l, advancing when Pl holds and retreating (with downdating of auxiliary data) when Dl is exhausted.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/algorithm-7-2-2b/

Concept `algorithm-7-2-2b`, type algorithm.

# Algorithm 7.2.2B (Basic backtrack)

The generic lexicographic backtrack of Section 7.2.2: for domains Dk and monotone cutoff properties Pl, it visits every x1...xn with Pn true, trying each value of Dl in increasing order at level l, advancing when Pl holds and retreating (with downdating of auxiliary data) when Dl is exhausted.

- **Record**: `algorithm-7-2-2b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2b.toml))
- **Type**: algorithm
- **Aliases**: Algorithm B, basic backtrack

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:alg-B` (no unit record yet) |
| defined | `v4b:7.2.2` (no unit record yet); same section number recorded in [pf5b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf5b/7.2.2/) |
| defined | `v4f5:7.2.2` (no unit record yet); same section number recorded in [pf5b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf5b/7.2.2/) |
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf8a/7.2.2.4/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf9b/7.2.2.8/) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/backtracking/) | (observed) | pf5b:7.2.2 p.2 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)); pf8a:7.2.2.4 p.37 cites Algorithm 7.2.2B ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc8a-ps-gz)) |
| → solves | [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/n-queens-problem/) | (observed) | pf5b:7.2.2 pp.3-5, Algorithm B* ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |
| → solves | [Word rectangles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/word-rectangle/) | (observed) | pf5b:7.2.2 pp.8-9 and exercise 24 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |
| → requires | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/backtrack-tree/) | (observed) | pf5b:7.2.2 p.3: the tree is the trace of step B2 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |
| ← has variant | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/algorithm-7-2-2-1x/) | (provisional) | pf5c:7.2.2.1 pp.1-6 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5c-ps-gz)): a backtrack procedure in the framework of Section 7.2.2; Knuth compares it with Algorithms 7.2.2L and 7.2.2W but does not call it a variant of 7.2.2B |
| ← has variant | [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/algorithm-7-2-2e/) | (observed) | pf5b:7.2.2 p.21: looks like Algorithm B but never backtracks ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |
| ← has variant | [Algorithm 7.2.2W (Walker's backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/algorithm-7-2-2w/) | (observed) | pf5b:7.2.2 p.5: 'a variant of Algorithm B' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |
| ← analysed by | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 pp.18-23: running-time estimates of backtrack programs set up as for Algorithm B ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) | broader external class | (observed) | MSC2020 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
