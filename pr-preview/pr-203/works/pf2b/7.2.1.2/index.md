# §7.2.1.2 Generating all permutations · pf2b

> Section 7.2.1.2, Generating all permutations, in Pre-fascicle 2b (pf2b) of The Art of Computer Programming: 9 algorithms, 2 theorems, 8 figures, 112 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 2b (draft), §7.2.1.2, pp. 1-37. Inventory record pf2b:7.2.1.2: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/

- **Record**: `pf2b:7.2.1.2` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf2b/7.2.1.2.toml))
- **Pages**: pp. 1–37 (draft pagination)
- **Exercises**: pp. 26–37 (draft pagination)
- **Answers**: pp. 38–57 (draft pagination)
- **Edition**: pf2b zeroth printing (revision 12), 10 Dec 2004
- **Parent**: `pf2b:7.2.1` (no unit record yet); same section number recorded in [pf2a §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1/), [v4a §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1/), [v4f2 §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1/)
- **Incorporated into**: v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/) — provisional; immediate next stage (inventory/README.md, Lineage); basis: v4f2:7.2.1.2 names this draft as draft_predecessor (research/inventory/v4f2-printed-units/data/item-alignment.tsv); was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz); [`research/inventory/prefascicles-2a-2b/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/LOG.md)

Lexicographic generation, plain changes and their transitions, alphametics, a general framework of permutation generators, restricted-prefix lexicographic generation, dual methods, cyclic shifts, Ehrlich swaps, faster methods and topological sorts: nine algorithms (L, P, T, G, X, H, C, E, V); bold sub-steps G2.0-G2.2 (p.13) extend Algorithm G for bypassing unwanted blocks. Figs. 18-25. Pages are this 2004 draft's; the printed Fascicle 2 (2005) carries the same text and exercises 38 pages later and the answers 63 pages later (research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv).

Same section number in other works: v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/), v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 2 | Adjacent interchanges  | – |
| 6 | Alphametics  | – |
| 8 | A general framework  | – |
| 10 | Using the general framework  | – |
| 13 | Bypassing unwanted blocks  | – |
| 17 | ‡ Dual methods (starred)  | – |
| 19 | ‡ Ehrlich's swap method (starred)  | – |
| 20 | ‡ Using fewer generators (starred)  | – |
| 21 | Faster, faster  | – |
| 24 | Topological sorting  | – |
| 26 | Think twice before you permute  | – |
| 26 | Exercises  | – |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-L) | Lexicographic permutation generation | 1 | L1–L4 (4 steps) | (observed) | [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.1 |
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-P) | Plain changes | 4 | P1–P7 (7 steps) | (observed) | [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.4 |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-T) | Plain change transitions | 5 | T1–T5 (5 steps) | (observed) | [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.5 |
| [Algorithm G](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-G) | General permutation generator | 11 | G1–G4 (4 steps) | (observed) | [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.11 |
| [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-X) | Lexicographic permutations with restricted prefixes | 16 | X1–X6 (6 steps) | (observed) | [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.16 |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-H) | Dual permutation generator | 17 | H1–H4 (4 steps) | (observed) | [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.17 |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-C) | Permutation generation by cyclic shifts | 18 | C1–C4 (4 steps) | (observed) | [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.18 |
| [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-E) | Ehrlich swaps | 19 | E1–E5 (5 steps) | (observed) | [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.19 |
| [Algorithm V](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-V) | All topological sorts | 25 | V1–V5 (5 steps) | (observed) | [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.25 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Lemma S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#lemma-S) | – | 9 | (observed) | [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.9 |
| [Theorem R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#thm-R) | – | 20 | (observed) | [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz) p.20 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 18](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#fig-18) | – | 5 | – | – |
| [Fig. 19](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#fig-19) | – | 11 | – | – |
| [Fig. 20](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#fig-20) | – | 14 | – | – |
| [Fig. 21](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#fig-21) | – | 16 | – | – |
| [Fig. 22](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#fig-22) | – | 21 | – | – |
| [Fig. 23](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#fig-23) | – | 31 | – | – |
| [Fig. 24](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#fig-24) | – | 32 | – | – |
| [Fig. 25](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#fig-25) | – | 34 | – | – |

## Exercises

- **Count**: 112
- **Ranges**: 1-112
- **Recommended (Knuth's ▸ marks)**: 32
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [71](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/#ex-71) [48], [109](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/#ex-109) [M47]
- **Dummy exercises not counted**: []

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/).

## Concepts

- **Defines**: [Plain changes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/plain-changes/), [Alphametic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/alphametic/), [Sims table](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sims-table/), [Cayley graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cayley-graph/), [Universal cycle of permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/universal-cycle-of-permutations/), [Algorithm 7.2.1.2L (Lexicographic permutation generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2l/), [Algorithm 7.2.1.2P (Plain changes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2p/), [Algorithm 7.2.1.2T (Plain change transitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2t/), [Algorithm 7.2.1.2G (General permutation generator)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2g/), [Algorithm 7.2.1.2X (Lexicographic permutations with restricted prefixes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2x/), [Algorithm 7.2.1.2H (Dual permutation generator)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2h/), [Algorithm 7.2.1.2C (Permutation generation by cyclic shifts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2c/), [Algorithm 7.2.1.2E (Ehrlich swaps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2e/), [Algorithm 7.2.1.2V (All topological sorts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2v/), [Permutation of a multiset](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-permutation/)
- **Uses**: [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/de-bruijn-cycle/), [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/knights-tour/)

Basis of the list: concept records from errata-resolution--err4f2; Langdon's method, topswops, weak orders and others are not yet recorded

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 2.2.3T | v1 [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.2.3/#alg-T) in §2.2.3 |
| algorithm 5.2.2B | v3 [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.2.2/#alg-B) in §5.2.2 |
| algorithm 7.2.1.1L | pf2a [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-L) in §7.2.1.1, v4a [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/#alg-L) in §7.2.1.1, v4f2 [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/#alg-L) in §7.2.1.1 |
| algorithm 7.2.1.1M | pf2a [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-M) in §7.2.1.1, v4a [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/#alg-M) in §7.2.1.1, v4f2 [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/#alg-M) in §7.2.1.1 |
| exercise 2.2.3-14 | not inventoried |
| exercise 5.1.1-7 | not inventoried |
| exercise 7.2.1.1-17 | pf2a [Exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-17) in §7.2.1.1, v4a [Exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/exercises/#ex-17) in §7.2.1.1, v4f2 [Exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/exercises/#ex-17) in §7.2.1.1 |
| section 1.3.3 | v1 [§1.3.3 Applications to Permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/1.3.3/) |
| section 2.2.3 | v1 [§2.2.3 Linked Allocation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.2.3/) |
| section 5.1.1 | v3 [§5.1.1 Inversions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.1.1/) |
| section 5.1.4 | v3 [§5.1.4 Tableaux and Involutions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.1.4/) |
| section 5.2.1 | v3 [§5.2.1 Sorting by Insertion](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.2.1/) |
| section 7.2.1.1 | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/), v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/), v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/) |
| section 7.2.1.7 | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/), v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.7/), v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.7/) |
| section 7.5.2 | not inventoried |
| theorem 5.1.4H | v3 [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.1.4/#thm-H) in §5.1.4 |
| theorem 6.1S | v3 [Theorem S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/6.1/#thm-S) in §6.1 |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/) | exercise 7.2.1.2-20 |
| pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) | algorithm 7.2.1.2C |
| pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) | algorithm 7.2.1.2L |
| pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) | algorithm 7.2.1.2P |
| pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/) | section 7.2.1.2 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.2L |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.2P |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 7.2.1.2-100 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | section 7.2.1.2 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) | algorithm 7.2.1.2X |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | algorithm 7.2.1.2L |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | algorithm 7.2.1.2X |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | algorithm 7.2.1.2V |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | section 7.2.1.2 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | algorithm 7.2.1.2V |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | section 7.2.1.2 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | algorithm 7.2.1.2P |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | section 7.2.1.2 |

## Errata

Errata to the printed [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) whose locators fall in this section, as matched against this draft by an inventory investigation (11 of 14 exact). These are heads only (locator and date); the corrections themselves are in Knuth's errata file. Investigation evidence: [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv).

| Erratum | Printed head | Locator | In this draft | Page offset | Verdict |
|---|---|---|---|---|---|
| `err4f2.textxt:45` | 4f2.39 or 40, in step L4 (09.08.10) | step L4 | – | 38 | off-by-one |
| `err4f2.textxt:49` | 4f2.49 in step G3 (09.08.10) | step G3 | – | 38 | exact |
| `err4f2.textxt:50` | 4f2.51 in step G2.1 (09.08.10) | step G2 | – | 38 | off-by-2 |
| `err4f2.textxt:52` | 4f2.57 in step E3 (09.08.10) | step E3 | – | 38 | exact |
| `err4f2.textxt:53` | 4f2.57 in step E5 (09.08.10) | step E5 | – | 38 | exact |
| `err4f2.textxt:57` | 4f2.67 replacement for exercise 31 in Volume 4A (10.01.02) | exercise 31 | [Exercise 31](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/#ex-31) | 38 | exact |
| `err4f2.textxt:58` | 4f2.68 line 2 of exercise 45 (09.10.16) | exercise 45 | [Exercise 45](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/#ex-45) | 38 | exact |
| `err4f2.textxt:61` | 4f2.71 last line of exercise 69 (09.09.05) | exercise 69 | [Exercise 69](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/#ex-69) | 38 | off-by-one |
| `err4f2.textxt:62` | 4f2.71 line 2 of exercise 74 (08.10.10) | exercise 74 | [Exercise 74](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/#ex-74) | 38 | exact |
| `err4f2.textxt:63` | 4f2.72 line 1 of exercise 75 (08.12.20) | exercise 75 | [Exercise 75](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/#ex-75) | 38 | exact |
| `err4f2.textxt:64` | 4f2.72 line 1 of exercise 75 (08.10.11) | exercise 75 | [Exercise 75](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/#ex-75) | 38 | exact |
| `err4f2.textxt:65` | 4f2.72 line 3 of exercise 76 (05.02.17) | exercise 76 | [Exercise 76](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/#ex-76) | 38 | exact |
| `err4f2.textxt:66` | 4f2.73 line 1 of exercise 89 (10.03.22) | exercise 89 | [Exercise 89](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/#ex-89) | 38 | exact |
| `err4f2.textxt:67` | 4f2.75 replacement for exercise 112 (08.02.03) | exercise 112 | [Exercise 112](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/exercises/#ex-112) | 38 | exact |

[pf2b contents](@works/pf2b/#contents)
