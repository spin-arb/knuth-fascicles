# Algorithm 7.2.1.6W (Uniformly random strings of nested parentheses)

> Generates a uniformly random nested string by a random worm walk from nn to 00 in the ballot digraph, going up with probability C_p(q-1)/C_pq, using only integers below n^2+n+1 (Arnold and Sleep 1980).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/algorithm-7-2-1-6w/

Concept `algorithm-7-2-1-6w`, type algorithm.

# Algorithm 7.2.1.6W (Uniformly random strings of nested parentheses)

Generates a uniformly random nested string by a random worm walk from nn to 00 in the ballot digraph, going up with probability C_p(q-1)/C_pq, using only integers below n^2+n+1 (Arnold and Sleep 1980).

- **Record**: `algorithm-7-2-1-6w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6w.toml))
- **Type**: algorithm
- **Aliases**: Algorithm W (7.2.1.6), Arnold-Sleep algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf4a/7.2.1.6/), p. 13 (draft pagination); observed): Output: a uniformly random properly nested string a1...a2n.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc4a-ps-gz) p.13

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf4a/7.2.1.6/), p. 13 (draft pagination); observed): Same walk as Algorithm U, but the branch is chosen by a random integer X in \[0, (q+p)(q-p+1)): emit ')' and move up when X \< (q+1)(q-p), else emit '(' and move left; the ratio is exactly C_p(q-1)/C_pq.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc4a-ps-gz) p.13
- **invariant** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf4a/7.2.1.6/), p. 13 (draft pagination); observed): When the branch is drawn after m-1 symbols, q + p = 2n + 1 - m and q - p = w_{m-1}, the current worm depth; the walk ends when q = 0.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc4a-ps-gz) p.13; readback R2

### Cost and measurements

- **cost** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf4a/7.2.1.6/), p. 13 (draft pagination); observed): 2n random choices, each with integers less than n^2+n+1, no big numbers.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc4a-ps-gz) p.13

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf4a/7.2.1.6/), p. 13 (draft pagination); observed): D. B. Arnold and M. R. Sleep, ACM Trans. Prog. Languages and Systems 2 (1980).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc4a-ps-gz) p.13

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-W` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-W` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Uniformly random binary trees and forests: shape](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/random-binary-tree/) | (observed) | pf4a p.13 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc4a-ps-gz)) |
| → implements | [Worm walk (depth sequence) of a forest](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/worm-walk/) | (observed) | pf4a p.13 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | broader external class | (observed) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | related | (observed) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/acm-ccs-2012/) | `10003752.10010061.10010064` | broader external class | (observed) | concept 'Theory of computation → Randomness, geometry and discrete structures → Generating random combinatorial structures' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
