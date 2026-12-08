# §7.1.3 Bitwise tricks and techniques · pf1a

> Section 7.1.3, Bitwise tricks and techniques, in Pre-fascicle 1a (pf1a) of The Art of Computer Programming: 11 algorithms, 1 program, 10 theorems, 9 figures, 2 tables, 217 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 1a (draft), §7.1.3, pp. 1-51. Inventory record pf1a:7.1.3: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/

- **Record**: `pf1a:7.1.3` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf1a/7.1.3.toml))
- **Pages**: pp. 1–51 (draft pagination)
- **Exercises**: pp. 52–70 (draft pagination)
- **Answers**: pp. 71–108 (draft pagination)
- **Edition**: pf1a pre-fascicle 1a, zeroth printing (revision 6), 22 December 2008 (copyright page; copyright 2006)
- **Parent**: `pf1a:7.1` (no unit record yet)
- **Incorporated into**: v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.3/) — provisional; immediate next stage (inventory/README.md, Lineage); basis: v4f1:7.1.3 keys every subsection to this draft (draft = pf1a:7.1.3) and v4a:7.1.3 names v4f1:7.1.3 as fascicle_predecessor; earlier basis: title page 'A draft of Section 7.1.3: Bitwise tricks and techniques' and section-number match; was v4a:7.1.3 before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz); rendering and extraction method: [`research/inventory/pf1a-bitwise/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/LOG.md)

Located from the freely available pre-fascicle 1a on Knuth's site; every page is this draft's own pagination (printed page = PDF page - 5 for pages 1-108), not Volume 4A's. Lemma B, Theorems R, P, R′, P′ and their corollaries are credited in the text (p.27) to Brodnik, Miltersen and Munro. Algorithms stated in answers carry region and the answer number that states them; their labels are Knuth's step letters, with no printed title. Exercises 61 and 129 are research problems without printed answers.

Same section number in other works: v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.3/), v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.3/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 2 | Enriched arithmetic  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.2 |
| 4 | Packing and unpacking  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.4 |
| 6 | Big-endian and little-endian conventions  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.6 |
| 8 | Working with the rightmost bits  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.8 |
| 10 | Working with the leftmost bits  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.10 |
| 11 | Sideways addition  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.11 |
| 12 | Bit reversal  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.12 |
| 12 | Bit swapping  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.12 |
| 13 | ‡ Bit permutation in general  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.13 |
| 18 | Working with fragmented fields  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.18 |
| 19 | Tweaking several bytes at once  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.19 |
| 21 | Broadword computing  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.21 |
| 23 | ‡ Lower bounds  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.23 |
| 27 | An application to directed graphs  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.27 |
| 28 | Application to data representation  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.28 |
| 32 | Applications to data structures  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.32 |
| 35 | ‡ Cells in the hyperbolic plane  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.35 |
| 39 | Bitmap graphics  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.39 |
| 44 | ‡ Filling  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.44 |
| 48 | ‡ Branchless computation  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.48 |
| 50 | ‡ More applications of MOR and MXOR  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.50 |
| 51 | For further reading  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) run-in heading p.51 |
| 52 | Exercises  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) exercises begin p.52 |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#alg-B) | Binary logarithm | 22 | B1–B6 (6 steps) | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.22 |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#alg-R) | Reachability | 27 | R1–R3 (3 steps) | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.27 |
| [Algorithm V](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#alg-V) | Nearest common ancestors | 34–35 | V1–V5 (5 steps) | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.34-35 |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#alg-T) | Three-register algorithm for conics | 46–47 | T1–T11 (11 steps) | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.46-47 |
| [Algorithm K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#alg-K) | – (in the answers; untitled, stated in the answer; most significant bit position in O(log log n) constant-shift broadword steps) | 88–89 | K1–K4 (4 steps) | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.88-89 (answer 110) |
| [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#alg-M) | – (in the answers; untitled, stated in the answer; Moody-Hollis maximal cliques, with subroutine Q) | 91–92 | M1–M4 (4 steps) | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.91-92 (answer 132) |
| [Algorithm Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#alg-Q) | – (in the answers; untitled, stated in the answer; subroutine of Algorithm M) | 92 | Q1–Q7 (7 steps) | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.92 (answer 132) |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#alg-S) | – (in the answers; untitled, stated in the answer; preprocessing for Algorithm V) | 94–95 | S1–S8 (8 steps) | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.94-95 (answer 149) |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#alg-C) | – (in the answers; untitled, stated in the answer; 3x3 cellular automaton on a toroidal bitmap) | 98 | C1–C5 (5 steps) | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.98 (answer 168) |
| [Algorithm I](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#alg-I) | – (in the answers; untitled, stated in the answer; surroundedness tree, one row at a time) | 100–101 | I1–I11 (11 steps) | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.100-101 (answer 179) |
| [Algorithm N](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#alg-N) | – (in the answers; untitled, stated in the answer; rank and null space of a binary matrix by bitwise operations) | 106 | N1–N4 (4 steps) | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.106 (answer 195) |

## Programs

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Program R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#prog-R) | Reachability | 28 | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.28 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Lemma A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#lemma-A) | – | 24 | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.24 |
| [Corollary I](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#cor-I) | – | 24 | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.24 |
| [Corollary W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#cor-W) | – | 24 | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.24 |
| [Lemma B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#lemma-B) | – | 25 | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.25 |
| [Theorem R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#thm-R) | – | 25 | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.25 |
| [Corollary L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#cor-L) | – | 25 | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.25 |
| [Theorem P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#thm-P) | – | 25 | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.25 |
| [Corollary M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#cor-M) | – | 26 | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.26 |
| [Theorem R-prime](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#thm-R-prime) | Theorem R′ | 26 | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.26 |
| [Theorem P-prime](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#thm-P-prime) | Theorem P′ | 27 | (observed) | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.27 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 11](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#fig-11) | – (in the main) | 4 | – | – |
| [Fig. 12](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#fig-12) | – (in the main) | 15 | – | – |
| [Fig. 13](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#fig-13) | – (in the main) | 35 | – | – |
| [Fig. 14](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#fig-14) | – (in the main) | 37 | – | – |
| [Fig. 15](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#fig-15) | – (in the main) | 39 | – | – |
| [Fig. 16](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#fig-16) | – (in the main) | 41 | – | – |
| [Fig. 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#fig-17) | – (in the main) | 42 | – | – |
| [Fig. 18](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#fig-18) | – (in the main) | 47 | – | – |
| [Fig. 19](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#fig-19) | – (in the main) | 48 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#table-1) | – | 6 | – | – |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/#table-2) | – | 7 | – | – |

## Exercises

- **Count**: 217
- **Ranges**: 1-217
- **Recommended (Knuth's ▸ marks)**: 73
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [10](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-10) [HM40], [61](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-61) [46], [76](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-76) [47], [112](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-112) [46], [117](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-117) [HM46], [126](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-126) [M46], [127](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-127) [HM40], [128](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-128) [M46], [129](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-129) [M46], [130](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-130) [M46], [163](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-163) [HM41], [174](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-174) [M46], [217](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-217) [40]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/).

## Concepts

- **Defines**: [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3b/), [Algorithm 7.1.3R (Reachability via bit sets)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3r/), [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3v/), [Algorithm 7.1.3T (Three-register algorithm for conics)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3t/), [Lemma 7.1.3A (bit dependence through shifts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-1-3a/), [Lemma 7.1.3B (few output patterns when input windows are zero)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-1-3b/), [Corollary 7.1.3I (functions no 2-adic chain computes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3i/), [Corollary 7.1.3W (shift-free broadword chains)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3w/), [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3r/), [Corollary 7.1.3L (binary logarithm needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3l/), [Theorem 7.1.3P (bit reversal needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3p/), [Corollary 7.1.3M (multiplication by constants needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3m/), [Theorem 7.1.3R′ (ruler function on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3r-prime/), [Theorem 7.1.3P′ (bit reversal on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3p-prime/), [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bitwise-boolean-operations/), [2-adic integers (as the domain of bitwise arithmetic)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/two-adic-integers/), [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/nim-sum/), [Packing and unpacking of fields ('fractional precision')](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/packing-and-unpacking/), [Big-endian and little-endian conventions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/endianness/), [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/rightmost-bit-operations/), [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ruler-function/), [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/magic-masks/), [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binary-logarithm-function/), [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sideways-addition/), [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-reversal/), [Delta-swap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/delta-swap/), [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-permutation-by-delta-swaps/), [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/permutation-network/), [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/perfect-shuffle/), [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-extraction-by-delta-shifts/), [Sheep-and-goats operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sheep-and-goats-operation/), [Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-mapping-by-cyclic-delta-shifts/), [Submask and subcube enumeration](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/submask-enumeration/), [Scattered accumulator arithmetic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/scattered-accumulator/), [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/swar/), [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/zero-byte-test/), [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/broadword-computing/), [Fredman-Willard constant-step binary logarithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/fredman-willard-msb/), [Detecting all occurrences of 0 1^r (Paterson-Knuth)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/pattern-01r-detection/), [2-adic chains and n-bit broadword chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/broadword-chain/), [Basic RAM (abstract reduced-instruction-set computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/basic-ram/), [Reachability problem in a digraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/reachability-problem/), [Encoding three-valued data in two bits](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ternary-to-two-bit-encoding/), [Łukasiewicz three-valued logic (bitwise encoding)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lukasiewicz-three-valued-logic/), [Sideways heap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sideways-heap/), [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/nearest-common-ancestor-problem/), [Navigation pile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/navigation-pile/), [NegaFibonacci number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/negafibonacci-number-system/), [Pentagrid (right-angled pentagon tiling of the hyperbolic plane)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/pentagrid/), [Pixel algebra on bitmaps (one-pixel shifts and custering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/pixel-algebra/), [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cellular-automaton-3x3/), [Guo-Hall thinning automaton](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/guo-hall-thinning/), [Levialdi shrinking transformation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/levialdi-shrinking/), [Surroundedness tree of a bitmap's components](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/surroundedness-tree/), [Filling contours from horizontal edge vectors](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/edge-parity-filling/), [Squine (quadratic Bezier spline)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/squine/), [Branchless computation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/branchless-computation/), [MMIX MOR and MXOR (8x8 Boolean matrix multiplication)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mor-mxor-instructions/), [Cyclic redundancy check (CRC-16) by MXOR](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cyclic-redundancy-check/), [Nim (game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/nim/), [Nim multiplication (Conway's field)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/nim-multiplication/), [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/minimal-excludant/), [Gosper's hack](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gospers-hack/), [Moody-Hollis bitwise maximal-clique algorithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/moody-hollis-maximal-cliques/), [Range minimum query problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/range-minimum-query/), [Bytewise comparison (SWAR less-than flags)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bytewise-comparison/)
- **Uses**: [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/de-bruijn-cycle/), [Rookwise connectivity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/rookwise-connectivity/), [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-computer/), [Heap (heap-ordered array)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/heap/)

Basis of the list: derived from and checked against the concept records (research/inventory/unit-concept-backfill/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 2.3.5E | v1 [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.5/#alg-E) in §2.3.5 |
| algorithm 4.6.1D | v2 [Algorithm D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/4.6.1/#alg-D) in §4.6.1 |
| chapter 8 | not inventoried |
| eq. 4.1-(6) | not inventoried |
| eq. 4.6.3-(6) | not inventoried |
| eq. 4.6.3-(7) | not inventoried |
| eq. 7.1.1-(10) | not inventoried |
| eq. 7.1.1-(18) | not inventoried |
| eq. 7.1.2-(7) | not inventoried |
| exercise 1.2.5-11 | not inventoried |
| exercise 1.2.8-34 | not inventoried |
| exercise 1.3.1-37 | not inventoried |
| exercise 2.3.4.2-23 | not inventoried |
| exercise 3.2.2-17 | not inventoried |
| exercise 4.1-31 | not inventoried |
| exercise 4.1-34 | not inventoried |
| exercise 4.4-9 | not inventoried |
| exercise 4.5.4-8 | not inventoried |
| exercise 4.6.4-14 | not inventoried |
| exercise 7.1.1-30 | pf0b [Exercise 30](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/exercises/#ex-30) in §7.1.1, v4a [Exercise 30](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.1/exercises/#ex-30) in §7.1.1 |
| section 2.3.5 | v1 [§2.3.5 Lists and Garbage Collection](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.5/) |
| section 3.3 | v2 [§3.3 Statistical Tests](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/3.3/) |
| section 4.3.1 | v2 [§4.3.1 The Classical Algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/4.3.1/) |
| section 5.2.3 | v3 [§5.2.3 Sorting by Selection](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.2.3/) |
| section 7 | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7/), v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7/), v4f2 [§7 Chapter 7 opening page (page 0)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7/), v4f3 [§7 Chapter 7 opening page (page 0)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7/), v4f4 [§7 Chapter 7 note (page 1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7/) |
| section 7.1.1 | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.1/), v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7.1.1/) |
| section 7.1.2 | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/), v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.2/), v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7.1.2/) |
| table 1.3.1-1 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/) | section 7.1.3 |
| pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/) | section 7.1.3 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | algorithm 7.1.3R |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | exercise 7.1.3-8 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | section 7.1.3 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | section 7.1.3 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | section 7.1.3 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | section 7.1.3 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | section 7.1.3 |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9b/7.2.2.8/) | exercise 7.1.3-100 |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9b/7.2.2.8/) | section 7.1.3 |

## Errata

Errata to the printed [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/) whose locators fall in this section, as matched against this draft by an inventory investigation (11 of 13 exact). These are heads only (locator and date); the corrections themselves are in Knuth's errata file. Investigation evidence: [`research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv).

| Erratum | Printed head | Locator | In this draft | Page offset | Verdict |
|---|---|---|---|---|---|
| `err4f1.textxt:9` | 4f1.10 replacement for three lines following {\eq(53)} (10.05.26) | equation 53 | – | 0 | exact |
| `err4f1.textxt:11` | 4f1.17 a few lines before {\eq(81)} (09.07.01) | equation 81 | – | 0 | exact |
| `err4f1.textxt:12` | 4f1.17 replacement for the paragraph containing {\eq(81)} (09.05.06) | equation 81 | – | 0 | exact |
| `err4f1.textxt:14` | 4f1.22 just above {\eq(97)} (09.04.04) | equation 97 | – | 0 | exact |
| `err4f1.textxt:19` | 4f1.41 in Fig.~16 (10.04.29) | figure 16 | – | 0 | exact |
| `err4f1.textxt:24` | 4f1.52 new copy for last line of exercise 9 (09.08.23) | exercise 9 | [Exercise 9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-9) | 0 | exact |
| `err4f1.textxt:25` | 4f1.55 line 2 of exercise 35 (09.12.15) | exercise 35 | [Exercise 35](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-35) | 0 | exact |
| `err4f1.textxt:26` | 4f1.56 line 5 of exercise 58 (09.03.10) | exercise 58 | [Exercise 58](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-58) | 0 | exact |
| `err4f1.textxt:27` | 4f1.57 new part for exercise 58 (09.05.07) | exercise 58 | [Exercise 58](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-58) | 0 | off-by-one |
| `err4f1.textxt:28` | 4f1.57 replacement for exercise 72 (09.05.07) | exercise 72 | [Exercise 72](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-72) | 0 | exact |
| `err4f1.textxt:29` | 4f1.58 replacement for exercise 73 (09.05.07) | exercise 73 | [Exercise 73](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-73) | 0 | exact |
| `err4f1.textxt:30` | 4f1.67 line 2 of exercise 190 (10.06.27) | exercise 190 | [Exercise 190](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/exercises/#ex-190) | 0 | exact |
| `err4f1.textxt:31` | 4f1.70 new exercise (10.03.09) | exercise new | – | 0 | no-draft-item |

[pf1a contents](@works/pf1a/#contents)
