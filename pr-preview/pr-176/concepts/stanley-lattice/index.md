# Stanley lattice of forests

> Order n-node forests by componentwise comparison of depth codes c1...cn; meet and join are componentwise min and max, the lattice is distributive, and its maximal chains are counted by standard Young tableaux of staircase shape.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/stanley-lattice/

Concept `stanley-lattice`, type mathematical-object.

# Stanley lattice of forests

Order n-node forests by componentwise comparison of depth codes c1...cn; meet and join are componentwise min and max, the lattice is distributive, and its maximal chains are counted by standard Young tableaux of staircase shape.

- **Record**: `stanley-lattice` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/stanley-lattice.toml))
- **Type**: mathematical-object
- **Aliases**: depth-coordinate order

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/exercises/), p. 34 (draft pagination); observed): F \<= F' iff c_j \<= c'_j for all j (c the preorder depth code); valid codes are exactly c1 = 0 and c_j \<= c_{j-1} + 1.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.34; exercise 28 p.34; answer 28; Fig. 41

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/exercises/), p. 34 (draft pagination); observed): Meet and join are min(c_j, c'_j) and max(c_j, c'_j) componentwise, so the order is a distributive lattice; its elements are the order ideals of a triangular grid poset with sides n-2 (answer 28).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.34; exercise 28 p.34; answer 28
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/exercises/), p. 36 (draft pagination); observed): Exercise 34 (R. P. Stanley): the number of maximal chains is (n(n-1)/2)! / (1^{n-1} 3^{n-2} ... (2n-5)^2 (2n-3)^1), because each bottom-to-top covering path is a Young tableau of staircase shape (n-1, n-2, ..., 1) and the hook formula applies.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.36; exercise 34 p.36; answer 34

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/nested-parentheses/) | (observed) | pf4a eq. (10)-(11): depth codes c ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:30`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f3-textxt-30) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f3/) | p. 36, line 4 | history | Adds the source of the twelvefold table: a lecture series by Gian-Carlo Rota. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`06D05`](https://zbmath.org/classification/?q=cc%3A06D05) Structure and representation theory of distributive lattices | broader external class | (observed) | code and label 'Structure and representation theory of distributive lattices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`06A07`](https://zbmath.org/classification/?q=cc%3A06A07) Combinatorics of partially ordered sets | related | (observed) | code and label 'Combinatorics of partially ordered sets' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
