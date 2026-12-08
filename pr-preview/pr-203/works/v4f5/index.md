# Volume 4, Fascicle 5: Mathematical Preliminaries Redux; Introduction to Backtracking; Dancing Links

> Volume 4, Fascicle 5 of The Art of Computer Programming (v4f5): Mathematical Preliminaries Redux; Introduction to Backtracking; Dancing Links. 6 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/

- **Identifier**: `v4f5`
- **Kind**: Fascicle
- **Section span**: 7.2.2–7.2.2.1
- **Title source**: [`inventory/units/v4f5/_work.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f5/_work.toml)
- **Edition read**: printed fascicle (2019) located through err4f5.textxt page keys and the pf5a/pf5b/pf5c alpha-test drafts with measured page offsets; the printed text itself is not freely available and was not read
- **Body pages**: 1-181 (MPR 1-27, 7.2.2 28-61, p.62 unknown, 7.2.2.1 63-181; provisional zones)
- **Answer pages**: 182-359 (MPR 182-205, 7.2.2 206-223, 7.2.2.1 224-359; provisional zones; p.360 carries a later-added answer)
- **Index pages**: 361-383 (start from the err4f5 head; end provisional)
- **Incorporated into**: v4b — provisional; Fascicles 5 and 6 became Volume 4B (2022)

The six draft zones, shifted by their measured offsets, tile the printed body and answers with no overlap; 135 errata anchors fall exactly on the predicted page, 17 within the named item's span, 1 outside it (research/inventory/v4f5-printed-units/data/errata-anchors.tsv).

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§front-matter](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/front-matter/) | [Front matter (title, copyright and contents pages)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/front-matter/) | ii-viii (span provisional) | – | – | 0 | (provisional) |
| [§index](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/index/) | [Index and Glossary](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/index/) | 361-383 (start observed from the err4f5 head 'and following'; end provisional: p.384 holds a section added after the index in a later printing) | – | – | 0 | (provisional) |
| [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/mpr/) | [Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/mpr/) | 1-27 | – | – | unknown | (provisional) |
| [§preface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/preface/) | [Preface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/preface/) | iv (only page established) | – | – | 0 | (provisional) |
| [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2/) | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2/) | 28-61 | 8 | 2 | unknown | (provisional) |
| [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2.1/) | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2.1/) | 63-181 | 12 | 3 | unknown | (provisional) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/) | unit records' `incorporated_into` (e.g. v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/mpr/)) | (provisional) |
| incorporates (from draft) | [pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5a/) | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5a/mpr/) records `incorporated_into = v4f5:mpr` | (provisional) |
| incorporates (from draft) | [pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) records `incorporated_into = v4f5:7.2.2` | (provisional) |
| incorporates (from draft) | [pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) records `incorporated_into = v4f5:7.2.2.1` | (provisional) |
| incorporated into | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/) | coverage surface: “Volume 4B: combinatorial algorithms part 2 (incorporates fascicles 5-6)” ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)) | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/) for the whole series.

## Concepts recorded here

- [Ace Now (card game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ace-now/)
- [Algorithm 7.2.2.1N (counting exact covers by bitwise dynamic programming)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-1n/)
- [Algorithm 7.2.2.1P (preprocessing for exact covering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-1p/)
- [Algorithm 7.2.2.1X$ (min-cost exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-1x-dollar/)
- [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2b/)
- [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2c/)
- [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2e/)
- [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2l/)
- [Algorithm 7.2.2W (Walker's backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2w/)
- [Almost surely (a.s.)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/almost-surely/)
- [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/backtrack-cost-estimation/)
- [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/backtrack-tree/)
- [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/backtracking/)
- [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bipartite-matching/)
- [Branch and bound](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/branch-and-bound/)
- [Cantelli's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cantelli-inequality/)
- [Chebyshev's inequality (Bienaymé-Chebyshev)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/chebyshevs-inequality/)
- [Combinatorial nullstellensatz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/combinatorial-nullstellensatz/)
- [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/commafree-code/)
- [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/conditional-expectation/)
- [Conditional expectation inequality (Ross)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/conditional-expectation-inequality/)
- [Conditional probability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/conditional-probability/)
- [Coupling](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/coupling-of-random-variables/)
- [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dancing-links/)
- [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/depth-first-search/)
- [Doob martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/doob-martingale/)
- [Doubly linked list](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/doubly-linked-list/)
- [Dynamic ordering of choices](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dynamic-variable-ordering/)
- [Factoring an exact cover problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/factoring-an-exact-cover-problem/)
- [Fair sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/fair-sequence/)
- [First moment principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/first-moment-principle/)
- [FKG inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/fkg-inequality/)
- [Four functions theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/four-functions-theorem/)
- [Heap (heap-ordered array)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/heap/)
- [Hoeffding-Azuma inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hoeffding-azuma-inequality/)
- [Importance sampling](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/importance-sampling/)
- [Jensen's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jensens-inequality/)
- [Independence and k-wise independence of random variables](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/k-wise-independence/)
- [Kolmogorov's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/kolmogorovs-inequality/)
- [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/langford-pairs/)
- [Lemma 7.2.2.1D (dominant nodes of a direct-sum search tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-2-2-1d/)
- [Exploiting local equivalence (bipairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/local-equivalence/)
- [Markov's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/markovs-inequality/)
- [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/martingale/)
- [Maximal inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/maximal-inequality/)
- [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mcc-problem/)
- [Method of bounded differences](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/method-of-bounded-differences/)
- [Minimum-cost exact cover (and min-cost XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/min-cost-exact-cover/)
- [Minwise independent permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/minwise-independent-permutations/)
- [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mrv-heuristic/)
- [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/n-queens-problem/)
- [Nontransitive dice](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/nontransitive-dice/)
- [Preprocessing exact cover options (blocking and forcing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/option-preprocessing/)
- [Optional stopping principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/optional-stopping-principle/)
- [Paley-Zygmund inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/paley-zygmund-inequality/)
- [Pentominoes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/pentomino/)
- [Perfect matching problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/perfect-matching-problem/)
- [Pólya's urn model](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/polya-urn-model/)
- [Polycubes (and the Soma cube)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/polycube/)
- [Polyominoes (and their packing as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/polyomino/)
- [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/primary-and-secondary-items/)
- [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/probability-space/)
- [Progress reports and the completion estimate of a backtrack search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/progress-report/)
- [Quite surely (q.s.)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/quite-surely/)
- [Random variable](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/random-variable/)
- [Relative entropy (Kullback-Leibler divergence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/relative-entropy/)
- [Reversible memory: UNDO stack with stamping](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/reversible-memory-stack/)
- [Second moment principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/second-moment-principle/)
- [Set cover problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/set-cover-problem/)
- [Stopping rule](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stopping-rule/)
- [Submartingale and supermartingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/submartingale/)
- [Sudoku (as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sudoku/)
- [Theorem 7.2.2.1E (search-tree size of Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-2-1e/)
- [Theorem 7.2.2.1S (strong solutions exist)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-2-1s/)
- [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-2e/)
- [Union inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/union-inequality/)
- [Wald's equation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/wald-equation/)
- [Word rectangles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/word-rectangle/)
- [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/xcc-problem/)

## Errata

| Source | Title | Entries (heads counted) |
|---|---|---|
| [err4f5.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-err4f5-ps-gz) | [Errata for Volume 4 Fascicle 5 (final, 2022)](https://www-cs-faculty.stanford.edu/~knuth/err4f5.ps.gz) | PostScript, not counted |
| [all4f5.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-all4f5-ps-gz) | [Errata for Volume 4 Fascicle 5, long form](https://www-cs-faculty.stanford.edu/~knuth/all4f5.ps.gz) | PostScript, not counted |
| [err4f5.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-err4f5-textxt) | [Errata for Volume 4 Fascicle 5, TeX form](https://www-cs-faculty.stanford.edu/~knuth/err4f5.textxt); vendored copy [`sources/knuth/errata/err4f5.textxt`](https://github.com/spin-arb/knuth-fascicles/blob/master/sources/knuth/errata/err4f5.textxt) | 212 entries (94 bugs, 93 amendments, 25 improvements, 0 plans); dated 19.09.17–22.07.25 |

213 structured errata rows are recorded for this work; see [the errata index](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#v4f5).

## Declared coverage

- **Inventoried**: 100% of sections, provisional (6 of 6 units: front matter, preface, MPR, 7.2.2, 7.2.2.1, index; printed pages from six draft-to-print zones with observed offsets, 152 of 153 errata item anchors agreeing; 1,391 draft items aligned, 126 observed by a naming erratum, 1 divergence; exercise sidecars; counts unknown)
- **Errata resolved**: 100% of err4f5.textxt (213 of 213 entries; the 4 page-0.666 worked examples excluded): each located in a v4f5 unit and item (200 observed against the pf5a/pf5b/pf5c drafts by old wording or aligned numbered item, 13 provisional: no draft counterpart or post-print material), classified, 69 linked to concept records and summarised; author-checked only
- **State**: provisional record sets: errata (errata-resolution--err4f5-resolution, err4f5-pf5-upgrade), units (fascicle-inventory--v4f5-printed-units)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/coverage/).
