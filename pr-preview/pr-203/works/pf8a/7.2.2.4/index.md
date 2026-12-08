# §7.2.2.4 Hamiltonian paths and cycles · pf8a

> Section 7.2.2.4, Hamiltonian paths and cycles, in Pre-fascicle 8a (pf8a) of The Art of Computer Programming: 7 algorithms, 8 figures, 216 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 8a (draft), §7.2.2.4, pp. 1-48. Inventory record pf8a:7.2.2.4: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/

- **Record**: `pf8a:7.2.2.4` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf8a/7.2.2.4.toml))
- **Pages**: pp. 1–48 (draft pagination)
- **Exercises**: pp. 49–71 (draft pagination)
- **Answers**: pp. 72–125 (draft pagination)
- **Edition**: pf8a zeroth printing (revision -48), 08 May 2026
- **Parent**: `pf8a:7.2.2` (no unit record yet); same section number recorded in [pf5b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/), [v4b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2/), [v4f5 §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2/)
- **Incorporated into**: pending (announced, not yet published) — observed: taocp.html (sources/registry.tsv, sha256 bf8700b1): 7.2.2.4 is in the outline of 'the remaining subvolumes, currently in preparation'; no printed fascicle contains it; Pre-Fascicle 8a is offered 'for alpha-testing'; was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz); sources/cache rendering checked by [`research/inventory/initial-research-surface/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/LOG.md)

Located from the freely available pre-fascicle (alpha-test) PostScript on Knuth's site, printed pages of this printing only. Exercise numbers 1-375 have 160 numbers absent from the printing (not yet written; listed in the sidecar's complement), which is how this draft is printed, not an extraction loss. Margin notes are Knuth's index hints and are kept only in the investigation data. The preface's research, unsolved and attribution lists end with ". . ." and are partial by Knuth's own statement.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 2 | Hamiltonian paths in antiquity  | – |
| 6 | A greedy heuristic  | – |
| 9 | Path flipping  | – |
| 11 | Searching exhaustively  | – |
| 18 | A census of knight's tours  | – |
| 21 | Dynamic enumeration  | – |
| 30 | Directed and bidirected graphs  | – |
| 37 | SAT encodings  | – |
| 42 | ‡ Color coding (starred)  | – |
| 43 | History  | – |
| 49 | Exercises  | – |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#alg-W) | Warnsdorf’s rule | 7 | W1–W7 (7 steps) | (observed) | [fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz) p.7 |
| [Algorithm F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#alg-F) | Long paths by flipping | 10 | F1–F6 (6 steps) | (observed) | [fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz) p.10 |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#alg-H) | All Hamiltonian cycles | 14 | H1–H16 (16 steps) | (observed) | [fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz) p.14 |
| [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#alg-E) | Enumerate Hamiltonian cycles | 26 | E1–E8 (8 steps) | (observed) | [fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz) p.26 |
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#alg-B) | All directed or bidirected Hamiltonian cycles | 34 | B1–B16 (16 steps) | (observed) | [fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz) p.34 |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#alg-C) | CEGAR cuts | 40 | C1–C8 (8 steps) | (observed) | [fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz) p.40 |
| [Algorithm E+](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#alg-E-plus) | the Hamiltonian-path counterpart of Algorithm E | unknown | unknown | (observed) | [fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz) preface p.iv |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 121](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#fig-121) | – | 1 | – | – |
| [Fig. 122](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#fig-122) | – | 2 | – | – |
| [Fig. 123](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#fig-123) | – | 19 | – | – |
| [Fig. 124](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#fig-124) | – | 21 | – | – |
| [Fig. 125](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#fig-125) | – | 24 | – | – |
| [Fig. 126](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#fig-126) | – | 28 | – | – |
| [Fig. 127](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#fig-127) | – | 38 | – | – |
| [Fig. 777](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/#fig-777) | – (placeholder) | 43 | – | – |

## Exercises

- **Count**: 215
- **Ranges**: 1-375
- **Recommended (Knuth's ▸ marks)**: 63
- **Numbering gaps**: 160
- **Research-level (rated 40+)**: [161](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/exercises/#ex-161) [46], [163](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/exercises/#ex-163) [40], [205](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/exercises/#ex-205) [HM46], [210](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/exercises/#ex-210) [HM46], [225](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/exercises/#ex-225) [46], [275](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/exercises/#ex-275) [41]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.2.4B (All directed or bidirected Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-4b/), [Algorithm 7.2.2.4C (CEGAR cuts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-4c/), [Algorithm 7.2.2.4E+ (Hamiltonian paths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-4e-plus/), [Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-4e/), [Algorithm 7.2.2.4F (Long paths by flipping)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-4f/), [Algorithm 7.2.2.4H (All Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-4h/), [Algorithm 7.2.2.4W (Warnsdorf's rule)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-4w/), [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hamiltonian-cycle-problem/), [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/knights-tour/), [SB(m, n), shift and save or bump](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/shift-and-save-or-bump-digraph/)
- **Uses**: [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2b/), [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/backtracking/), [Bidirected graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bidirected-graph/), [Counterexample-guided abstraction refinement (CEGAR)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cegar/), [Color coding](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/color-coding/), [Cycle cover](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cycle-cover/), [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/satisfiability-problem/), [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sparse-set/), [Transfer-matrix method](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/transfer-matrix-method/)

Basis of the list: concept records whose defined_in cites this unit or its items

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 2.2.3T | v1 [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.2.3/#alg-T) in §2.2.3 |
| algorithm 7.2.1.2P | pf2b [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-P) in §7.2.1.2, v4a [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/#alg-P) in §7.2.1.2, v4f2 [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-P) in §7.2.1.2 |
| algorithm 7.2.1.6L | pf4a [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-L) in §7.2.1.6, v4a [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.6/#alg-L) in §7.2.1.6, v4f4 [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-L) in §7.2.1.6 |
| algorithm 7.2.2.1X | pf5c [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/#alg-X) in §7.2.2.1, v4b [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2.1/#alg-X) in §7.2.2.1, v4f5 [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2.1/#alg-X) in §7.2.2.1 |
| algorithm 7.2.2.2C | pf6a [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/#alg-C) in §7.2.2.2, v4b [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2.2/#alg-C) in §7.2.2.2, v4f6 [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/#alg-C) in §7.2.2.2 |
| algorithm 7.2.2B | pf5b [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/#alg-B) in §7.2.2, v4b [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2/#alg-B) in §7.2.2, v4f5 [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2/#alg-B) in §7.2.2 |
| exercise 1.2.8-19 | not inventoried |
| exercise 7.1.4-226 | pf1b [Exercise 226](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/exercises/#ex-226) in §7.1.4, v4a [Exercise 226](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.4/exercises/#ex-226) in §7.1.4, v4f1 [Exercise 226](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.4/exercises/#ex-226) in §7.1.4 |
| exercise 7.2.1.1-17 | pf2a [Exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-17) in §7.2.1.1, v4a [Exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/exercises/#ex-17) in §7.2.1.1, v4f2 [Exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/exercises/#ex-17) in §7.2.1.1 |
| exercise 7.2.1.3-106 | pf3a [Exercise 106](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/exercises/#ex-106) in §7.2.1.3, v4a [Exercise 106](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.3/exercises/#ex-106) in §7.2.1.3, v4f3 [Exercise 106](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/exercises/#ex-106) in §7.2.1.3 |
| exercise 7.2.1.5-51 | pf3b [Exercise 51](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/exercises/#ex-51) in §7.2.1.5, v4a [Exercise 51](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.5/exercises/#ex-51) in §7.2.1.5, v4f3 [Exercise 51](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/exercises/#ex-51) in §7.2.1.5 |
| exercise 7.2.1.6-106 | pf4a [Exercise 106](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-106) in §7.2.1.6, v4a [Exercise 106](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.6/exercises/#ex-106) in §7.2.1.6, v4f4 [Exercise 106](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/exercises/#ex-106) in §7.2.1.6 |
| exercise 7.2.1.6-29 | pf4a [Exercise 29](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-29) in §7.2.1.6, v4a [Exercise 29](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.6/exercises/#ex-29) in §7.2.1.6, v4f4 [Exercise 29](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/exercises/#ex-29) in §7.2.1.6 |
| exercise 7.2.2.1-136 | pf5c [Exercise 136](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/exercises/#ex-136) in §7.2.2.1, v4b [Exercise 136](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2.1/exercises/#ex-136) in §7.2.2.1, v4f5 [Exercise 136](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2.1/exercises/#ex-136) in §7.2.2.1 |
| exercise 7.2.2.2-176 | pf6a [Exercise 176](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/exercises/#ex-176) in §7.2.2.2, v4b [Exercise 176](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2.2/exercises/#ex-176) in §7.2.2.2, v4f6 [Exercise 176](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/exercises/#ex-176) in §7.2.2.2 |
| exercise 7.2.2.2-517 | pf6a [Exercise 517](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/exercises/#ex-517) in §7.2.2.2, v4b [Exercise 517](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2.2/exercises/#ex-517) in §7.2.2.2, v4f6 [Exercise 517](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/exercises/#ex-517) in §7.2.2.2 |
| section 5.1.4 | v3 [§5.1.4 Tableaux and Involutions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.1.4/) |
| section 6.3 | v3 [§6.3 Digital Searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/6.3/) |
| section 7.1.4 | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/), v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.4/), v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.4/) |
| section 7.2.1.1 | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/), v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/), v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/) |
| section 7.2.1.2 | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/), v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/), v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/) |
| section 7.2.2.2 | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2.2/), v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |
| section 7.2.2.3 | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) |
| section 7.2.3 | not inventoried |
| theorem 2.3.1A | v1 [Theorem A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.1/#thm-A) in §2.3.1 |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | section 7.2.2.4 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | section 7.2.2.4 |

[pf8a contents](@works/pf8a/#contents)
