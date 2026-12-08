# Pre-fascicle 6a: Satisfiability

> Pre-fascicle 6a of The Art of Computer Programming (pf6a): Satisfiability. 1 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf6a/

- **Identifier**: `pf6a`
- **Kind**: Pre-fascicle
- **Section span**: 7.2.2.2
- **Title source**: [`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)
- **Pagination**: this draft's own pages; they are not the published fascicle's or volume's pages

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf6a/7.2.2.2/) | [Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf6a/7.2.2.2/) | 1-132 | 22 | 16 | 526 | (observed) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/v4f6/) | unit records' `incorporated_into` (e.g. v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/v4f6/7.2.2.2/)) | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm 7.2.2.2A (Satisfiability by backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2a/)
- [Algorithm 7.2.2.2B (Satisfiability by watching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2b/)
- [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2c/)
- [Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2d/)
- [Algorithm 7.2.2.2I (Satisfiability by clause learning; Cook's Method I)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2i/)
- [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2l/)
- [Algorithm 7.2.2.2M (Local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2m/)
- [Algorithm 7.2.2.2P (Satisfiability by random walk)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2p/)
- [Algorithm 7.2.2.2S (Survey propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2s/)
- [Algorithm 7.2.2.2W (WalkSAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2w/)
- [Algorithm 7.2.2.2X (Lookahead for Algorithm L)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2x/)
- [Algorithm 7.2.2.2Y (Double lookahead for Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-2-2-2y/)
- [Autarky](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/autarky/)
- [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/backtracking/)
- [Ballot numbers C_pq (Catalan triangle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/ballot-number/)
- [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/bipartite-matching/)
- [Clause learning (conflict analysis)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/clause-learning/)
- [Purging learned clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/clause-purging/)
- [Conditional probability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/conditional-probability/)
- [Conflict-driven clause learning (CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/conflict-driven-clause-learning/)
- [Corollary 7.2.2.2W (repeated random walks on 3SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/corollary-7-2-2-2w/)
- [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/dancing-links/)
- [DPLL algorithm (SAT by partial assignment and backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/dpll-procedure/)
- [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/exact-cover-problem/)
- [FKG inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/fkg-inequality/)
- [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/graph/)
- [Implication digraph of 2SAT clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/implication-digraph/)
- [Independent sets, vertex covers and cliques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/independent-set/)
- [Lemma 7.2.2.2B (Ben-Sasson-Wigderson: wide refutations imply long ones)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/lemma-7-2-2-2b/)
- [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/lemma-7-2-2-2l/)
- [Literal block distance (signature of a learned clause)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/literal-block-distance/)
- [Lookahead (for SAT branching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/lookahead-sat-solving/)
- [Mobius series (Mobius polynomial) of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/mobius-polynomial-of-graph/)
- [Probabilistic method](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/probabilistic-method/)
- [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/probability-space/)
- [Pure literal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/pure-literal/)
- [Random k-SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/random-k-sat/)
- [Reluctant doubling (Luby-Sinclair-Zuckerman restart sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/reluctant-doubling/)
- [Resolution refutation (proof of unsatisfiability by resolution)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/resolution-refutation/)
- [Resolution (inference rule on clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/resolution-rule/)
- [Certificate of unsatisfiability (reverse unit propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/rup-certificate/)
- [Literal flushing and restarts in CDCL](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/sat-restarts/)
- [Satisfiability threshold (phase transition of random k-SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/sat-threshold/)
- [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/satisfiability-problem/)
- [Stirling numbers of the second kind (set partitions into m blocks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/stirling-subset-number/)
- [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/strong-component/)
- [Survey propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/survey-propagation/)
- [Theorem 7.2.2.2B (restricted pigeonhole axioms need refutation width m/6000)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-2-2-2b/)
- [Theorem 7.2.2.2C (the 2SAT threshold is 1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-2-2-2c/)
- [Theorem 7.2.2.2F (Cartier-Foata: the sum of all traces is 1/M_G)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-2-2-2f/)
- [Theorem 7.2.2.2G (learned clauses form a certificate of unsatisfiability)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-2-2-2g/)
- [Theorem 7.2.2.2J (Shearer's degree bound for the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-2-2-2j/)
- [Theorem 7.2.2.2K (Kolipaka-Szegedy bound for local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-2-2-2k/)
- [Theorem 7.2.2.2L (Lovasz's local condition)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-2-2-2l/)
- [Theorem 7.2.2.2M (Moser-Tardos bound)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-2-2-2m/)
- [Theorem 7.2.2.2R (refutation trees for 'no maximal element' need 2^(m-1) - 1 steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-2-2-2r/)
- [Theorem 7.2.2.2S (Shearer's exact region for the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-2-2-2s/)
- [Theorem 7.2.2.2U (random walk on satisfiable 3SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-2-2-2u/)
- [Trace (partially commutative word) and its empilement](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/trace-monoid/)
- [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/two-sat/)
- [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/unit-propagation/)
- [Watched literals (lazy clause data structure)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/watched-literals/)

## Sources

| Source | Kind | Title |
|---|---|---|
| [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc6a-ps-gz) | text | [Pre-Fascicle 6a: a draft of Section 7.2.2.2, Satisfiability (alpha test)](https://www-cs-faculty.stanford.edu/~knuth/fasc6a.ps.gz) |

## Declared coverage

- **Inventoried**: 100% of sections (1 of 1: 7.2.2.2 with 17 contents parts and 33 further run-in headings, 22 algorithms, 16 theorems/lemmas/corollaries, Program P', 526 exercises in a sidecar; checked against its own index of algorithms and theorems)
- **Errata resolved**: unknown (no errata source pinned for this pre-fascicle)
- **State**: provisional record set (fascicle-inventory--prefascicles-5-7); concept layer for pp.27-77 (backtracking, lookahead, random clauses, resolution, clause learning: 32 records with located content) condensed by fascicle-inventory--concepts-satisfiability; pp.77-95 (Monte Carlo Algorithms P and W, reluctant doubling, the Local Lemma, traces and the Mobius polynomial, Algorithm M with Theorems M, S and K, survey propagation Algorithm S: 18 records, 16 new, 99 located content items) condensed by fascicle-inventory--concepts-satisfiability-monte-carlo; unit lists all 50 defined concepts; pp.1-26 and 95-132 not yet condensed; MSC2020/ACM CCS facets of its 30 concepts second-read: 82 of 85 observed, 3 match strengths corrected (classification-crosswalk--pf6a-msc-ccs-second-reading)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/coverage/).
