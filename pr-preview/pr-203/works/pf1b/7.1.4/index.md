# §7.1.4 Binary decision diagrams · pf1b

> Section 7.1.4, Binary decision diagrams, in Pre-fascicle 1b (pf1b) of The Art of Computer Programming: 13 algorithms, 13 theorems, 9 figures, 2 tables, 264 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 1b (draft), §7.1.4, pp. 0-56. Inventory record pf1b:7.1.4: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/

- **Record**: `pf1b:7.1.4` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf1b/7.1.4.toml))
- **Pages**: pp. 0–56 (draft pagination)
- **Exercises**: pp. 57–78 (draft pagination)
- **Answers**: pp. 79–135 (draft pagination)
- **Edition**: pf1b pre-fascicle 1b, zeroth printing (revision 6), 22 December 2008 (copyright page; copyright 2008)
- **Parent**: `pf1b:7.1` (no unit record yet)
- **Incorporated into**: v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.4/) — provisional; immediate next stage (inventory/README.md, Lineage); basis: v4f1:7.1.4 keys every subsection to this draft (draft = pf1b:7.1.4) and v4a:7.1.4 names v4f1:7.1.4 as fascicle_predecessor; earlier basis: title page 'A draft of Section 7.1.4: Binary decision diagrams' and section-number match; was v4a:7.1.4 before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz); [`research/inventory/pf1b-bdd/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/LOG.md)

Pre-fascicle 1b (2008 draft) of Section 7.1.4: BDDs as canonical reduced ordered decision dags (beads), bottom-up counting, optimisation and the semiring view, reduction (Algorithm R), breadth-first synthesis (Algorithm S), BDD bases with unique tables and memo caches (Algorithm U), ternary operations, quantifiers and composition, worst and average sizes and quasi-BDDs, size theorems for hidden weighted bit, permutation matrices and multiplication, variable ordering (master profile charts, level swaps, jump theorems, sifting), read-once functions, ZDDs (exact cover, dictionaries, simple paths, prime implicants), history. Page 0 holds the section heading and the start of the text; the 2008 pages differ from Volume 4A (2011).

Same section number in other works: v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.4/), v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.4/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 0 | Section heading 7.1.4 and opening epigraph  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.0 |
| 4 | BDD virtues  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.4 |
| 7 | Boolean programming and beyond  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.7 |
| 10 | ‡ A sweeping generalization  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.10 |
| 11 | Friendly functions  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.11 |
| 13 | Shared BDDs  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.13 |
| 14 | Operations on BDDs  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.14 |
| 16 | Synthesis of BDDs  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.16 |
| 22 | Synthesis in a BDD base  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.22 |
| 27 | ‡ Ternary operations  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.27 |
| 28 | ‡ Quantifiers  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.28 |
| 30 | ‡ Functional composition  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.30 |
| 31 | Nasty functions  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.31 |
| 37 | ‡ Optimizing the order  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.37 |
| 38 | ‡ Local reordering  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.38 |
| 41 | ‡ Dynamic reordering  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.41 |
| 44 | ‡ Read-once functions  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.44 |
| 45 | ‡ Multiplication  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.45 |
| 47 | Zero-suppressed BDDs: A combinatorial alternative  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.47 |
| 50 | ZDDs as dictionaries  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.50 |
| 51 | ZDDs to represent simple paths  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.51 |
| 53 | ‡ ZDDs and prime implicants  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.53 |
| 55 | A brief history  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.55 |
| 56 | Caveat  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) run-in heading p.56 |
| 57 | Exercises  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.57 |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-C) | Count solutions | 5 | C1, C2 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.5 |
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-B) | Solutions of maximum weight | 7 | B1–B4 (4 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.7 |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-R) | Reduction to a BDD | 14–15 | R1–R9 (9 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.14-15 |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-S) | Breadth-first synthesis of BDDs | 20–21 | S1–S12 (12 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.20-21 |
| [Algorithm U](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-U) | Unique table lookup | 25 | U1–U3 (3 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.25 |
| [Algorithm J](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-J) | Sifting a variable | 41–42 | J1–J7 (7 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.41-42 |
| [Algorithm I](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-I) | – (in the answers; untitled, stated in the answer; tests whether two BDDs in sequential form define the same function) | 80 | I1–I4 (4 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.80 (answer 10) |
| [Algorithm A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-A) | – (in the answers; untitled, stated in the answer; analogue of Algorithm B for the solution of maximum reliability contribution) | 82 | A1–A4 (4 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.82 (answer 30) |
| [Algorithm K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-K) | – (in the answers; untitled, stated in the answer; computes the status variables t1..tn (canalizing tests) from the BDD) | 83 | K1–K3 (3 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.83 (answer 38) |
| [Algorithm N](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-N) | – (in the answers; untitled, stated in the answer; caching scheme for functional composition with NEWG) | 94 | N1–N5 (5 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.94 (answer 102) |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-H) | – (in the answers; untitled, stated in the answer; profile and quasi-profile of the permuted hidden weighted bit function via slates) | 97 | H1–H7 (7 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.97 (answer 124) |
| [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-E) | – (in the answers; untitled, stated in the answer; packing a QDD level (ELIM), used for jump-up in master-profile-chart computation) | 103 | E1–E3 (3 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.103 (answer 138) |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#alg-T) | – (in the answers; untitled, stated in the answer; Rudell's swap in place of two adjacent levels) | 105 | T1–T5 (5 steps) | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.105 (answer 147) |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#thm-M) | – | 12 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.12 |
| [Theorem U](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#thm-U) | – | 32 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.32 |
| [Theorem B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#thm-B) | – | 35 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.35 |
| [Theorem K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#thm-K) | – | 36 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.36 |
| [Theorem J-plus](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#thm-J-plus) | Theorem J+ | 40 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.40 |
| [Theorem J-minus](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#thm-J-minus) | Theorem J- | 40 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.40 |
| [Theorem W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#thm-W) | – | 44 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.44 |
| [Theorem X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#thm-X) | – | 45 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.45 |
| [Theorem A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#thm-A) | – | 46 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.46 |
| [Theorem Y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#thm-Y) | – | 46 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.46 |
| [Corollary Y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#cor-Y) | – | 47 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.47 |
| [Theorem S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#thm-S) | – | 54 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.54 |
| [Corollary S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#cor-S) | – | 54 | (observed) | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1b-ps-gz) p.54 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 21](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#fig-21) | – (in the main) | 1 | – | – |
| [Fig. 22](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#fig-22) | – (in the main) | 9 | – | – |
| [Fig. 23](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#fig-23) | – (in the main) | 13 | – | – |
| [Fig. 24](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#fig-24) | – (in the main) | 16 | – | – |
| [Fig. 25](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#fig-25) | – (in the main) | 22 | – | – |
| [Fig. 26](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#fig-26) | – (in the main) | 39 | – | – |
| [Fig. 27](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#fig-27) | – (in the main) | 39 | – | – |
| [Fig. 28](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#fig-28) | – (in the main) | 51 | – | – |
| [Fig. 29](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#fig-29) | – (in the exercises) | 72 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#table-1) | – | 46 | – | – |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/#table-2) | – | 46 | – | – |

## Exercises

- **Count**: 264
- **Ranges**: 1-264
- **Recommended (Knuth's ▸ marks)**: 89
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [126](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-126) [HM42], [127](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-127) [46], [168](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-168) [HM40], [169](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-169) [M46], [179](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-179) [M47], [206](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-206) [M46], [251](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-251) [M46], [257](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-257) [40], [264](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-264) [M46]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/).

## Concepts

- **Defines**: [Algorithm B (Solutions of maximum weight)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4b/), [Algorithm C (Count solutions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4c/), [Algorithm J (Sifting a variable)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4j/), [Algorithm R (Reduction to a BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4r/), [Algorithm S (Breadth-first synthesis of BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4s/), [Algorithm U (Unique table lookup)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4u/), [BDD base (shared BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-base/), [Functional composition of BDDs (COMPOSE)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-functional-composition/), [Swapping adjacent levels of a BDD base (Rudell's swap in place)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-level-swap/), [Melding of BDDs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-melding/), [Profile and quasi-profile of a BDD](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-profile/), [Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-semiring-evaluation/), [Top-down BDD synthesis with memoization (AND(f, g) and its kin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-synthesis-recursion/), [Ternary BDD operations (MUX, ANDAND)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-ternary-operations/), [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binary-decision-diagram/), [Linear Boolean programming problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-programming-problem/), [Boolean quantifiers and the Boolean difference on BDDs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-quantification/), [Corollary S (graph connectedness functions are sweet)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-4s/), [Corollary Y (BDD base of all product bits)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-4y/), [Family algebra (join, meet, delta of set families)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/family-algebra/), [Hidden weighted bit function h_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hidden-weighted-bit-function/), [Master profile chart](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/master-profile-chart/), [Memo cache (computed table) for BDD operations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/memo-cache/), [Monotone-function function mu_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/monotone-function-function/), [2^m-way multiplexer M_m](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiplexer-function/), [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/prime-implicant/), [Quasi-BDD (QDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/quasi-bdd/), [Read-once function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/read-once-function/), [Reliability polynomial (multilinear representation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/reliability-polynomial/), [Sweet Boolean function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sweet-boolean-function/), [Theorem A (Amano-Maruoka upper bound for the middle bit)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4a/), [Theorem B (Bryant: hidden weighted bit needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4b/), [Theorem J- (jump-down can square a BDD base)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4j-minus/), [Theorem J+ (jump-up at most doubles a BDD base)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4j-plus/), [Theorem K (permutation-matrix function needs large BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4k/), [Theorem M (BDD size of a linear network of modules)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4m/), [Theorem S (characterisation of sweet functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4s/), [Theorem U (worst-case BDD size)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4u/), [Theorem W (optimal orderings of read-once functions keep subformulas contiguous)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4w/), [Theorem X (Woelfel: the middle bit of multiplication needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4x/), [Theorem Y (any product bit with one constant operand has small BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4y/), [Bead (of a truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/truth-table-bead/), [Unique table](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/unique-table/), [Zead](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/zead/), [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/zero-suppressed-decision-diagram/)
- **Uses**: [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/exact-cover-problem/), [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bitwise-boolean-operations/), [Sheep-and-goats operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sheep-and-goats-operation/), [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sideways-addition/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| section 6.3 | v3 [§6.3 Digital Searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/6.3/) |
| section 6.4 | v3 [§6.4 Hashing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/6.4/) |
| section 2.3.5 | v1 [§2.3.5 Lists and Garbage Collection](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.5/) |
| section 4.3.2 | v2 [§4.3.2 Modular Arithmetic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/4.3.2/) |
| section 5.3.4 | v3 [§5.3.4 Networks for Sorting](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.3.4/) |
| section 7 | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7/), v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7/), v4f2 [§7 Chapter 7 opening page (page 0)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7/), v4f3 [§7 Chapter 7 opening page (page 0)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7/), v4f4 [§7 Chapter 7 note (page 1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7/) |
| section 7.1.1 | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.1/), v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7.1.1/) |
| section 7.1.2 | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/), v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.2/), v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7.1.2/) |
| section 7.1.3 | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/), v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.3/), v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.3/) |
| section 7.2.1.6 | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/), v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.6/), v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/) |
| section 7.5.1 | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf14a/7.5.1/), pf7a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.5.1/), v4f7 [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.5.1/) |
| chapter 8 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5a/mpr/) | exercise 7.1.4-25 |
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5a/mpr/) | section 7.1.4 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/) | section 7.1.4 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) | exercise 7.1.4-209 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) | exercise 7.1.4-225 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) | section 7.1.4 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | algorithm 7.1.4R |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | exercise 7.1.4-215 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | exercise 7.1.4-234 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | exercise 7.1.4-236 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | exercise 7.1.4-241 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | exercise 7.1.4-55 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | section 7.1.4 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | exercise 7.1.4-226 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | section 7.1.4 |

## Errata

Errata to the printed [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/) whose locators fall in this section, as matched against this draft by an inventory investigation (12 of 13 exact). These are heads only (locator and date); the corrections themselves are in Knuth's errata file. Investigation evidence: [`research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv).

| Erratum | Printed head | Locator | In this draft | Page offset | Verdict |
|---|---|---|---|---|---|
| `err4f1.textxt:33` | 4f1.76 line 10 after {\eq(12)} (09.05.05) | equation 12 | – | 70 | exact |
| `err4f1.textxt:35` | 4f1.81 line 3 after {\eq(26)} (10.07.02) | equation 26 | – | 70 | exact |
| `err4f1.textxt:39` | 4f1.106 replacement for {\eq(99)} (09.12.27) | equation 99 | – | 70 | exact |
| `err4f1.textxt:45` | 4f1.113 line 11 after {\eq(107)} (09.08.05) | equation 107 | – | 70 | exact |
| `err4f1.textxt:53` | 4f1.129 line 1 of exercise 37 (09.12.24) | exercise 37 | [Exercise 37](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-37) | 70 | exact |
| `err4f1.textxt:54` | 4f1.129 line 1 of exercise 44 (10.09.13) | exercise 44 | [Exercise 44](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-44) | 70 | exact |
| `err4f1.textxt:55` | 4f1.134 line 1 of exercise 110 (10.02.14) | exercise 110 | [Exercise 110](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-110) | 70 | exact |
| `err4f1.textxt:56` | 4f1.134 line 1 of exercise 113 (09.10.28) | exercise 113 | [Exercise 113](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-113) | 70 | exact |
| `err4f1.textxt:57` | 4f1.137 line 2 of exercise 155 (09.12.01) | exercise 155 | [Exercise 155](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-155) | 70 | exact |
| `err4f1.textxt:58` | 4f1.137 line 5 of exercise 160 (10.01.30) | exercise 160 | [Exercise 160](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-160) | 70 | exact |
| `err4f1.textxt:60` | 4f1.146 line 1 of exercise 256 (09.03.06) | exercise 256 | [Exercise 256](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-256) | 70 | exact |
| `err4f1.textxt:61` | 4f1.146 line 1 of exercise 259 (09.05.17) | exercise 259 | [Exercise 259](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-259) | 70 | exact |
| `err4f1.textxt:62` | 4f1.148 new exercise (09.10.01) | exercise new | – | 70 | no-draft-item |

[pf1b contents](@works/pf1b/#contents)
