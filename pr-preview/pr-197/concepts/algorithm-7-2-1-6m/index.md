# Algorithm 7.2.1.6M (Pruning and grafting, answer 25)

> Answer to exercise 25: the third 'very nice' Gray code for trees: all preorder link tables with exactly two links changing per step (one becomes zero, another nonzero), making node n a child of n-1 at both ends of each sublist; about 40% slower than Algorithm L in control overhead.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-2-1-6m/

Concept `algorithm-7-2-1-6m`, type algorithm.

# Algorithm 7.2.1.6M (Pruning and grafting, answer 25)

Answer to exercise 25: the third 'very nice' Gray code for trees: all preorder link tables with exactly two links changing per step (one becomes zero, another nonzero), making node n a child of n-1 at both ends of each sublist; about 40% slower than Algorithm L in control overhead.

- **Record**: `algorithm-7-2-1-6m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6m.toml))
- **Type**: algorithm
- **Aliases**: Algorithm M (7.2.1.6, answer 25), prune-and-graft Gray code

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/7.2.1.6/), p. 9 (draft pagination); observed): Visits all n-node binary trees in Algorithm B's preorder representation, consecutive ones differing in exactly two links (one link set to zero, one set nonzero).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc4a-ps-gz) p.9; pp.8-9; exercise 25 p.33

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/7.2.1.6/exercises/), p. 50 (draft pagination); observed): Extend each (n-1)-node tree into a list of n-node trees beginning and ending with n as a child of n-1; parent links p_j, left-sibling-or-wraparound links s_j and directions o_j steer node j down through its left siblings and back up ('transfer down/up').
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc4a-ps-gz) p.50; answer 25 p.50

### Cost and measurements

- **cost** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/7.2.1.6/), p. 9 (draft pagination); observed): About 40% more time than Algorithm L once the cost of deciding which links to change is included.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc4a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-M` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-M` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.1.6L (Linked binary trees by rotations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-2-1-6l/) | (observed) | pf4a p.8-9 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc4a-ps-gz)) |
| → solves | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/nested-parentheses/) | (observed) | pf4a p.9: all n-node forests ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
