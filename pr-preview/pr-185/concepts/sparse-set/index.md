# Sparse-set data structures

> Paired permutation and inverse arrays that support constant-time deletion and exact undoing during backtracking.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/sparse-set/

Concept `sparse-set`, type data-structure.

# Sparse-set data structures

Paired permutation and inverse arrays that support constant-time deletion and exact undoing during backtracking.

- **Record**: `sparse-set` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sparse-set.toml))
- **Type**: data-structure
- **Aliases**: sparse set, reversible sparse bitset

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf7a/7.2.2.3/), p. 59 (draft pagination); observed): Domain of v as two mutually inverse permutations DOM_v and IDOM_v of {0,...,d-1} plus SIZE(v): D_v is the first SIZE(v) entries of DOM_v, in any order, and a is in D_v iff IDOM_v\[a\] \< SIZE(v) (eqs. (106)-(109)).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz) p.59

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf7a/7.2.2.3/), p. 59 (draft pagination); observed): Deletion swaps a with the last element of the live prefix and decrements SIZE(v); undeletion is free (increment SIZE), so a whole round of deletions is undone by restoring the old SIZE(v), the only value that needs trailing.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz) p.59
- **construction** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf7a/7.2.2.3/), p. 60 (draft pagination); observed): Reversible sparse bitset: a set of d elements stored as q = ceil(d/e) words of e bits (eq. (111)) plus a sparse-set list D\[0..q-1\] with a count S of the nonzero words (eq. (112)); intersections touch only the first S words (exercise 304), and the structure is made reversible by trailing word changes and the old S (Fig. 118).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz) p.60
- **invariant** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf7a/7.2.2.3/), p. 60 (draft pagination); observed): Reading DOM_v from position d-1 down to SIZE(v) lists the values not in D_v in exactly the order they were deleted, so the most recent changes sit together at positions SIZE(v), SIZE(v)+1, ...; the array is more cache-friendly than a linked list but does not preserve element order (exercise 302).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz) p.60

## Where it is treated

| How | Section |
|---|---|
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf8a/7.2.2.4/) |
| occurs | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf7a/7.2.2.3/) |
| occurs | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/constraint-satisfaction-problem/) | (observed) | pf7a pp.59-60 (domain representation) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz)) |
| → applied-to | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/hamiltonian-cycle-problem/) | (observed) | programs.html entry SSHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-programs-html)) |
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/exact-cover-problem/) | (observed) | programs.html entry SSXCC0 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-programs-html)) |
| ← implemented by | [Algorithm 7.2.2.4B (All directed or bidirected Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-4b/) | (observed) | programs.html entry SSBIDIHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-programs-html)); programs.html entry SSDIHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-programs-html)) |
| ← implemented by | [Algorithm 7.2.2.4H (All Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-4h/) | (observed) | programs.html entry SSHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-programs-html)); pf8a:7.2.2.4 p.iv ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc8a-ps-gz)) preface pairs H with SSHAM |
| ← implemented by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2c/) | (observed) | read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.13: a list holding a full permutation with its inverse list, deletion by swapping with the TAIL element and reactivation by TAIL <- TAIL + 1 (pp.12-13), the paired permutation and inverse arrays of the sparse-set record; Algorithm C's MEM lists and FREE/IFREE arrays use it (pp.13, 17-18); Knuth's heading is 'Sequential allocation redux', so the name stays ours (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader); first reading: pf5b:7.2.2 pp.12-13, 18: sequential lists with inverse lists and permutation-preserving deletion, the structure the sparse-set record names (our identification; Knuth's term here is 'sequential allocation redux') ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5b-ps-gz))) |
| ← implemented by | [Dancing cells](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/dancing-cells/) | (observed) | pf7a p.61 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f5-textxt-23) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f5/) | p. 39, new copy for two lines after {\eq(23)} | bibliography | After equation (23): adds that the data-structuring technique is called a sparse-set representation, citing Briggs and Torczon (1993). | (observed) |
| [`err4f6.textxt:126`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f6-textxt-126) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/) | p. 211, line 7 of answer 137 | algorithm | Adds the missing assignment p' <- t after LINK(t) <- p'' on line 7 of answer 137. | (observed) |
| [`err4f6.textxt:127`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f6-textxt-127) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f6/) | p. 211, last line of answer 137 | cross-ref | Appends to answer 137 that these swapping techniques are sparse-set representations, citing 7.2.2-(16) through (23). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (provisional) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | broader external class | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
