# §7.1.1 Boolean basics · pf0b

> Section 7.1.1, Boolean basics, in Pre-fascicle 0b (pf0b) of The Art of Computer Programming: 7 algorithms, 13 theorems, 3 figures, 5 tables, 133 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 0b (draft), §7.1.1, pp. 1-33. Inventory record pf0b:7.1.1: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/

- **Record**: `pf0b:7.1.1` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0b/7.1.1.toml))
- **Pages**: pp. 1–33 (draft pagination)
- **Exercises**: pp. 33–50 (draft pagination)
- **Answers**: pp. 51–77 (draft pagination)
- **Edition**: pf0b pre-fascicle 0b, zeroth printing (revision 14), 30 January 2008 (copyright page); preface dated 05 September 2005
- **Parent**: `pf0b:7.1` (no unit record yet)
- **Incorporated into**: `v4a:7.1.1` (no unit record yet); same section number recorded in [v4f0 §7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f0/7.1.1/) — provisional; basis: title page 'A draft of Section 7.1.1: Boolean basics' and section-number match; p.30 cites Table 2 as 'on page 71' while this draft prints it on p.25; Volume 4A pagination not established
- **Standing**: (observed)
- **Evidence**: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz); [`research/inventory/pf0b-boolean-basics/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/LOG.md)

Pre-fascicle 0b (2008 draft) of Section 7.1.1, with the opening of Section 7.1 on p.1: the sixteen binary operations and their history, basic identities, the multilinear (Zhegalkin) representation and Boole's law of development, full and general DNF/CNF, implicants and prime implicants as maximal subcubes, satisfiability and 3SAT, Horn clauses (Theorem H, Algorithm C) and Krom clauses (2SAT, Theorem K), the median operation, monotone self-dual functions (Theorem P), median algebras and median graphs (Lemma M, Theorems G and C, Algorithm H), median sets and 2CNF (Theorem S), comparator-inverter networks and retracts (Theorem F), threshold functions and Chow parameters (Theorem T), symmetric functions, canalizing functions, and counts of functions of each kind (Tables 3-5). Seven algorithms in all: C and H in the text, X and E in exercise statements, B, P and K in answers. Equation (95) is the list of the 14 classes of three-variable functions.

Same section number in other works: v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f0/7.1.1/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 1 | 7.1. Zeros and ones (opening of Section 7.1, with its epigraphs) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.1 |
| 1 | 7.1.1. Boolean basics (section heading)  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.1 |
| 4 | Basic identities  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.4 (bold run-in heading) |
| 5 | Functions of n variables  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.5 (bold run-in heading) |
| 9 | Satisfiability  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.9 (bold run-in heading) |
| 11 | Simple special cases  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.11 (bold run-in heading) |
| 16 | Medians  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.16 (bold run-in heading) |
| 18 | ‡ Median algebras and median graphs  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.18 (bold run-in heading) |
| 21 | ‡ Median labels  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.21 (bold run-in heading) |
| 26 | ‡ Median sets  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.26 (bold run-in heading) |
| 29 | Threshold functions  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.29 (bold run-in heading) |
| 31 | Symmetric Boolean functions  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.31 (bold run-in heading) |
| 32 | Canalizing functions  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.32 (bold run-in heading) |
| 32 | Quantitative considerations  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.32 (bold run-in heading) |
| 33 | Exercises  | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.33 |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#alg-C) | Core computation for definite Horn clauses | 13–14 | C1–C6 (6 steps) | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.13-14 |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#alg-H) | Median labels | 23–24 | H1, H2, H3; Subroutine I (Process descendants of r): I1-I10 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.23-24 |
| [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#alg-X) | – (in the exercises; untitled algorithm X(F, G) in the statement of exercise 27: decides whether a monotone CNF and a monotone DNF define the same function, returning a distinguishing vector otherwise) | 36 | X1–X3 (3 steps) | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.36 (exercise 27) |
| [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#alg-E) | Find maximal subcubes (in the exercises; titled algorithm in the statement of exercise 31: maximal subcubes of a union of subcubes by consensus, without listing the points) | 37 | E1–E4 (4 steps) | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.37 (exercise 31) |
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#alg-B) | – (in the answers; untitled, stated in the answer to exercise 29) | 55 | B1–B7 (7 steps) | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.55 (answer 29) |
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#alg-P) | – (in the answers; untitled, stated in the answer to exercise 30: all prime implicants from the list of true points, by subcube buddy scans) | 55 | P1–P3 (3 steps) | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.55 (answer 30) |
| [Algorithm K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#alg-K) | – (in the answers; untitled, stated in the answer to exercise 104: visits the prime implicants (exponent vectors) of a positive threshold function by backtracking) | 69 | K1–K6 (6 steps) | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.69 (answer 104) |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#thm-Q) | – | 9 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.9 |
| [Corollary Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#cor-Q) | – | 9 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.9 |
| [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#thm-H) | – | 11 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.11 |
| [Theorem K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#thm-K) | – | 16 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.16 |
| [Theorem P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#thm-P) | – | 17 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.17 |
| [Lemma M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#lemma-M) | – | 19 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.19 |
| [Theorem G](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#thm-G) | – | 20 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.20 |
| [Theorem C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#thm-C) | – | 22 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.22 |
| [Corollary C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#cor-C) | – | 23 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.23 |
| [Theorem S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#thm-S) | – | 26 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.26 |
| [Theorem F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#thm-F) | – | 27 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.27 |
| [Corollary F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#cor-F) | – | 28 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.28 |
| [Theorem T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#thm-T) | – | 31 | (observed) | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0b-ps-gz) p.31 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#fig-6) | – (in the main) | 15 | – | – |
| [Fig. 7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#fig-7) | – (in the main) | 20 | – | – |
| [Fig. 8](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#fig-8) | – (in the exercises) | 47 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#table-1) | – (the sixteen logical operations on two variables) | 3 | – | – |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#table-2) | – (labels for the free median algebra on four generators) | 25 | – | – |
| [Table 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#table-3) | – (Boolean functions of n variables) | 33 | – | – |
| [Table 4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#table-4) | – (distinct under permutation of variables) | 33 | – | – |
| [Table 5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/#table-5) | – (distinct under complementation/permutation) | 33 | – | – |

## Exercises

- **Count**: 133
- **Ranges**: 1-133
- **Recommended (Knuth's ▸ marks)**: 39
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [68](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/exercises/#ex-68) [46], [91](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/exercises/#ex-91) [46], [92](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/exercises/#ex-92) [46], [119](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/exercises/#ex-119) [M48], [123](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/exercises/#ex-123) [46]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/exercises/).

## Concepts

- **Defines**: [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/boolean-normal-forms/), [Multilinear representation (Zhegalkin polynomial)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/multilinear-representation/), [Subcubes of the n-cube (wildcard strings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/subcube/), [Horn clauses and Horn functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/horn-function/), [Krom clauses and Krom functions (2CNF)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/krom-function/), [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/median-algebra/), [Median graphs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/median-graph/), [Self-dual Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/self-dual-boolean-function/), [Threshold functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/threshold-function/), [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/symmetric-boolean-function/), [Counting Boolean functions by class (Tables 3-5)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/boolean-function-classification/), [Algorithm C (Core computation for definite Horn clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/algorithm-7-1-1c/), [Algorithm H (Median labels)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/algorithm-7-1-1h/), [Algorithm E (Find maximal subcubes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/algorithm-7-1-1e/), [Theorem Q (shortest DNF of a monotone function)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/theorem-7-1-1q/), [Corollary Q (recognising a monotone prime form)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/corollary-7-1-1q/), [Theorem H (Horn functions are the AND-closed functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/theorem-7-1-1h/), [Theorem K (2SAT via strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/theorem-7-1-1k/), [Theorem P (Post: monotone self-dual functions are median compositions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/theorem-7-1-1p/), [Lemma M (intervals of a median algebra)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/lemma-7-1-1m/), [Theorem G (median algebras are connected median graphs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/theorem-7-1-1g/), [Theorem C (convex hulls in a median graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/theorem-7-1-1c/), [Corollary C (convex hulls from labels)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/corollary-7-1-1c/), [Theorem S (Schaefer: 2CNF functions are median-closed)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/theorem-7-1-1s/), [Theorem F (median labels are retracts by comparator-inverter networks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/theorem-7-1-1f/), [Corollary F (comparators suffice for AND/OR-closed labels)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/corollary-7-1-1f/), [Theorem T (Chow: threshold functions are determined by N and Sigma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/theorem-7-1-1t/), [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/prime-implicant/), [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/monotone-boolean-function/), [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/two-sat/), [Implication digraph of 2SAT clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/implication-digraph/)
- **Uses**: [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/satisfiability-problem/), [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/strong-component/), [Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/union-find/), [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/bitwise-boolean-operations/), [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/concepts/sideways-addition/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| section 1.2.3 | v1 [§1.2.3 Sums and Products](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v1/1.2.3/) |
| section 1.2.6 | v1 [§1.2.6 Binomial Coefficients](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v1/1.2.6/) |
| section 2.2.1 | v1 [§2.2.1 Stacks, Queues, and Deques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v1/2.2.1/) |
| section 2.2.3 | v1 [§2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v1/2.2.3/) |
| section 2.3.3 | v1 [§2.3.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v1/2.3.3/) |
| section 3.3.2 | v2 [§3.3.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v2/3.3.2/) |
| section 4.6 | not inventoried |
| section 4.6.1 | v2 [§4.6.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v2/4.6.1/) |
| section 4.6.4 | v2 [§4.6.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v2/4.6.4/) |
| chapter 5 | not inventoried |
| section 5.3.4 | v3 [§5.3.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v3/5.3.4/) |
| section 6.5 | not inventoried |
| section 7.1.2 | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/), v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f0/7.1.2/) |
| section 7.1.3 | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf1a/7.1.3/), v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f1/7.1.3/) |
| section 7.2.3 | not inventoried |
| section 7.4.1 | pf12a [§7.4.1 Components and traversal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf12a/7.4.1/) |
| section 7.9 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf5a/mpr/) | exercise 7.1.1-12 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/) | exercise 7.1.1-125 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/) | exercise 7.1.1-132 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/) | exercise 7.1.1-32 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/) | section 7.1.1 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/) | table 7.1.1-1 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0c/7.1.2/) | table 7.1.1-5 |
| pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf1a/7.1.3/) | exercise 7.1.1-30 |
| pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf1a/7.1.3/) | section 7.1.1 |
| pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf1b/7.1.4/) | section 7.1.1 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf5c/7.2.2.1/) | theorem 7.1.1S |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf6a/7.2.2.2/) | algorithm 7.1.1C |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf6a/7.2.2.2/) | section 7.1.1 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf6a/7.2.2.2/) | theorem 7.1.1K |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f6/7.2.2.2/) | algorithm 7.1.1C |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f6/7.2.2.2/) | section 7.1.1 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f6/7.2.2.2/) | theorem 7.1.1K |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf7a/7.2.2.3/) | algorithm 7.1.1C |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf7a/7.2.2.3/) | section 7.1.1 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf7a/7.2.2.3/) | theorem 7.1.1H |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf7a/7.2.2.3/) | theorem 7.1.1P |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf7a/7.2.2.3/) | theorem 7.1.1Q |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f7/7.2.2.3/) | algorithm 7.1.1C |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f7/7.2.2.3/) | section 7.1.1 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f7/7.2.2.3/) | theorem 7.1.1H |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f7/7.2.2.3/) | theorem 7.1.1P |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f7/7.2.2.3/) | theorem 7.1.1Q |

## Errata

Errata to the printed [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/v4f0/) whose locators fall in this section, as matched against this draft by an inventory investigation (6 of 16 exact). These are heads only (locator and date); the corrections themselves are in Knuth's errata file. Investigation evidence: [`research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0.tsv).

| Erratum | Printed head | Locator | In this draft | Page offset | Verdict |
|---|---|---|---|---|---|
| `err4f0.textxt:31` | 4f0.49 in the heading line of Table 1 (08.06.12) | table 1 | – | 46 | exact |
| `err4f0.textxt:32` | 4f0.49 in Table 1 (09.01.08) | table 1 | – | 46 | exact |
| `err4f0.textxt:33` | 4f0.52 lines 16--17 (08.12.17) | page | – | 46 | exact (page reading) |
| `err4f0.textxt:34` | 4f0.55 line 7 (08.10.07) | page | – | 46 | exact (page reading) |
| `err4f0.textxt:35` | 4f0.55 line 8 (09.08.03) | page | – | 46 | exact (page reading) |
| `err4f0.textxt:36` | 4f0.56 line 11 (08.04.21) | page | – | 46 | exact (page reading) |
| `err4f0.textxt:37` | 4f0.60 line 22 and 23 (08.07.19) | page | – | 46 | exact (page reading) |
| `err4f0.textxt:38` | 4f0.61 in {\eq(42)} (08.10.07) | equation 42 | – | 46 | exact |
| `err4f0.textxt:39` | 4f0.62 line $-10$ (10.02.01) | page | – | 46 | page-only |
| `err4f0.textxt:40` | 4f0.62 {(not an error)} (08.06.03) | page | – | 46 | page-only |
| `err4f0.textxt:41` | 4f0.63 lines 16 and 17 (08.06.18) | page | – | 46 | exact (page reading) |
| `err4f0.textxt:42` | 4f0.75 line 21 (09.03.02) | page | – | 46 | exact (page reading) |
| `err4f0.textxt:43` | 4f0.90 line 1 of exercise 79 (09.12.13) | exercise 79 | [Exercise 79](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/exercises/#ex-79) | 46 | exact |
| `err4f0.textxt:44` | 4f0.90 line 6 of exercise 80 (09.12.13) | exercise 80 | [Exercise 80](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/works/pf0b/7.1.1/exercises/#ex-80) | 46 | exact |
| `err4f0.textxt:45` | 4f0.91 the rating of exercise 83 (10.01.18) | rating 83 | – | 46 | exact |
| `err4f0.textxt:46` | 4f0.92 line $-2$ (08.05.02) | page | – | 46 | page-only |

[pf0b contents](@works/pf0b/#contents)
