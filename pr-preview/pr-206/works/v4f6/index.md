# Volume 4, Fascicle 6: Satisfiability

> Volume 4, Fascicle 6 of The Art of Computer Programming (v4f6): Satisfiability. 5 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/

- **Identifier**: `v4f6`
- **Kind**: Fascicle
- **Section span**: 7.2.2.2
- **Title source**: [`inventory/units/v4f6/_work.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f6/_work.toml)
- **Edition read**: printed fascicle (2015) located through err4f6.textxt page keys and the pf6a alpha draft, whose pagination it shares; the printed text itself was not read
- **Body pages**: 1-132 (7.2.2.2 text), exercises 133-184
- **Answer pages**: 185-291
- **Index pages**: 292 (algorithms and theorems), 293-310
- **Incorporated into**: v4b

xiii+310 pp. (taocp.html). Volume 4B (2022) incorporates it (taocp.html: the fascicle errata make the fascicles preceding 4B essentially consistent with its first printing).

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§front-matter](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/front-matter/) | [Front matter (title, copyright and contents pages)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/front-matter/) | i-xiii | – | – | 0 | (provisional) |
| [§index](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/index/) | [Index and Glossary](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/index/) | 293-310 | – | – | 0 | (provisional) |
| [§index-to-algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/index-to-algorithms/) | [Index to Algorithms and Theorems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/index-to-algorithms/) | 292 | – | – | 0 | (provisional) |
| [§preface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/preface/) | [Preface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/preface/) | iii-vii | – | – | 0 | (provisional) |
| [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/7.2.2.2/) | [Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/7.2.2.2/) | 1-132 | 22 | 16 | 526 | (provisional) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/) | unit records' `incorporated_into` (e.g. v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/7.2.2.2/)) | (provisional) |
| incorporates (from draft) | [pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/) records `incorporated_into = v4f6:7.2.2.2` | (provisional) |
| incorporated into | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/) | coverage surface: “Volume 4B: combinatorial algorithms part 2 (incorporates fascicles 5-6)” ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)) | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm 7.2.2.2A (Satisfiability by backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2a/)
- [Algorithm 7.2.2.2B (Satisfiability by watching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2b/)
- [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2c/)
- [Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2d/)
- [Algorithm 7.2.2.2I (Satisfiability by clause learning; Cook's Method I)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2i/)
- [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2l/)
- [Algorithm 7.2.2.2M (Local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2m/)
- [Algorithm 7.2.2.2P (Satisfiability by random walk)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2p/)
- [Algorithm 7.2.2.2S (Survey propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2s/)
- [Algorithm 7.2.2.2W (WalkSAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2w/)
- [Algorithm 7.2.2.2X (Lookahead for Algorithm L)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2x/)
- [Algorithm 7.2.2.2Y (Double lookahead for Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2y/)
- [Autarky](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/autarky/)
- [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/bipartite-matching/)
- [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/boolean-chain/)
- [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/boolean-normal-forms/)
- [Bounded model checking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/bounded-model-checking/)
- [Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/cardinality-constraint-clauses/)
- [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/cellular-automaton-3x3/)
- [Clause learning (conflict analysis)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/clause-learning/)
- [Purging learned clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/clause-purging/)
- [Conditional probability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/conditional-probability/)
- [Conflict-driven clause learning (CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/conflict-driven-clause-learning/)
- [Corollary 7.2.2.2W (repeated random walks on 3SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/corollary-7-2-2-2w/)
- [Digital tomography (binary image reconstruction from projections)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/digital-tomography/)
- [Learning a short DNF from examples by SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/dnf-learning-clauses/)
- [DPLL algorithm (SAT by partial assignment and backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/dpll-procedure/)
- [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/exact-cover-problem/)
- [Factoring as SAT (factor_fifo, factor_lifo, factor_rand)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/factoring-clauses/)
- [FKG inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/fkg-inequality/)
- [Conway's Game of Life](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/game-of-life/)
- [Graph colouring as SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/graph-coloring-clauses/)
- [Implication digraph of 2SAT clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/implication-digraph/)
- [Langford clauses langford(n) and langford'(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/langford-clauses/)
- [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/langford-pairs/)
- [Lemma 7.2.2.2B (Ben-Sasson-Wigderson: wide refutations imply long ones)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/lemma-7-2-2-2b/)
- [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/lemma-7-2-2-2l/)
- [Literal block distance (signature of a learned clause)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/literal-block-distance/)
- [Lookahead (for SAT branching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/lookahead-sat-solving/)
- [McGregor graph (map of Gardner's 1975 April Fool hoax)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/mcgregor-graph/)
- [Mobius series (Mobius polynomial) of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/mobius-polynomial-of-graph/)
- [Mutual exclusion protocols (Alice and Bob; Dijkstra, Peterson)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/mutual-exclusion-protocol/)
- [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/n-queens-problem/)
- [Probabilistic method](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/probabilistic-method/)
- [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/probability-space/)
- [Pure literal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/pure-literal/)
- [Random k-SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/random-k-sat/)
- [Reluctant doubling (Luby-Sinclair-Zuckerman restart sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/reluctant-doubling/)
- [Resolution refutation (proof of unsatisfiability by resolution)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/resolution-refutation/)
- [Resolution (inference rule on clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/resolution-rule/)
- [Rivest's clauses R and R' (SAT test cases)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/rivest-clauses/)
- [Certificate of unsatisfiability (reverse unit propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/rup-certificate/)
- [Literal flushing and restarts in CDCL](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/sat-restarts/)
- [Satisfiability threshold (phase transition of random k-SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/sat-threshold/)
- [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/satisfiability-problem/)
- [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/strong-component/)
- [Single-stuck-at fault testing by SAT (ATPG)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/stuck-at-fault-testing/)
- [Survey propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/survey-propagation/)
- [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/symmetric-boolean-function/)
- [Theorem 7.2.2.2B (restricted pigeonhole axioms need refutation width m/6000)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2b/)
- [Theorem 7.2.2.2C (the 2SAT threshold is 1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2c/)
- [Theorem 7.2.2.2F (Cartier-Foata: the sum of all traces is 1/M_G)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2f/)
- [Theorem 7.2.2.2G (learned clauses form a certificate of unsatisfiability)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2g/)
- [Theorem 7.2.2.2J (Shearer's degree bound for the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2j/)
- [Theorem 7.2.2.2K (Kolipaka-Szegedy bound for local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2k/)
- [Theorem 7.2.2.2L (Lovasz's local condition)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2l/)
- [Theorem 7.2.2.2M (Moser-Tardos bound)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2m/)
- [Theorem 7.2.2.2R (refutation trees for 'no maximal element' need 2^(m-1) - 1 steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2r/)
- [Theorem 7.2.2.2S (Shearer's exact region for the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2s/)
- [Theorem 7.2.2.2U (random walk on satisfiable 3SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2u/)
- [Trace (partially commutative word) and its empilement](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/trace-monoid/)
- [Tseytin encoding of a Boolean chain](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/tseytin-encoding/)
- [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/two-sat/)
- [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/unit-propagation/)
- [Van der Waerden numbers W(j,k) and the clauses waerden(j,k;n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/van-der-waerden-number/)
- [Watched literals (lazy clause data structure)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/watched-literals/)

## Errata

| Source | Title | Entries (heads counted) |
|---|---|---|
| [err4f6.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-err4f6-ps-gz) | [Errata for Volume 4 Fascicle 6 (final, 2022)](https://www-cs-faculty.stanford.edu/~knuth/err4f6.ps.gz) | PostScript, not counted |
| [all4f6.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-all4f6-ps-gz) | [Errata for Volume 4 Fascicle 6, long form](https://www-cs-faculty.stanford.edu/~knuth/all4f6.ps.gz) | PostScript, not counted |
| [err4f6.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-err4f6-textxt) | [Errata for Volume 4 Fascicle 6, TeX form](https://www-cs-faculty.stanford.edu/~knuth/err4f6.textxt); vendored copy [`sources/knuth/errata/err4f6.textxt`](https://github.com/spin-arb/knuth-fascicles/blob/master/sources/knuth/errata/err4f6.textxt) | 203 entries (95 bugs, 79 amendments, 29 improvements, 0 plans); dated 06.03.19–22.07.21 |

207 structured errata rows are recorded for this work; see [the errata index](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#v4f6).

## Declared coverage

- **Inventoried**: 100% of sections (5 of 5 units: front matter, preface, 7.2.2.2, index to algorithms, index), aligned page for page to pf6a: 149 err4f6 keys naming a numbered item agree with the draft page (141 same page, 8 continuation, 0 differ) and xiii+310 pp. matches the draft; 7.2.2.2 lists 51 subsections, 22 algorithms, 16 theorems, 23 figures, 7 tables and 526 exercises in a sidecar, observed where an errata key names the item, otherwise provisional; printed text not read
- **Errata resolved**: 100% of err4f6.textxt (207 of 207 entries; the 4 page-0.666 worked examples excluded): each located in a v4f6 unit and item (200 observed against the pf6a draft, whose pagination matches the printed fascicle at every named anchor; 7 provisional: title page, 3 preface lines, 3 text lines), classified, 54 linked to concept records and summarised; author-checked only
- **State**: provisional record set (fascicle-inventory--v4f6-v4f7-printed-units); errata column: provisional record set (errata-resolution--err4f6-resolution)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/coverage/).
