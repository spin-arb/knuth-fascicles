# Theorem 7.2.2.2R (refutation trees for 'no maximal element' need 2^(m-1) - 1 steps)

> The clauses asserting a partial order on {1..m} without a maximal element need exponentially large refutation trees, although a cubic refutation dag exists.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/theorem-7-2-2-2r/

Concept `theorem-7-2-2-2r`, type theorem.

# Theorem 7.2.2.2R (refutation trees for 'no maximal element' need 2^(m-1) - 1 steps)

The clauses asserting a partial order on {1..m} without a maximal element need exponentially large refutation trees, although a cubic refutation dag exists.

- **Record**: `theorem-7-2-2-2r` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-2r.toml))
- **Type**: theorem
- **Aliases**: Theorem R (7.2.2.2)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/), p. 56 (draft pagination); observed): On m^2 variables x_jk ('j \< k'): (~x_jj) irreflexive (99); (~x_ij OR ~x_jk OR x_ik) transitive (100); (x_j1 OR ... OR x_jm) every j has a successor (101). Together: a partial ordering of {1..m} with no maximal element, which is impossible.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz) p.56

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/), p. 56 (draft pagination); observed): Every refutation tree for (99), (100), (101) represents at least 2^(m-1) - 1 resolution steps.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz) p.56
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/), p. 56 (draft pagination); observed): Contrast: the same clauses have a refutation dag of size O(m^3) (G. Stalmarck, Acta Informatica 33 (1996), 277-280), so tree-like resolution (and backtracking) can be exponentially weaker than general resolution.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz) p.56
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/), p. 56 (draft pagination); observed): Prover-Delayer game with Lauria's Delayer strategy: keep an ordered set S = {j1,...,js} of 'small' elements (s = score). Query x_jk: if j = k answer 0; if neither is in S answer '\*' and add j or k to S according to the Prover's choice; if only j is in S answer 1, if only k is in S answer 0; if both are, answer by their order in S. These answers keep (99) and (100) true and no clause of (101) fails before s = m - 2, when one more '\*' is earned: m - 1 points.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz) p.56
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/), p. 56 (draft pagination); observed): Stalmarck's dag: with M_jk = x_j1 OR ... OR x_jk and T_ijk, I_j the axioms, M_im \<\> T_imk = M_i(m-1) OR ~x_mk (102); hyperresolving M_mm with these and then I_m yields M_j(m-1) for 1 \<= j \< m, reducing m to m - 1 with (m-1)^2 + (m-1)m resolutions; finally M_11 \<\> I_1 is empty.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz) p.56

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:thm-R` (no unit record yet) |
| defined | `v4b:7.2.2.2:thm-R` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Resolution refutation (proof of unsatisfiability by resolution)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/resolution-refutation/) | (observed) | pf6a p.56 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz)) |
| → requires | [Resolution (inference rule on clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/resolution-rule/) | (observed) | pf6a p.56 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`03F20`](https://zbmath.org/classification/?q=cc%3A03F20) Complexity of proofs | broader external class | (observed) | code and label 'Complexity of proofs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p56, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/acm-ccs-2012/) | `10003752.10003777.10003785` | broader external class | (observed) | concept 'Theory of computation → Computational complexity and cryptography → Proof complexity' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p56, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q1051925`](https://www.wikidata.org/wiki/Q1051925) | related | (observed) | Wikidata item 'resolution' (in logic, rule of inference), enwiki sitelink en:Resolution_(logic), fetched from Special:EntityData rev 2463938210 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: relation requires:resolution-rule; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'resolution' (in logic, rule of inference), enwiki sitelink Resolution (logic), not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | [`en:Resolution_(logic)`](https://en.wikipedia.org/wiki/Resolution_(logic)) | related | (observed) | enwiki sitelink of Wikidata Q1051925 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: relation requires:resolution-rule; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Resolution (logic)' is an article, not a redirect, with wikibase_item=Q1051925 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
