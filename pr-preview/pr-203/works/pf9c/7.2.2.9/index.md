# §7.2.2.9 Estimating backtrack costs · pf9c

> Section 7.2.2.9, Estimating backtrack costs, in Pre-fascicle 9c (pf9c) of The Art of Computer Programming: 3 algorithms, 2 theorems, 7 figures, 29 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 9c (draft), §7.2.2.9, pp. 1-15. Inventory record pf9c:7.2.2.9: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/

- **Record**: `pf9c:7.2.2.9` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf9c/7.2.2.9.toml))
- **Pages**: pp. 1–15 (draft pagination)
- **Exercises**: pp. 13–15 (draft pagination)
- **Answers**: pp. 16–21 (draft pagination)
- **Edition**: pf9c zeroth printing (revision -88), 31 Oct 2026
- **Parent**: `pf9c:7.2.2` (no unit record yet); same section number recorded in [pf5b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/), [v4b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2/), [v4f5 §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2/)
- **Incorporated into**: pending (announced, not yet published) — observed: taocp.html (sources/registry.tsv, sha256 bf8700b1): 7.2.2.9 is in the outline of 'the remaining subvolumes, currently in preparation'; no printed fascicle contains it; was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc9c-ps-gz); [`research/inventory/prefascicles-8b-9c-12a-14a/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-8b-9c-12a-14a/LOG.md); [`research/inventory/concepts-backtrack-estimation-9c/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/LOG.md)

Estimating the size and cost of a backtrack tree by random sampling: path sampling (Algorithm P) and Chen's stratified subset sampling (Algorithm C), stratified trees, then a starred theoretical part with Theorem V and its corollary. Figures 400-406 (403 is also cited in the exercises). The preface's lists of research problems, unsolved questions and wanted credits are empty placeholders in this printing. Dummy exercises 99 and 999 are not counted.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 5 | Stratified trees  | – |
| 9 | ‡ Theoretical considerations (starred)  | – |
| 13 | Exercises  | – |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#alg-P) | Path sampling | 2 | P1–P4 (4 steps) | (observed) | [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc9c-ps-gz) p.2 |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#alg-C) | Chen subset sampling | 7 | C1–C5 (5 steps) | (observed) | [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc9c-ps-gz) p.7 |
| [Algorithm ans37](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#alg-ans37) | Steps V1-V11 (exact variance of Algorithm C, Theorem V) (in the answers; untitled (stated within answer 37)) | 21 | V1–V11 (11 steps) | (observed) | [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc9c-ps-gz) p.21 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem V](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#thm-V) | – | 12 | (observed) | [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc9c-ps-gz) p.12 |
| [Corollary V](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#cor-V) | – | 12 | (observed) | [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc9c-ps-gz) p.12 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 400](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#fig-400) | – | 1 | – | – |
| [Fig. 401](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#fig-401) | – | 4 | – | – |
| [Fig. 402](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#fig-402) | – | 5 | – | – |
| [Fig. 403](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#fig-403) | – | 6 | – | – |
| [Fig. 404](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#fig-404) | – | 8 | – | – |
| [Fig. 405](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#fig-405) | – | 9 | – | – |
| [Fig. 406](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/#fig-406) | – | 9 | – | – |

## Exercises

- **Count**: 29
- **Ranges**: 1-37
- **Recommended (Knuth's ▸ marks)**: 9
- **Numbering gaps**: 8
- **Dummy exercises not counted**: [99, 999]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9c/7.2.2.9/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.2.9P (Path sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-9p/), [Algorithm 7.2.2.9C (Chen subset sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-9c/), [Stratified tree and Chen subsets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stratified-tree/), [Theorem 7.2.2.9V (variance of Chen's estimator via critical pairs and hefts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-2-9v/), [Corollary 7.2.2.9V (integrality of the variance)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-2-2-9v/)
- **Uses**: [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/backtrack-cost-estimation/), [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2e/), [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-2e/), [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/backtrack-tree/), [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/xcc-problem/), [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/zero-suppressed-decision-diagram/), [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/n-queens-problem/)

Basis of the list: research/inventory/concepts-backtrack-estimation-9c

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 7.2.2E | pf5b [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/#alg-E) in §7.2.2, v4b [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2/#alg-E) in §7.2.2, v4f5 [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2/#alg-E) in §7.2.2 |
| exercise 2.3.4.4-6 | not inventoried |
| exercise MPR-138 | not inventoried |
| exercise MPR-48 | not inventoried |
| section 7.2.2 | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/), v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2/), v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2/) |
| section 7.2.2.5 | pf8b [§7.2.2.5 Cliques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8b/7.2.2.5/) |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) | section 7.2.2.9 |

[pf9c contents](@works/pf9c/#contents)
