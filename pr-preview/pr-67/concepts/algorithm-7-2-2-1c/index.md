# Algorithm 7.2.2.1C (exact covering with colors)

> Algorithm C: Algorithm X extended to colours, visiting every solution of an XCC problem by 'committing' coloured secondary items (purifying their lists) instead of covering them.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/algorithm-7-2-2-1c/

Concept `algorithm-7-2-2-1c`, type algorithm.

# Algorithm 7.2.2.1C (exact covering with colors)

Algorithm C: Algorithm X extended to colours, visiting every solution of an XCC problem by 'committing' coloured secondary items (purifying their lists) instead of covering them.

- **Record**: `algorithm-7-2-2-1c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1c.toml))
- **Type**: algorithm
- **Aliases**: Algorithm C, DLX2 (Knuth's CWEB implementation)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/7.2.2.1/), p. 26 (draft pagination); observed): Input: an XCC problem in the Table 2 layout (Table 1 plus a COLOR field: c \> 0 for an explicit colour, 0 otherwise; header colours unused, spacer colours nonnegative). Output: every solution, as for Algorithm X.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz) p.26

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/7.2.2.1/), p. 26 (draft pagination); observed): Steps C1-C8 match X1-X8 except that C5 commits each other item of the chosen option and C6 uncommits in reverse. commit(p, j): cover'(j) if COLOR(p) = 0, purify(p) if COLOR(p) \> 0. purify(p): for every node q in the list of item TOP(p), set COLOR(q) \<- -1 if it has p's colour, else hide'(q). unpurify restores colour c or unhides, walking upward.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz) p.26
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/7.2.2.1/), p. 26 (draft pagination); observed): cover', hide', uncover', unhide' are the operations of Algorithm X except that hide'/unhide' skip nodes with COLOR \< 0, so a list already purified is not purged again.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz) p.26
- **invariant** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/7.2.2.1/), p. 25 (draft pagination); observed): After committing, every secondary item fixed to colour c by a chosen option has only colour-c options left, marked COLOR = -1 (nodes already known correct, except hidden ones); uncoloured secondary items are covered outright.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz) p.25

### Results

- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/7.2.2.1/), p. 26 (draft pagination); observed): Algorithm C is almost word-for-word identical to Algorithm X, and solves every XCC problem, hence every CSP (p.28).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz) p.26

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/7.2.2.1/), p. 27 (draft pagination); observed): MacMahon's 24 triangles in a hexagon with all-white boundary: all solutions in 5.2 G-mems once hexagon symmetry (fixing the all-white triangle) and colour symmetry (exercise 122) are removed.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz) p.27

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/7.2.2.1/), p. 59 (draft pagination); observed): Knuth extended Algorithm X to Algorithm C in November 2000 while thinking about two-dimensional de Bruijn sequences; CWEB program DLX2 (2016) implements it.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz) p.59; programs.html entry DLX2 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv))

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/7.2.2.1/) |
| defined | `v4b:7.2.2.1` (no unit record yet); same section number recorded in [pf5c §7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 p.26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz)): almost word-for-word identical to Algorithm X |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.25-26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz)); programs.html entry DLX2 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-programs-html)) |
| → implements | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.26 step C3 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz)) |
| → solves | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz)): XC is a special case of XCC |
| ← has variant | [Algorithm 7.2.2.1C$ (min-cost covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/algorithm-7-2-2-1c-dollar/) | (observed) | pf5c:7.2.2.1 p.52 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz)); programs.html entry DLX5 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv)): extension to min-cost covers |
| ← has variant | [Algorithm 7.2.2.1M (covering with multiplicities and colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/algorithm-7-2-2-1m/) | (observed) | pf5c:7.2.2.1 p.33 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz)): extends Algorithms X and C |
| ← has variant | [Algorithm 7.2.2.1Z (dancing with ZDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/algorithm-7-2-2-1z/) | (observed) | pf5c:7.2.2.1 p.56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc5c-ps-gz)): every step slightly different from the corresponding step of C; only Z2 substantially |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [initial-research-surface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/research/inventory/initial-research-surface/) | `research/inventory/initial-research-surface/` | 23 observation, 5 operation, 4 oracle, 4 counterexample, 3 conjecture, 2 obstruction, 1 unknown | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | code and label 'Combinatorics in computer science' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
