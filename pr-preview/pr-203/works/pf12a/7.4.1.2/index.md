# §7.4.1.2 Depth-first search · pf12a

> Section 7.4.1.2, Depth-first search, in Pre-fascicle 12a (pf12a) of The Art of Computer Programming: 4 algorithms, 5 theorems, 1 figure, 78 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 12a (draft), §7.4.1.2, pp. 3-24. Inventory record pf12a:7.4.1.2: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/

- **Record**: `pf12a:7.4.1.2` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf12a/7.4.1.2.toml))
- **Pages**: pp. 3–24 (draft pagination)
- **Exercises**: pp. 17–24 (draft pagination)
- **Answers**: pp. 25–41 (draft pagination)
- **Edition**: pf12a zeroth printing (revision -76), 18 Sep 2026
- **Parent**: pf12a [§7.4.1 Components and traversal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1/)
- **Incorporated into**: pending (announced, not yet published) — observed: taocp.html (sources/registry.tsv, sha256 bf8700b1): 7.4.1.2 is in the outline of 'the remaining subvolumes, currently in preparation'; no printed fascicle contains it; its excerpt v4f7:7.4.1.2 is printed but the section is not; was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc12a-ps-gz); [`research/inventory/prefascicles-8b-9c-12a-14a/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-8b-9c-12a-14a/LOG.md)

Searching digraphs: a quick digraph search (Algorithm Q), depth-first search (Algorithm D), strong components (Algorithm T), weak components (Algorithm W), then biconnected components and historical notes. Knuth's text also cites an Algorithm 7.4.1.2B (for bicomponents), which has no head in this draft. The preface names two CWEB programs as experimental implementations of Algorithms 7.4.1.2T and 7.4.1.2W (which program implements which is not stated separately). Exercise numbers 1-104 have 26 numbers absent (not yet written). Dummy exercise 999 not counted.

Same section number in other works: pf7a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.4.1.2/), v4f7 [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.4.1.2/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 6 | Strong components  | – |
| 11 | Weak components  | – |
| 15 | Biconnected components  | – |
| 16 | Historical notes  | – |
| 17 | Exercises  | – |

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/#alg-Q) | Quick digraph search | 3 | Q1–Q6 (6 steps) | (observed) | [fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc12a-ps-gz) p.3 |
| [Algorithm D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/#alg-D) | Depth-first search | 4 | D1–D8 (8 steps) | (observed) | [fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc12a-ps-gz) p.4 |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/#alg-T) | Strong components | 10 | T1–T9 (9 steps) | (observed) | [fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc12a-ps-gz) p.10 |
| [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/#alg-W) | Weak components | 14 | W1–W8 (8 steps) | (observed) | [fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc12a-ps-gz) p.14 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/#thm-D) | – | 6 | (observed) | [fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc12a-ps-gz) p.6 |
| [Lemma S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/#lemma-S) | – | 8 | (observed) | [fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc12a-ps-gz) p.8 |
| [Corollary S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/#cor-S) | – | 9 | (observed) | [fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc12a-ps-gz) p.9 |
| [Theorem T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/#thm-T) | – | 9 | (observed) | [fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc12a-ps-gz) p.9 |
| [Lemma W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/#lemma-W) | – | 12 | (observed) | [fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc12a-ps-gz) p.12 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 600](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/#fig-600) | – | 12 | – | – |

## Exercises

- **Count**: 78
- **Ranges**: 1-104
- **Recommended (Knuth's ▸ marks)**: 28
- **Numbering gaps**: 26
- **Research-level (rated 40+)**: [47](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/exercises/#ex-47) [HM46]
- **Dummy exercises not counted**: [999]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/exercises/).

## Concepts

- **Defines**: [Digraph search (visiting every vertex and arc)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph-search/), [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/depth-first-search/), [Algorithm 7.4.1.2Q (Quick digraph search)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-4-1-2q/), [Algorithm 7.4.1.2D (Depth-first search)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-4-1-2d/), [Theorem 7.4.1.2D (classifying nontree arcs by PRE and POST)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-4-1-2d/), [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/strong-component/), [Lemma 7.4.1.2S (structure of the unsettled vertices)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-4-1-2s/), [Corollary 7.4.1.2S (strong components as forest pieces)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-4-1-2s/), [Theorem 7.4.1.2T (LOW = PRE identifies a sink-component leader)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-4-1-2t/), [Algorithm 7.4.1.2T (Strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-4-1-2t/), [Weak component (Knuth's sense)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/weak-component/), [Lemma 7.4.1.2W (weak connectivity by cuts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-4-1-2w/), [Algorithm 7.4.1.2W (Weak components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-4-1-2w/)
- **Uses**: [Connected component (of a graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/connected-component/), [Biconnected component (bicomponent)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/biconnected-component/)

Basis of the list: concept records: research/inventory/concepts-graph-traversal-matching; biconnected-component is named (planned Algorithm 7.4.1.2B) but not defined; see its occurs_in

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 2.2.3T | v1 [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.2.3/#alg-T) in §2.2.3 |
| algorithm 7.4.1.2B | not inventoried |
| exercise 2.3.4.2-26 | not inventoried |
| section 5.3.1 | v3 [§5.3.1 Minimum-Comparison Sorting](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.3.1/) |
| section 7.2.1.6 | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/), v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.6/), v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/) |
| section 7.3 | not inventoried |
| theorem 2.3.4.2G | v1 [Theorem G](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.4.2/#thm-G) in §2.3.4.2 |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | algorithm 7.4.1.2T |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | section 7.4.1.2 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | theorem 7.4.1.2S |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | theorem 7.4.1.2T |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | algorithm 7.4.1.2T |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | section 7.4.1.2 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | theorem 7.4.1.2S |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | theorem 7.4.1.2T |

← [§7.4.1.1 Union-find algorithms](@works/pf12a/7.4.1.1/) · [pf12a contents](@works/pf12a/#contents)
