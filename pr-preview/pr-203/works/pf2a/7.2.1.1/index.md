# §7.2.1.1 Generating all n-tuples · pf2a

> Section 7.2.1.1, Generating all n-tuples, in Pre-fascicle 2a (pf2a) of The Art of Computer Programming: 10 algorithms, 6 theorems, 8 figures, 112 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 2a (draft), §7.2.1.1, pp. 1-39. Inventory record pf2a:7.2.1.1: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/

- **Record**: `pf2a:7.2.1.1` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf2a/7.2.1.1.toml))
- **Pages**: pp. 1–39 (draft pagination)
- **Exercises**: pp. 28–39 (draft pagination)
- **Answers**: pp. 40–64 (draft pagination)
- **Edition**: pf2a zeroth printing (revision 14), 10 Dec 2004
- **Parent**: pf2a [§7.2.1 Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1/)
- **Incorporated into**: v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/) — provisional; immediate next stage (inventory/README.md, Lineage); basis: v4f2:7.2.1.1 names this draft as draft_predecessor (research/inventory/v4f2-printed-units/data/item-alignment.tsv); was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz); [`research/inventory/prefascicles-2a-2b/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/LOG.md)

Mixed-radix generation, Gray binary code and loopless Gray generation, other binary and nonbinary Gray codes, Gray paths, subforest generation, shift register sequences and de Bruijn cycles, and prime/preprime strings: ten algorithms (M, G, L, H, K, S, A, R, D, F). Table 1 on p.23; Figs. 10-17. Exercises 47, 55 and 62 (all rated 46 or higher) have no answer head. Pages are this 2004 draft's; they coincide with the printed Fascicle 2 (2005) for 7.2.1.1's text and exercises (research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv), whose page 11 has an Algorithm W with steps W1-W2 that this draft lacks.

Same section number in other works: v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/), v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 2 | Gray binary code  | – |
| 9 | Going faster  | – |
| 12 | Other binary Gray codes  | – |
| 15 | ‡ Binary Gray paths (starred)  | – |
| 18 | Nonbinary Gray codes  | – |
| 20 | ‡ Subforests (starred)  | – |
| 22 | ‡ Shift register sequences (starred)  | – |
| 28 | Exercises  | – |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-M) | Mixed-radix generation | 2 | M1–M5 (5 steps) | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.2 |
| [Algorithm G](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-G) | Gray binary generation | 6 | G1–G5 (5 steps) | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.6 |
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-L) | Loopless Gray binary generation | 10 | L1–L4 (4 steps) | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.10 |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-H) | Loopless reflected mixed-radix Gray generation | 20 | H1–H5 (5 steps) | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.20 |
| [Algorithm K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-K) | Loopless reflected subforest generation | 21 | K1–K7 (7 steps) | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.21 |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-S) | Generic shift register generation | 22 | S1–S3 (3 steps) | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.22 |
| [Algorithm A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-A) | Almost-linear bit-shift generation | 23 | A1–A6 (6 steps) | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.23 |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-R) | Recursive de Bruijn cycle generation | 24 | R1–R5 (5 steps) | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.24 |
| [Algorithm D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-D) | Doubly recursive de Bruijn cycle generation | 24 | D1–D7 (7 steps) | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.24 |
| [Algorithm F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-F) | Prime and preprime string generation | 27 | F1–F5 (5 steps) | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.27 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#thm-D) | – | 14 | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.14 |
| [Corollary B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#cor-B) | – | 14 | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.14 |
| [Definition P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#def-P) | – | 25 | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.25 |
| [Theorem P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#thm-P) | – | 26 | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.26 |
| [Definition Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#def-Q) | – | 26 | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.26 |
| [Theorem Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#thm-Q) | – | 26 | (observed) | [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.26 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 10](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#fig-10) | – | 3 | – | – |
| [Fig. 11](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#fig-11) | – | 5 | – | – |
| [Fig. 12](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#fig-12) | – | 7 | – | – |
| [Fig. 13](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#fig-13) | – | 13 | – | – |
| [Fig. 14](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#fig-14) | – | 16 | – | – |
| [Fig. 15](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#fig-15) | – | 22 | – | – |
| [Fig. 16](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#fig-16) | – | 30 | – | – |
| [Fig. 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#fig-17) | – | 36 | – | – |

## Exercises

- **Count**: 112
- **Ranges**: 1-112
- **Recommended (Knuth's ▸ marks)**: 35
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [43](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-43) [47], [46](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-46) [HM48], [47](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-47) [M46], [53](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-53) [M46], [55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-55) [47], [62](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-62) [46]
- **Dummy exercises not counted**: []

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/).

## Concepts

- **Defines**: [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gray-binary-code/), [Gray cycle (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gray-cycle/), [Gray path (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gray-path/), [Balanced Gray cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/balanced-gray-code/), [Monotonic Gray path](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/monotonic-gray-code/), [Reflected mixed-radix Gray code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mixed-radix-gray-code/), [Walsh functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/walsh-function/), [Loopless generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/loopless-generation/), [Focus pointers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/focus-pointers/), [Prime string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/prime-string/), [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/de-bruijn-cycle/), [Algorithm 7.2.1.1M (Mixed-radix generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1m/), [Algorithm 7.2.1.1G (Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1g/), [Algorithm 7.2.1.1L (Loopless Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1l/), [Algorithm 7.2.1.1H (Loopless reflected mixed-radix Gray generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1h/), [Algorithm 7.2.1.1K (Loopless reflected subforest generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1k/), [Algorithm 7.2.1.1R (Recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1r/), [Algorithm 7.2.1.1D (Doubly recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1d/), [Algorithm 7.2.1.1F (Prime and preprime string generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1f/), [Algorithm 7.2.1.1A (Almost-linear bit-shift generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1a/), [Algorithm 7.2.1.1S (Generic shift register generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1s/)

Basis of the list: concept records from errata-resolution--err4f2; the rest of this section's concepts (Algorithms S and A, ruler function, Chinese rings, Gray streams, ...) are not yet recorded

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| exercise 3.2.2-21 | not inventoried |
| exercise 4.1-31 | not inventoried |
| exercise 4.3.1-9 | not inventoried |
| exercise 4.5.3-28 | not inventoried |
| exercise 4.5.3-32 | not inventoried |
| exercise 4.6.4-14 | not inventoried |
| exercise 7.1-00 | not inventoried |
| section 2.3.1 | v1 [§2.3.1 Traversing Binary Trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.1/) |
| section 2.3.4.2 | v1 [§2.3.4.2 Oriented trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.4.2/) |
| section 4.6.4 | v2 [§4.6.4 Evaluation of Polynomials](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/4.6.4/) |
| section 6.3 | v3 [§6.3 Digital Searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/6.3/) |
| section 7.1 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) | algorithm 7.2.1.1L |
| pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/) | algorithm 7.2.1.1L |
| pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/) | algorithm 7.2.1.1M |
| pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/) | exercise 7.2.1.1-17 |
| pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/) | section 7.2.1.1 |
| pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) | section 7.2.1.1 |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) | algorithm 7.2.1.1H |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) | exercise 7.2.1.1-17 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.1M |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | section 7.2.1.1 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) | algorithm 7.2.1.1F |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) | section 7.2.1.1 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | exercise 7.2.1.1-109 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | section 7.2.1.1 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | section 7.2.1.1 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | section 7.2.1.1 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | exercise 7.2.1.1-17 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | section 7.2.1.1 |

## Errata

Errata to the printed [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) whose locators fall in this section, as matched against this draft by an inventory investigation (10 of 12 exact). These are heads only (locator and date); the corrections themselves are in Knuth's errata file. Investigation evidence: [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv).

| Erratum | Printed head | Locator | In this draft | Page offset | Verdict |
|---|---|---|---|---|---|
| `err4f2.textxt:18` | 4f2.11 in step W1 (06.10.18) | step W1 | – | 0 | no-draft-item |
| `err4f2.textxt:19` | 4f2.11 lines 1--2 of step W2 (05.05.19) | step W2 | – | 0 | no-draft-item |
| `err4f2.textxt:31` | 4f2.28 line 2 of exercise 1 (09.04.25) | exercise 1 | [Exercise 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-1) | 0 | exact |
| `err4f2.textxt:32` | 4f2.29 line 2 of exercise 16 (09.04.25) | exercise 16 | [Exercise 16](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-16) | 0 | exact |
| `err4f2.textxt:33` | 4f2.29 last line of exercise 17 (09.04.25) | exercise 17 | [Exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-17) | 0 | exact |
| `err4f2.textxt:36` | 4f2.31 replacement for line 4 of exercise 29 (09.03.23) | exercise 29 | [Exercise 29](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-29) | 0 | exact |
| `err4f2.textxt:37` | 4f2.32 line 2 of exercise 40 (09.03.02) | exercise 40 | [Exercise 40](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-40) | 0 | exact |
| `err4f2.textxt:39` | 4f2.33 line 1 of exercise 51 (08.10.11) | exercise 51 | [Exercise 51](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-51) | 0 | exact |
| `err4f2.textxt:40` | 4f2.33 new rating for exercise 55 (07.08.28) | exercise 55 | [Exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-55) | 0 | exact |
| `err4f2.textxt:41` | 4f2.36 in exercise 85 (07.02.02) | exercise 85 | [Exercise 85](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-85) | 0 | exact |
| `err4f2.textxt:42` | 4f2.37 replacement for lines 1--4 of exercise 96 (10.01.19) | exercise 96 | [Exercise 96](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-96) | 0 | exact |
| `err4f2.textxt:43` | 4f2.38 in exercise 107 (09.04.25) | exercise 107 | [Exercise 107](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-107) | 0 | exact |

← [§7.2.1 Generating basic combinatorial patterns](@works/pf2a/7.2.1/) · [pf2a contents](@works/pf2a/#contents)
