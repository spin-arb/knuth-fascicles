# Algorithm 7.2.1.6K (Korsh's colex binary trees, answer 22)

> Answer to exercise 22 (J. Korsh 2004): binary trees generated directly in linked preorder form in colex order of their run-length codes, as an alternative to Algorithm B.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-1-6k/

Concept `algorithm-7-2-1-6k`, type algorithm.

# Algorithm 7.2.1.6K (Korsh's colex binary trees, answer 22)

Answer to exercise 22 (J. Korsh 2004): binary trees generated directly in linked preorder form in colex order of their run-length codes, as an alternative to Algorithm B.

- **Record**: `algorithm-7-2-1-6k` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6k.toml))
- **Type**: algorithm
- **Aliases**: Algorithm K (7.2.1.6, answer 22)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/7.2.1.6/exercises/), p. 49 (draft pagination); observed): Uses that d1 can increase iff r1 = 0; otherwise the successor of d1...d_{n-1} zeroes the first positive d_j and increments d_{j+1}; in links this becomes two easy cases at the root and otherwise a shuffle of subtrees at j followed by shifting a block of right links.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc4a-ps-gz) p.49; answer 22 p.49

### Cost and measurements

- **cost** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/7.2.1.6/exercises/), p. 36 (draft pagination); observed): Analysed in exercise 45 against Algorithm B.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc4a-ps-gz) p.36; exercise 45 p.36

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/7.2.1.6/exercises/), p. 49 (draft pagination); observed): Korsh, Comp. J. 48 (2005), extends it to t-ary trees and gives a t-ary Algorithm B.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc4a-ps-gz) p.49; answer 22 p.49

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-K` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-K` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.1.6B (Binary trees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-1-6b/) | (observed) | pf4a exercise 22 p.33 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
