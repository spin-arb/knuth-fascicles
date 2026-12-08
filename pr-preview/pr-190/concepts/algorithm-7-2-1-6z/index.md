# Algorithm 7.2.1.6Z (Index codes of nested parentheses, answer 2)

> Answer to exercise 2 (after S. Zaks 1980): Algorithm P rewritten to produce the left-parenthesis indices z1...zn directly in the same order, with an easy case decrementing z_n.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-1-6z/

Concept `algorithm-7-2-1-6z`, type algorithm.

# Algorithm 7.2.1.6Z (Index codes of nested parentheses, answer 2)

Answer to exercise 2 (after S. Zaks 1980): Algorithm P rewritten to produce the left-parenthesis indices z1...zn directly in the same order, with an easy case decrementing z_n.

- **Record**: `algorithm-7-2-1-6z` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6z.toml))
- **Type**: algorithm
- **Aliases**: Algorithm Z (7.2.1.6, answer 2)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/7.2.1.6/exercises/), p. 46 (draft pagination); observed): Visits all z1...zn with z_{k-1} \< z_k \< 2k (n \>= 2) in the order corresponding to Algorithm P.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc4a-ps-gz) p.46; answer 2 p.46

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/7.2.1.6/exercises/), p. 46 (draft pagination); observed): Start from z_k = 2k-1; easy case: decrement z_n when it exceeds z_{n-1}+1; otherwise reset a run of consecutive indices to their maximal values 2k-1 and decrement the first z_j that can move, stopping at j = 1.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc4a-ps-gz) p.46; answer 2 p.46

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-Z` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-Z` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.1.6P (Nested parentheses in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-1-6p/) | (observed) | pf4a exercise 2 p.31; answer 2 p.46 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc4a-ps-gz)) |
| → solves | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/nested-parentheses/) | (observed) | pf4a answer 2 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc4a-ps-gz)) |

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
