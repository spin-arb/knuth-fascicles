# Pre-fascicle 7a: Constraint satisfaction

> Pre-fascicle 7a of The Art of Computer Programming (pf7a): Constraint satisfaction. 3 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf7a/

- **Identifier**: `pf7a`
- **Kind**: Pre-fascicle
- **Section span**: 7.2.2.3
- **Title source**: [`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)
- **Pagination**: this draft's own pages; they are not the published fascicle's or volume's pages

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf7a/7.2.2.3/) | [Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf7a/7.2.2.3/) | 1-112 | 20 | 14 | 486 | (observed) |
| [§7.4.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf7a/7.4.1.2/) | [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf7a/7.4.1.2/) | vi-ix | 1 | 3 | unknown | (observed) |
| [§7.5.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf7a/7.5.1/) | [Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf7a/7.5.1/) | ix-xi | 1 | 2 | unknown | (observed) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/v4f7/) | unit records' `incorporated_into` (e.g. v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/v4f7/7.2.2.3/)) | (provisional) |
| contents page cites pages of | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/v4a/) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf7a/7.2.2.3/) `toc_locates` (e.g. §7 at 4A.1) | (observed) |
| contents page cites pages of | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/v4b/) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/works/pf7a/7.2.2.3/) `toc_locates` (e.g. §7.2.2 at 4B.30) | (observed) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm C (Exact covering with colors, dancing cells)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/algorithm-7-2-2-3c/)
- [Algorithm D (Domain filtering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/algorithm-7-2-2-3d/)
- [Algorithm S (XCC with supports)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/algorithm-7-2-2-3s/)
- [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/constraint-satisfaction-problem/)
- [Direct encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/csp-direct-encoding/)
- [Log encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/csp-log-encoding/)
- [Order encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/csp-order-encoding/)
- [Translating CSP to SAT (domain encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/csp-sat-translation/)
- [Support encoding (CSP to SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/csp-support-encoding/)
- [Dancing cells](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/dancing-cells/)
- [Definition V (viable and weakly viable bindings; forward and domain consistency)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/definition-7-2-2-3v/)
- [WTD (weighted) variable ordering, dom/wdeg](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/dom-wdeg-heuristic/)
- [Domain filtering (constraint propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/domain-filtering/)
- [Dynamic ordering of choices (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/dynamic-variable-ordering/)
- [Domain consistency (DC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/generalized-arc-consistency/)
- [Sparse-set MCC solving (Algorithm F)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/mcc-sparse-set-method/)
- [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/sparse-set/)
- [Support matrix and trigger stacks for XCC](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/concepts/xcc-supports/)

## Sources

| Source | Kind | Title |
|---|---|---|
| [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/sources/#src-fasc7a-ps-gz) | text | [Pre-Fascicle 7a: a draft of Section 7.2.2.3, Constraint Satisfaction (alpha test)](https://www-cs-faculty.stanford.edu/~knuth/fasc7a.ps.gz) |

## Declared coverage

- **Inventoried**: 100% of sections (1 of 1: 7.2.2.3 with 34 contents subsections, 20 algorithms, 14 theorems/lemmas/corollaries/definitions, 486 exercises in a sidecar; plus preface foretaste units 7.4.1.2 and 7.5.1; checked against its own index)
- **Errata resolved**: unknown (no errata source pinned for this pre-fascicle)
- **State**: provisional record set (fascicle-inventory--prefascicles-5-7)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-137/coverage/).
