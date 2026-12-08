# Algorithm 7.2.1.6O (Oriented forests)

> Generates all n-node oriented forests (all (n+1)-node rooted trees) as canonical parent-pointer sequences in decreasing lexicographic order of level codes, by decrementing the last nonzero level and cloning the subtree above it (Beyer and Hedetniemi 1980).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/algorithm-7-2-1-6o/

Concept `algorithm-7-2-1-6o`, type algorithm.

# Algorithm 7.2.1.6O (Oriented forests)

Generates all n-node oriented forests (all (n+1)-node rooted trees) as canonical parent-pointer sequences in decreasing lexicographic order of level codes, by decrementing the last nonzero level and cloning the subtree above it (Beyer and Hedetniemi 1980).

- **Record**: `algorithm-7-2-1-6o` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6o.toml))
- **Type**: algorithm
- **Aliases**: Algorithm O (7.2.1.6), Beyer-Hedetniemi algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf4a/7.2.1.6/), p. 22 (draft pagination); observed): Visits every n-node oriented forest exactly once as the parent pointers p1...pn of its canonical ordered representative in preorder; node 0 as a common root gives all (n+1)-node oriented trees.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc4a-ps-gz) p.22; R: counts A000081(n+1) for n <= 9

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf4a/7.2.1.6/), p. 21 (draft pagination); observed): Level-code view: with c_k the last positive level and j = p_k, the successor lowers c_k and refills c_k...c_n with the first n+1-k terms of the periodic sequence (c_j...c_{k-1})^infinity, i.e. moves k out of j's family and clones j's subtree as new right siblings as often as fits (any prefix of a canonical sequence is canonical). Example tail 3000000000 after 2344343 becomes 2344343234.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc4a-ps-gz) p.21; pp.21-22
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf4a/7.2.1.6/), p. 22 (draft pagination); observed): Pointer view: easy case p_n \> 0 sets p_n to its grandparent; otherwise take the largest k \< n with p_k != 0, d = k - p_k, and copy pointers forward with offset d (p_k \<- p_{k-d} + d, or p_j when p_{k-d} = p_j).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc4a-ps-gz) p.22; steps O3-O5
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf4a/7.2.1.6/), p. 22 (draft pagination); observed): Operative form: p_k \<- k-1 for 0 \<= k \<= n (p_0 = -1 serves as a nonzero sentinel). After each visit: if p_n \> 0 then p_n \<- p_{p_n}; otherwise find the largest k \< n with p_k != 0, stop if k = 0, set j \<- p_k, d \<- k - j, and for k, k+1, ..., n in turn set p_k \<- p_j if p_{k-d} = p_j, else p_k \<- p_{k-d} + d.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc4a-ps-gz) p.22; steps O1-O5; readback R2

### Cost and measurements

- **cost** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf4a/7.2.1.6/), p. 22 (draft pagination); observed): The loops of O4 and O5 are short on average (exercise 88); how often O5 sets p_k \<- p_j is open (exercise 89, rated M46).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc4a-ps-gz) p.22; exercises 88-89 p.40

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-O` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-O` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Oriented forests and trees (unordered rooted)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/oriented-forest/) | (observed) | pf4a p.22 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | broader external class | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree-with-note ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
