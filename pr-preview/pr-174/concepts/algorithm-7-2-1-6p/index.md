# Algorithm 7.2.1.6P (Nested parentheses in lexicographic order)

> Lists all C_n nested strings of n parenthesis pairs in lexicographic order (')' < '('), changing on average only about a third of a pair per step beyond a trivial swap; refinements by I. Semba (1981).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-1-6p/

Concept `algorithm-7-2-1-6p`, type algorithm.

# Algorithm 7.2.1.6P (Nested parentheses in lexicographic order)

Lists all C_n nested strings of n parenthesis pairs in lexicographic order (')' < '('), changing on average only about a third of a pair per step beyond a trivial swap; refinements by I. Semba (1981).

- **Record**: `algorithm-7-2-1-6p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6p.toml))
- **Type**: algorithm
- **Aliases**: Algorithm P (7.2.1.6)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/), p. 3 (draft pagination); observed): Input n \>= 2; visits every properly nested a1...a2n exactly once, in lexicographic order with ')' treated as smaller than '('.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz) p.3

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/), p. 3 (draft pagination); observed): Recursive picture A_pq = ) A_p(q-1), ( A_(p-1)q: the successor scans from the right for a tail of the form ) (^{p+1} )^q and replaces it by ( )^{q+1-p} ( ) ... ( ); the easy case (p = 0) is a single swap of a_m with a_{m-1}, otherwise a short loop restores trailing '()' pairs.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz) p.3; eq. (5); R: n <= 8
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/), p. 31 (draft pagination); observed): Variants: exercise 2 (Algorithm Z, after S. Zaks 1980) generates the index codes z1...zn directly; exercise 20(b) (Algorithm T) generates ternary trees the same way.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz) p.31; exercises 2, 20 p.31-32
- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/), p. 11 (draft pagination); observed): Its recursion tree (25) has C_pq leaves below node pq; the inversion-table column of Table 1 numbers the leaves in Dewey-decimal fashion, and a worm crawling between leaves changes h coordinates when h pairs are reset.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz) p.11; eqs. (25)-(27)
- **invariant** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/), p. 3 (draft pagination); observed): At each visit a_m = '(' and a_k = ')' for m \< k \<= 2n, i.e. m marks the rightmost '('.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz) p.3; step P2

### Cost and measurements

- **cost** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/), p. 10 (draft pagination); observed): The easy case occurs with probability (C_n - C_{n-1})/C_n ~ 3/4; the inner loop of step P4 runs C_{n-1} + ... + C_1 = (C_n/3)(1 + 2/n + O(n^-2)) times in all, about 1/3 per visit.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz) p.10; eqs. (17), (20)

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-P` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-P` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/nested-parentheses/) | (observed) | pf4a p.3 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz)) |
| → analyses | [Catalan numbers C_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/catalan-number/) | (observed) | pf4a p.10 eq. (20) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz)) |
| ← has variant | [Algorithm 7.2.1.6T (Ternary tree preorder codes, answer 20)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-1-6t/) | (observed) | pf4a answer 20 p.49 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz)) |
| ← has variant | [Algorithm 7.2.1.6X (Christmas tree row ends, answer 77)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-1-6x/) | (observed) | pf4a p.19: 'a method analogous to Algorithm P' ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz)) |
| ← has variant | [Algorithm 7.2.1.6Z (Index codes of nested parentheses, answer 2)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-1-6z/) | (observed) | pf4a exercise 2 p.31; answer 2 p.46 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f4.textxt:9`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f4-textxt-9) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f4/) | p. 5, line 4 | algorithm | Adds a parenthetical note that a_0 serves as a sentinel in step P4 (draft page 2 sets a_0 in step P1). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (observed) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
