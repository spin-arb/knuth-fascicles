# Algorithm 7.2.1.6R (Growing a random binary tree)

> Builds a uniformly random N-node binary tree in linked form by N applications of Remy's insertion step, each one random integer in [0, 4n+1] and three link updates in a table where leaves are even and branch nodes odd.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/algorithm-7-2-1-6r/

Concept `algorithm-7-2-1-6r`, type algorithm.

# Algorithm 7.2.1.6R (Growing a random binary tree)

Builds a uniformly random N-node binary tree in linked form by N applications of Remy's insertion step, each one random integer in [0, 4n+1] and three link updates in a table where leaves are even and branch nodes odd.

- **Record**: `algorithm-7-2-1-6r` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6r.toml))
- **Type**: algorithm
- **Aliases**: Algorithm R (7.2.1.6), Remy's algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf4a/7.2.1.6/), p. 17 (draft pagination); observed): Output: links L0 L1 ... L2N of a uniformly random binary tree with N internal nodes; L0 is the root, branch node 2k-1 has children L_{2k-1}, L_{2k}; even numbers are leaves.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc4a-ps-gz) p.17; R: every choice sequence for N <= 4 gives a distinct decorated tree

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf4a/7.2.1.6/), p. 17 (draft pagination); observed): For n = 0..N-1: X uniform in 0..4n+1, b = X mod 2, k = floor(X/2) picks one of the 2n+1 nodes; the new branch node 2n+1 takes node L_k's place, with the old subtree on one side and new leaf 2n+2 on the other according to b.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc4a-ps-gz) p.17; step R3; readback R2
- **invariant** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf4a/7.2.1.6/), p. 17 (draft pagination); observed): After each round the table is a uniformly random decorated tree of the current order (labels 0..n on the leaves).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc4a-ps-gz) p.17; step R2

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf4a/7.2.1.6/), p. 16 (draft pagination); observed): J. L. Remy (1985); exercise 65 asks for a t-ary generalisation; exercise 64 replays (34).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc4a-ps-gz) p.16; exercises 63-65 p.38

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-R` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-R` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Decorated binary trees (Remy's construction)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/decorated-binary-tree/) | (observed) | pf4a p.16-17 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc4a-ps-gz)) |
| → solves | [Uniformly random binary trees and forests: shape](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/random-binary-tree/) | (observed) | pf4a p.17 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | broader external class | (observed) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/acm-ccs-2012/) | `10003752.10010061.10010064` | broader external class | (observed) | concept 'Theory of computation → Randomness, geometry and discrete structures → Generating random combinatorial structures' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
