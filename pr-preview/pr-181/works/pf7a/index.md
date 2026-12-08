# Pre-fascicle 7a: Constraint satisfaction

> Pre-fascicle 7a of The Art of Computer Programming (pf7a): Constraint satisfaction. 3 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf7a/

- **Identifier**: `pf7a`
- **Kind**: Pre-fascicle
- **Section span**: 7.2.2.3
- **Title source**: [`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)
- **Pagination**: this draft's own pages; they are not the published fascicle's or volume's pages

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf7a/7.2.2.3/) | [Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf7a/7.2.2.3/) | 1-112 | 20 | 14 | 486 | (observed) |
| [§7.4.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf7a/7.4.1.2/) | [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf7a/7.4.1.2/) | vi-ix | 1 | 3 | unknown | (observed) |
| [§7.5.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf7a/7.5.1/) | [Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf7a/7.5.1/) | ix-xi | 1 | 2 | unknown | (observed) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f7/) | unit records' `incorporated_into` (e.g. v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f7/7.2.2.3/)) | (provisional) |
| contents page cites pages of | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4a/) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf7a/7.2.2.3/) `toc_locates` (e.g. §7 at 4A.1) | (observed) |
| contents page cites pages of | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4b/) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf7a/7.2.2.3/) `toc_locates` (e.g. §7.2.2 at 4B.30) | (observed) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm C (Exact covering with colors, dancing cells)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-3c/)
- [Algorithm D (Domain filtering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-3d/)
- [Algorithm 7.2.2.3N (near unanimity CSP solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-3n/)
- [Algorithm S (XCC with supports)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-3s/)
- [Algorithm 7.2.2.3V (visiting every solution to a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-3v/)
- [Clone of operations (and relational clone)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/clone-of-operations/)
- [Connected row convex (CRC) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/connected-row-convex-constraint/)
- [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/constraint-satisfaction-problem/)
- [Direct encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/csp-direct-encoding/)
- [Indicator problem I_k(Gamma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/csp-indicator-problem/)
- [Log encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/csp-log-encoding/)
- [Order encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/csp-order-encoding/)
- [Polymorphism of a relation (or of a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/csp-polymorphism/)
- [Translating CSP to SAT (domain encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/csp-sat-translation/)
- [Support encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/csp-support-encoding/)
- [Dancing cells](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/dancing-cells/)
- [Definition V (viable and weakly viable bindings; forward and domain consistency)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/definition-7-2-2-3v/)
- [WTD (weighted) variable ordering, dom/wdeg](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/dom-wdeg-heuristic/)
- [Domain filtering (constraint propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/domain-filtering/)
- [Doubly linked list](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/doubly-linked-list/)
- [Dynamic ordering of choices](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/dynamic-variable-ordering/)
- [Polarity and Galois connection](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/galois-connection/)
- [Domain consistency (DC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/generalized-arc-consistency/)
- [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/graph-coloring/)
- [Implicational (0/1/all) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/implicational-constraint/)
- [Lemma 7.2.2.3M (Maltsev seeds: equal forkings suffice)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/lemma-7-2-2-3m/)
- [Lemma 7.2.2.3N (NU seeds: equal (k-1)-wise projections suffice)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/lemma-7-2-2-3n/)
- [Lemma 7.2.2.3R (row convex path consistent binary CSPs extend greedily)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/lemma-7-2-2-3r/)
- [Maltsev operation (and Maltsev stubs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/maltsev-operation/)
- [Max-closed constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/max-closed-constraint/)
- [Sparse-set MCC solving (Algorithm F)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/mcc-sparse-set-method/)
- [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/median-algebra/)
- [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/monotone-boolean-function/)
- [Near-unanimity (NU) operation and its weakenings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/near-unanimity-operation/)
- [Path consistency](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/path-consistency/)
- [Potent set of relations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/potent-relation-set/)
- [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/satisfiability-problem/)
- [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/sparse-set/)
- [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/strong-component/)
- [Theorem P (Post: monotone self-dual functions are median compositions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-1-1p/)
- [Theorem 7.2.2.3D (the CSP dichotomy theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-3d/)
- [Theorem 7.2.2.3F (one indicator problem decides potency)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-3f/)
- [Theorem 7.2.2.3I (implicational CSPs are solvable in linear time)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-3i/)
- [Theorem 7.2.2.3P (closed sets of a polarity correspond)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-3p/)
- [Theorem 7.2.2.3R (path consistency makes CRC CSPs backtrack-free)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-3r/)
- [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/two-sat/)
- [Support matrix and trigger stacks for XCC](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/xcc-supports/)

## Sources

| Source | Kind | Title |
|---|---|---|
| [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc7a-ps-gz) | text | [Pre-Fascicle 7a: a draft of Section 7.2.2.3, Constraint Satisfaction (alpha test)](https://www-cs-faculty.stanford.edu/~knuth/fasc7a.ps.gz) |

## Declared coverage

- **Inventoried**: 100% of sections (1 of 1: 7.2.2.3 with 34 contents subsections, 20 algorithms, 14 theorems/lemmas/corollaries/definitions, 486 exercises in a sidecar; plus preface foretaste units 7.4.1.2 and 7.5.1; checked against its own index); concept layer: 37 concept records defined here (21 for the algebraic half pp.79-106: tractable families, polymorphisms, indicator problem, potency, Galois connections, clones, NU and Maltsev operations, Theorems I R F P D, Lemmas R N M, Algorithms N V: fascicle-inventory--pf7a-tractable-csp), unit defines/uses filled
- **Errata resolved**: unknown (no errata source pinned for this pre-fascicle)
- **State**: provisional record set (fascicle-inventory--prefascicles-5-7)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/coverage/).
