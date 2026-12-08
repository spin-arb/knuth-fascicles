# §7.1.4 Binary decision diagrams · v4f1

> Section 7.1.4, Binary decision diagrams, in Volume 4, Fascicle 1 (v4f1) of The Art of Computer Programming: 13 algorithms, 13 theorems, 9 figures, 2 tables, 265 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 1, §7.1.4, pp. 70-126. Inventory record v4f1:7.1.4: https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/

- **Record**: `v4f1:7.1.4` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f1/7.1.4.toml))
- **Pages**: pp. 70–126
- **Exercises**: pp. 127–148
- **Answers**: pp. 187–243
- **Edition**: v4f1 printed fascicle 2009 (err4f1 page keys; errata to 2010-11)
- **Incorporated into**: v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.1.4/) — provisional; section-number match and err4f1's note on Volume 4A
- **Drafted in**: pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f1.textxt](https://spin-arb.github.io/knuth-fascicles/sources/#src-err4f1-textxt); [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz); [`research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv); [`research/inventory/v4f1-printed-units/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/data/page-zones.tsv)

Printed counterpart of the draft pf1b:7.1.4. Every item is the draft item (field `draft`) at the draft page plus the zone offset; err4f1 heads name 30 of the draft items on exactly the predicted printed page (cited in their evidence). Divergences recorded by the errata: exercise 265 added on p.148 (err4f1.textxt:62); replacement text and exercises listed in inventory/errata/err4f1.textxt/. Exercise count is the draft's, matching every exercise and answer number the errata name; concepts are the draft's (defines/uses), not re-read in print. The printed text was not read.

Same section number in other works: pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.1.4/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 70 | Section heading 7.1.4 and opening epigraph  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.0 + zone offset 70 |
| 74 | BDD virtues  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.4 + zone offset 70 |
| 77 | Boolean programming and beyond  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.7 + zone offset 70 |
| 80 | ‡ A sweeping generalization  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.10 + zone offset 70 |
| 81 | Friendly functions  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.11 + zone offset 70 |
| 83 | Shared BDDs  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.13 + zone offset 70 |
| 84 | Operations on BDDs  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.14 + zone offset 70 |
| 86 | Synthesis of BDDs  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.16 + zone offset 70 |
| 92 | Synthesis in a BDD base  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.22 + zone offset 70 |
| 97 | ‡ Ternary operations  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.27 + zone offset 70 |
| 98 | ‡ Quantifiers  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.28 + zone offset 70 |
| 100 | ‡ Functional composition  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.30 + zone offset 70 |
| 101 | Nasty functions  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.31 + zone offset 70 |
| 107 | ‡ Optimizing the order  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.37 + zone offset 70 |
| 108 | ‡ Local reordering  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.38 + zone offset 70 |
| 111 | ‡ Dynamic reordering  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.41 + zone offset 70 |
| 114 | ‡ Read-once functions  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.44 + zone offset 70 |
| 115 | ‡ Multiplication  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.45 + zone offset 70 |
| 117 | Zero-suppressed BDDs: A combinatorial alternative  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.47 + zone offset 70 |
| 120 | ZDDs as dictionaries  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.50 + zone offset 70 |
| 121 | ZDDs to represent simple paths  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.51 + zone offset 70 |
| 123 | ‡ ZDDs and prime implicants  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.53 + zone offset 70 |
| 125 | A brief history  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.55 + zone offset 70 |
| 126 | Caveat  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.56 + zone offset 70 |
| 127 | Exercises  | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.57 + zone offset 70 |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-C) | Count solutions | 75 | C1, C2 | (provisional) | pf1b:7.1.4:alg-C [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.5 + zone offset 70 |
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-B) | Solutions of maximum weight | 77 | B1–B4 (4 steps) | (provisional) | pf1b:7.1.4:alg-B [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.7 + zone offset 70 |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-R) | Reduction to a BDD | 84–85 | R1–R9 (9 steps) | (provisional) | pf1b:7.1.4:alg-R [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.14-15 + zone offset 70 |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-S) | Breadth-first synthesis of BDDs | 90–91 | S1–S12 (12 steps) | (provisional) | pf1b:7.1.4:alg-S [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.20-21 + zone offset 70 |
| [Algorithm U](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-U) | Unique table lookup | 95 | U1–U3 (3 steps) | (provisional) | pf1b:7.1.4:alg-U [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.25 + zone offset 70 |
| [Algorithm J](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-J) | Sifting a variable | 111–112 | J1–J7 (7 steps) | (provisional) | pf1b:7.1.4:alg-J [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.41-42 + zone offset 70 |
| [Algorithm I](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-I) | – (in the answers) | 188 | I1–I4 (4 steps) | (provisional) | pf1b:7.1.4:alg-I [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.80 + zone offset 108 |
| [Algorithm A](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-A) | – (in the answers) | 190 | A1–A4 (4 steps) | (provisional) | pf1b:7.1.4:alg-A [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.82 + zone offset 108 |
| [Algorithm K](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-K) | – (in the answers) | 191 | K1–K3 (3 steps) | (provisional) | pf1b:7.1.4:alg-K [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.83 + zone offset 108 |
| [Algorithm N](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-N) | – (in the answers) | 202 | N1–N5 (5 steps) | (provisional) | pf1b:7.1.4:alg-N [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.94 + zone offset 108 |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-H) | – (in the answers) | 205 | H1–H7 (7 steps) | (provisional) | pf1b:7.1.4:alg-H [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.97 + zone offset 108; err4f1.textxt:96 p.205 |
| [Algorithm E](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-E) | – (in the answers) | 211 | E1–E3 (3 steps) | (provisional) | pf1b:7.1.4:alg-E [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.103 + zone offset 108 |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#alg-T) | – (in the answers) | 213 | T1–T5 (5 steps) | (provisional) | pf1b:7.1.4:alg-T [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.105 + zone offset 108 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem M](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#thm-M) | – | 82 | (provisional) | pf1b:7.1.4:thm-M [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.12 + zone offset 70 |
| [Theorem U](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#thm-U) | – | 102 | (provisional) | pf1b:7.1.4:thm-U [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.32 + zone offset 70 |
| [Theorem B](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#thm-B) | – | 105 | (provisional) | pf1b:7.1.4:thm-B [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.35 + zone offset 70 |
| [Theorem K](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#thm-K) | – | 106 | (provisional) | pf1b:7.1.4:thm-K [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.36 + zone offset 70 |
| [Theorem J-plus](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#thm-J-plus) | Theorem J+ | 110 | (provisional) | pf1b:7.1.4:thm-J-plus [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.40 + zone offset 70 |
| [Theorem J-minus](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#thm-J-minus) | Theorem J- | 110 | (provisional) | pf1b:7.1.4:thm-J-minus [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.40 + zone offset 70 |
| [Theorem W](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#thm-W) | – | 114 | (provisional) | pf1b:7.1.4:thm-W [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.44 + zone offset 70 |
| [Theorem X](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#thm-X) | – | 115 | (provisional) | pf1b:7.1.4:thm-X [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.45 + zone offset 70 |
| [Theorem A](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#thm-A) | – | 116 | (provisional) | pf1b:7.1.4:thm-A [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.46 + zone offset 70 |
| [Theorem Y](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#thm-Y) | – | 116 | (provisional) | pf1b:7.1.4:thm-Y [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.46 + zone offset 70 |
| [Corollary Y](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#cor-Y) | – | 117 | (provisional) | pf1b:7.1.4:cor-Y [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.47 + zone offset 70 |
| [Theorem S](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#thm-S) | – | 124 | (provisional) | pf1b:7.1.4:thm-S [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.54 + zone offset 70 |
| [Corollary S](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#cor-S) | – | 124 | (provisional) | pf1b:7.1.4:cor-S [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.54 + zone offset 70 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 21](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#fig-21) | – | 71 | (provisional) | pf1b:7.1.4:fig-21 [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.1 + zone offset 70 |
| [Fig. 22](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#fig-22) | – | 79 | (provisional) | pf1b:7.1.4:fig-22 [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.9 + zone offset 70 |
| [Fig. 23](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#fig-23) | – | 83 | (provisional) | pf1b:7.1.4:fig-23 [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.13 + zone offset 70 |
| [Fig. 24](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#fig-24) | – | 86 | (provisional) | pf1b:7.1.4:fig-24 [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.16 + zone offset 70 |
| [Fig. 25](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#fig-25) | – | 92 | (provisional) | pf1b:7.1.4:fig-25 [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.22 + zone offset 70 |
| [Fig. 26](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#fig-26) | – | 109 | (provisional) | pf1b:7.1.4:fig-26 [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.39 + zone offset 70 |
| [Fig. 27](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#fig-27) | – | 109 | (provisional) | pf1b:7.1.4:fig-27 [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.39 + zone offset 70 |
| [Fig. 28](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#fig-28) | – | 121 | (provisional) | pf1b:7.1.4:fig-28 [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.51 + zone offset 70 |
| [Fig. 29](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#fig-29) | – (in the exercises) | 142 | (provisional) | pf1b:7.1.4:fig-29 [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.72 + zone offset 70 |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#table-1) | – | 116 | (provisional) | pf1b:7.1.4:table-1 [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.46 + zone offset 70 |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/#table-2) | – | 116 | (provisional) | pf1b:7.1.4:table-2 [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.46 + zone offset 70 |

## Exercises

- **Count**: 264
- **Ranges**: 1-264

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/exercises/).

## Concepts

- **Defines**: [Algorithm B (Solutions of maximum weight)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-4b/), [Algorithm C (Count solutions)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-4c/), [Algorithm J (Sifting a variable)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-4j/), [Algorithm R (Reduction to a BDD)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-4r/), [Algorithm S (Breadth-first synthesis of BDDs)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-4s/), [Algorithm U (Unique table lookup)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-4u/), [BDD base (shared BDD)](https://spin-arb.github.io/knuth-fascicles/concepts/bdd-base/), [Functional composition of BDDs (COMPOSE)](https://spin-arb.github.io/knuth-fascicles/concepts/bdd-functional-composition/), [Swapping adjacent levels of a BDD base (Rudell's swap in place)](https://spin-arb.github.io/knuth-fascicles/concepts/bdd-level-swap/), [Melding of BDDs](https://spin-arb.github.io/knuth-fascicles/concepts/bdd-melding/), [Profile and quasi-profile of a BDD](https://spin-arb.github.io/knuth-fascicles/concepts/bdd-profile/), [Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)](https://spin-arb.github.io/knuth-fascicles/concepts/bdd-semiring-evaluation/), [Top-down BDD synthesis with memoization (AND(f, g) and its kin)](https://spin-arb.github.io/knuth-fascicles/concepts/bdd-synthesis-recursion/), [Ternary BDD operations (MUX, ANDAND)](https://spin-arb.github.io/knuth-fascicles/concepts/bdd-ternary-operations/), [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/concepts/binary-decision-diagram/), [Linear Boolean programming problem](https://spin-arb.github.io/knuth-fascicles/concepts/boolean-programming-problem/), [Boolean quantifiers and the Boolean difference on BDDs](https://spin-arb.github.io/knuth-fascicles/concepts/boolean-quantification/), [Corollary S (graph connectedness functions are sweet)](https://spin-arb.github.io/knuth-fascicles/concepts/corollary-7-1-4s/), [Corollary Y (BDD base of all product bits)](https://spin-arb.github.io/knuth-fascicles/concepts/corollary-7-1-4y/), [Family algebra (join, meet, delta of set families)](https://spin-arb.github.io/knuth-fascicles/concepts/family-algebra/), [Hidden weighted bit function h_n](https://spin-arb.github.io/knuth-fascicles/concepts/hidden-weighted-bit-function/), [Master profile chart](https://spin-arb.github.io/knuth-fascicles/concepts/master-profile-chart/), [Memo cache (computed table) for BDD operations](https://spin-arb.github.io/knuth-fascicles/concepts/memo-cache/), [Monotone-function function mu_n](https://spin-arb.github.io/knuth-fascicles/concepts/monotone-function-function/), [2^m-way multiplexer M_m](https://spin-arb.github.io/knuth-fascicles/concepts/multiplexer-function/), [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/concepts/prime-implicant/), [Quasi-BDD (QDD)](https://spin-arb.github.io/knuth-fascicles/concepts/quasi-bdd/), [Read-once function](https://spin-arb.github.io/knuth-fascicles/concepts/read-once-function/), [Reliability polynomial (multilinear representation)](https://spin-arb.github.io/knuth-fascicles/concepts/reliability-polynomial/), [Sweet Boolean function](https://spin-arb.github.io/knuth-fascicles/concepts/sweet-boolean-function/), [Theorem A (Amano-Maruoka upper bound for the middle bit)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4a/), [Theorem B (Bryant: hidden weighted bit needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4b/), [Theorem J- (jump-down can square a BDD base)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4j-minus/), [Theorem J+ (jump-up at most doubles a BDD base)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4j-plus/), [Theorem K (permutation-matrix function needs large BDDs)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4k/), [Theorem M (BDD size of a linear network of modules)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4m/), [Theorem S (characterisation of sweet functions)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4s/), [Theorem U (worst-case BDD size)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4u/), [Theorem W (optimal orderings of read-once functions keep subformulas contiguous)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4w/), [Theorem X (Woelfel: the middle bit of multiplication needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4x/), [Theorem Y (any product bit with one constant operand has small BDDs)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4y/), [Bead (of a truth table)](https://spin-arb.github.io/knuth-fascicles/concepts/truth-table-bead/), [Unique table](https://spin-arb.github.io/knuth-fascicles/concepts/unique-table/), [Zead](https://spin-arb.github.io/knuth-fascicles/concepts/zead/), [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/concepts/zero-suppressed-decision-diagram/)
- **Uses**: [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/concepts/exact-cover-problem/), [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/concepts/bitwise-boolean-operations/), [Sheep-and-goats operation](https://spin-arb.github.io/knuth-fascicles/concepts/sheep-and-goats-operation/), [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/concepts/sideways-addition/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| pf1b:7.1.4 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/works/pf5a/mpr/) | exercise 7.1.4-25 |
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/works/pf5a/mpr/) | section 7.1.4 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/) | section 7.1.4 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/) | exercise 7.1.4-209 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/) | exercise 7.1.4-225 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/) | section 7.1.4 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | algorithm 7.1.4R |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | exercise 7.1.4-215 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | exercise 7.1.4-234 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | exercise 7.1.4-236 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | exercise 7.1.4-241 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | exercise 7.1.4-55 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | section 7.1.4 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/works/pf8a/7.2.2.4/) | exercise 7.1.4-226 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/works/pf8a/7.2.2.4/) | section 7.1.4 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f1.textxt:90`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-90) 4f1.188 line 1 of answer 11 (10.02.14) | bug | 2010-02-14 | v4f1:7.1.4:ans-11 | math | Replaces 'all paths' by the number of settings of the remaining variables that lead to the sink. | (observed) |
| [`err4f1.textxt:91`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-91) 4f1.192 lines 3 and $-2$ of answer 44 (10.09.13) | improvement | 2010-09-13 | v4f1:7.1.4:ans-44 | notation | Writes the symmetric function S_n in the new typeface in two places. | (observed) |
| [`err4f1.textxt:92`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-92) 4f1.197 line $-5$ (09.10.14) | bug | 2009-10-14 | v4f1:p197:l-5 | typo | Corrects 'properly' to 'property'. | (observed) |
| [`err4f1.textxt:93`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-93) 4f1.200 line 1 of answer 87 (10.10.04) | improvement | 2010-10-04 | v4f1:7.1.4:ans-87 | wording | Makes explicit that the sorted objects are the given pointer values f, g, h. | (observed) |
| [`err4f1.textxt:94`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-94) 4f1.204 in answer 115 (10.04.04) | bug | 2010-04-04 | v4f1:7.1.4:ans-115 | math | Reverses a correspondence between branches and subtables and changes q_k to q'_k, matching the repaired z-profile inequalities. | (observed) |
| [`err4f1.textxt:95`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-95) 4f1.205 line 6 (10.01.24) | bug | 2010-01-24 | v4f1:p205:l6 | bibliography | Reorders a journal title (Design Automation Conf.). | (observed) |
| [`err4f1.textxt:96`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-96) 4f1.205 step H2 in answer 124 (10.04.20) | bug | 2010-04-20 | v4f1:7.1.4:ans-124 | notation | Uses an assignment arrow in step H2. | (observed) |
| [`err4f1.textxt:97`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-97) 4f1.212 lines 9--10 (10.01.24) | bug | 2010-01-24 | v4f1:p212:l9 | bibliography | Reorders a journal title (Design Automation Conf.). | (observed) |
| [`err4f1.textxt:98`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-98) 4f1.212 line 12 of answer 142 (10.01.24) | improvement | 2010-01-24 | v4f1:7.1.4:ans-142 | notation | Adds spacing in a pair of set-membership conditions. | (observed) |
| [`err4f1.textxt:99`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-99) 4f1.213 line $-3$ (10.01.30) | bug | 2010-01-30 | v4f1:p213:l-3 | typo | Adjusts spacing in an enumeration of 1, 2, ..., n. | (observed) |
| [`err4f1.textxt:100`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-100) 4f1.214 in answer 152 (10.09.29) | amendment | 2010-09-29 | v4f1:7.1.4:ans-152 | new-text | Adds results on sifting for the hundred-variable case (node counts before and after) and a record ordering found by F. Stappers in 2010. | (observed) |
| [`err4f1.textxt:101`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-101) 4f1.215 line 1 (09.09.10) | bug | 2009-09-10 | v4f1:p215:l1 | wording | Adds 'of' in 'variables of h_100'. | (observed) |
| [`err4f1.textxt:102`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-102) 4f1.216 replacement for last two lines of answer 160 (10.11.18) | amendment | 2010-11-18 | v4f1:7.1.4:ans-160 | figure | Replaces the last two lines with a statement and ten small figures giving an example with a 9-by-10 predecessor. | (observed) |
| [`err4f1.textxt:103`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-103) 4f1.218 reference for line $-4$ of answer 168 (10.04.06) | amendment | 2010-04-06 | v4f1:7.1.4:ans-168 | bibliography | Adds a reference to G. Bennett (AMM 2010). | (observed) |
| [`err4f1.textxt:104`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-104) 4f1.220 line 5 (10.11.29) | improvement | 2010-11-29 | v4f1:p220:l5 | notation | Rewrites an iterated-function expression in the list of q values. | (observed) |
| [`err4f1.textxt:105`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-105) 4f1.222 line 3 of answer 176{(c)} (10.01.30) | improvement | 2010-01-30 | v4f1:7.1.4:ans-176 | typo | Fixes an exponent's typesetting (twice). | (observed) |
| [`err4f1.textxt:106`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-106) 4f1.222 line $-2$ of answer 176 (10.06.16) | bug | 2010-06-16 | v4f1:7.1.4:ans-176 | notation | Corrects a subscript of the same function family (Z_{n,y} becomes Z_{n,a}). | (observed) |
| [`err4f1.textxt:107`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-107) 4f1.222 new sentence for end of answer 177 (10.11.11) | amendment | 2010-11-11 | v4f1:7.1.4:ans-177 | history | Adds M. Sauerhoff's 2010 exponential lower bound for the ordering. | (observed) |
| [`err4f1.textxt:108`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-108) 4f1.224 line 3 of answer 191 (10.02.11) | bug | 2010-02-11 | v4f1:7.1.4:ans-191 | math | Supplies two omitted terms in a quoted sequence (42 and 10650056950806). | (observed) |
| [`err4f1.textxt:111`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-111) 4f1.236 line 1 of answer 240 (09.12.01) | amendment | 2009-12-01 | v4f1:7.1.4:ans-240 | cross-ref | Equation cross-reference moves from (67) to (68). | (observed) |
| [`err4f1.textxt:112`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-112) 4f1.236 line 7 of answer 240 (10.02.07) | bug | 2010-02-07 | v4f1:7.1.4:ans-240 | notation | Changes a big-vee to big-cup in a formula. | (observed) |
| [`err4f1.textxt:113`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-113) 4f1.237 line 1 of answer 241 (09.03.05) | bug | 2009-03-05 | v4f1:7.1.4:ans-241 | typo | Adds a missing 'be' in 'Let g be the'. | (observed) |
| [`err4f1.textxt:114`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-114) 4f1.238 line $-3$ of answer 241 (09.03.05) | bug | 2009-03-05 | v4f1:7.1.4:ans-241 | bibliography | Corrects a page range (295-200 becomes 295-300). | (observed) |
| [`err4f1.textxt:115`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-115) 4f1.238 line $-6$ of answer 242 (09.05.17) | bug | 2009-05-17 | v4f1:7.1.4:ans-242 | math | Changes a count from 51 to 57. | (observed) |
| [`err4f1.textxt:116`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-116) 4f1.240 line $-1$ of answer 255 (10.02.07) | bug | 2010-02-07 | v4f1:7.1.4:ans-255 | bibliography | Corrects the page range of the Minato-Arimura workshop citation (3-10 becomes 4-11). | (observed) |
| [`err4f1.textxt:117`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-117) 4f1.241 line 7 of answer 260 (09.06.10) | amendment | 2009-06-10 | v4f1:7.1.4:ans-260 | math | Widens a range of n from n>=5 to n>=2. | (observed) |
| [`err4f1.textxt:118`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-118) 4f1.241 line 12 of answer 260 (09.06.10) | bug | 2009-06-10 | v4f1:7.1.4:ans-260 | math | Corrects a value (n=10 becomes n=100). | (observed) |
| [`err4f1.textxt:119`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-119) 4f1.243 line 6 (09.12.24) | bug | 2009-12-24 | v4f1:p243:l6 | bibliography | Corrects an end page (2042-2047 becomes 2042-2048) in a 1996 IEEE Transactions IT citation at the end of answer 264; page 243 also holds displaced material, so the line is provisional. | (provisional) |
| [`err4f1.textxt:120`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-120) 4f1.243 new answer (09.10.01) | amendment | 2009-10-01 | v4f1:7.1.4:ans-265 | answer | Adds the answer to new exercise 265: counts c_j bottom-up as in Algorithm C, then a top-down selection of the m-th solution. | (observed) |
| [`err4f1.textxt:32`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-32) 4f1.74 line 21 (10.10.18) | improvement | 2010-10-18 | v4f1:p74:l21 | wording | Replaces 'list all solutions' by 'generate all solutions'. | (observed) |
| [`err4f1.textxt:33`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-33) 4f1.76 line 10 after {\eq(12)} (09.05.05) | bug | 2009-05-05 | v4f1:7.1.4:eq-12 | math | Redefines the count c_k used by the solution-counting algorithm: not a number of paths but the number of ways to assign the remaining variables leading from node k to the true sink. | (observed) |
| [`err4f1.textxt:34`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-34) 4f1.80 line 4 (09.10.13) | bug | 2009-10-13 | v4f1:p80:l4 | wording | Renames 'connectivity function' to 'connectedness function'. | (observed) |
| [`err4f1.textxt:35`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-35) 4f1.81 line 3 after {\eq(26)} (10.07.02) | amendment | 2010-07-02 | v4f1:7.1.4:eq-26 | math | Replaces a binomial coefficient after (26): C(n+2,2) becomes C(n+1,2)+2. | (observed) |
| [`err4f1.textxt:36`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-36) 4f1.99 beginning at line 21 (09.12.01) | amendment | 2009-12-01 | v4f1:7.1.4:eq-67 | new-text | Supplants the old text from (67) to the top of page 100 by simpler copy: defines IND and KER, the adjacency of kernels through a count of changed entries, isolated kernels via quantification, and sizes for the 49-state map example. | (observed) |
| [`err4f1.textxt:37`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-37) 4f1.100 bottom line (09.12.01) | amendment | 2009-12-01 | v4f1:p100:l-1 | math | Consequence of the rewrite on page 99: the helper function a(x XOR y) is replaced by the indicator that x XOR y has exactly two 1s. | (observed) |
| [`err4f1.textxt:38`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-38) 4f1.106 line $-13$ (09.12.27) | bug | 2009-12-27 | v4f1:p106:l-13 | math | Corrects the function named in a proof step for Theorem K: the condition concerns the permutation-function P_m^pi rather than a generic f. | (observed) |
| [`err4f1.textxt:39`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-39) 4f1.106 replacement for {\eq(99)} (09.12.27) | bug | 2009-12-27 | v4f1:7.1.4:eq-99 | math | Rewrites (99) as equality of two pairs of index sets. | (observed) |
| [`err4f1.textxt:40`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-40) 4f1.108 line $-6$ (10.08.22) | amendment | 2010-08-22 | v4f1:p108:l-6 | wording | Says transmogrified nodes are turned into (circled) 2-nodes. | (observed) |
| [`err4f1.textxt:41`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-41) 4f1.108 line $-2$ (10.08.22) | amendment | 2010-08-22 | v4f1:p108:l-2 | wording | Makes the position of a node precise ('above t_2 at the right'). | (observed) |
| [`err4f1.textxt:42`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-42) 4f1.110 line 19 (10.05.31) | improvement | 2010-05-31 | v4f1:p110:l19 | wording | Clarifies 'new size' as 'new size of those levels'. | (observed) |
| [`err4f1.textxt:43`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-43) 4f1.110 line $-14$ (10.05.31) | improvement | 2010-05-31 | v4f1:p110:l-14 | wording | Rephrases the claim that each bead of level j-1 of f spawns at most two half-size beads. | (observed) |
| [`err4f1.textxt:44`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-44) 4f1.112 line 8 (10.06.31) | bug | 2010-06-31 | v4f1:p112:l8 | math | Corrects which index a variable has after the move: the original x_k is currently x_{j-1} or x_j. | (observed) |
| [`err4f1.textxt:45`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-45) 4f1.113 line 11 after {\eq(107)} (09.08.05) | bug | 2009-08-05 | v4f1:p113:l11 | typo | Adds the missing 'has' in 'has been entirely computed'. | (observed) |
| [`err4f1.textxt:46`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-46) 4f1.115 line $-9$ (10.06.16) | bug | 2010-06-16 | v4f1:p115:l-9 | math | Corrects a subscript of a function family (Z_{n,y} becomes Z_{n,a}). | (observed) |
| [`err4f1.textxt:47`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-47) 4f1.118 replacement for lines $-11$ through $-6$ (10.04.04) | bug | 2010-04-04 | v4f1:7.1.4:eq-123 | math | Replaces (123)-(125) and adds (126): redefines the z-profile inequalities with q' counting only nonzero subtables, giving mutual bounds between BDD and ZDD sizes. | (observed) |
| [`err4f1.textxt:48`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-48) 4f1.121 line 26 (10.08.22) | bug | 2010-08-22 | v4f1:p121:l26 | typo | Removes a stray period after the reference to (131). | (observed) |
| [`err4f1.textxt:49`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-49) 4f1.124 line 12 (10.09.13) | improvement | 2010-09-13 | v4f1:p124:l12 | wording | Names the function f in the definition of a sweet function. | (observed) |
| [`err4f1.textxt:50`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-50) 4f1.126 line 8 (09.10.14) | bug | 2009-10-14 | v4f1:p126:l8 | bibliography | Corrects a citation page range (5-44 becomes 5-36). | (observed) |
| [`err4f1.textxt:51`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-51) 4f1.126 line 20 (09.08.14) | bug | 2009-08-14 | v4f1:p126:l20 | wording | Rewords a condition on weights from 'w_i >= 0' to 'weights are nonnegative'. | (observed) |
| [`err4f1.textxt:52`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-52) 4f1.126 line 23 (09.10.14) | bug | 2009-10-14 | v4f1:p126:l23 | bibliography | Corrects a citation year (1999 becomes 1997). | (observed) |
| [`err4f1.textxt:53`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-53) 4f1.129 line 1 of exercise 37 (09.12.24) | amendment | 2009-12-24 | v4f1:7.1.4:ex-37 | history | Dates the Vuillemin credit in exercise 37 (1976). | (observed) |
| [`err4f1.textxt:54`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-54) 4f1.129 line 1 of exercise 44 (10.09.13) | improvement | 2010-09-13 | v4f1:7.1.4:ex-44 | notation | Writes the symmetric function S_n in a different typeface (Sigma-italic). | (observed) |
| [`err4f1.textxt:55`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-55) 4f1.134 line 1 of exercise 110 (10.02.14) | bug | 2010-02-14 | v4f1:7.1.4:ex-110 | math | States the worst-case property as B(f_n) = U_n instead of f_n = U_n. | (observed) |
| [`err4f1.textxt:56`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-56) 4f1.134 line 1 of exercise 113 (09.10.28) | amendment | 2009-10-28 | v4f1:7.1.4:ex-113 | wording | Specifies that the variant diagram has two sink nodes. | (observed) |
| [`err4f1.textxt:57`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-57) 4f1.137 line 2 of exercise 155 (09.12.01) | amendment | 2009-12-01 | v4f1:7.1.4:ex-155 | cross-ref | Cross-reference updated from (67) to (68), following the renumbering of the page-99 rewrite. | (observed) |
| [`err4f1.textxt:58`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-58) 4f1.137 line 5 of exercise 160 (10.01.30) | amendment | 2010-01-30 | v4f1:7.1.4:ex-160 | notation | Makes L_ij a function of X (L_ij(X) = 0). | (observed) |
| [`err4f1.textxt:59`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-59) 4f1.138 replacement for pattern {(4)} in line 2 (10.11.18) | amendment | 2010-11-18 | v4f1:p138:l2 | figure | Replaces the pattern labelled (4) in an exercise by a new picture. | (observed) |
| [`err4f1.textxt:60`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-60) 4f1.146 line 1 of exercise 256 (09.03.06) | bug | 2009-03-06 | v4f1:7.1.4:ex-256 | typo | Adds the missing article ('as a family of'). | (observed) |
| [`err4f1.textxt:61`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-61) 4f1.146 line 1 of exercise 259 (09.05.17) | bug | 2009-05-17 | v4f1:7.1.4:ex-259 | typo | Removes a doubled 'can be'. | (observed) |
| [`err4f1.textxt:62`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-62) 4f1.148 new exercise (09.10.01) | amendment | 2009-10-01 | v4f1:7.1.4:ex-265 | new-exercise | Adds exercise 265: from a BDD for f, find the m-th smallest solution of f(x)=1 in lexicographic order in O(nB(f)+n^2) steps. | (observed) |

← [§7.1.3 Bitwise tricks and techniques](@works/v4f1/7.1.3/) · [v4f1 contents](@works/v4f1/#contents)
