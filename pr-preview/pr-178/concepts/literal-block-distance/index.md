# Literal block distance (signature of a learned clause)

> The number of trail levels a clause's literals occupy, split into levels with a true literal (p) and levels with only false ones (q); small values predict useful learned clauses.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/literal-block-distance/

Concept `literal-block-distance`, type mathematical-object.

# Literal block distance (signature of a learned clause)

The number of trail levels a clause's literals occupy, split into levels with a true literal (p) and levels with only false ones (q); small values predict useful learned clauses.

- **Record**: `literal-block-distance` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/literal-block-distance.toml))
- **Type**: mathematical-object
- **Aliases**: LBD, glue level, signature (p,q)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 72 (draft pagination); observed): If every literal of C = l1 OR ... OR lr is assigned on the trail, group them by level: p levels contain at least one true l_j, q levels contain only false ones. (p,q) is C's signature and p + q its literal block distance.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.72
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 72 (draft pagination); observed): Each trail level is a block of related variables, so a long clause whose literals lie on one or two levels can be more useful than a short one spread over three or more (G. Audemard and L. Simon, IJCAI 21 (2009), 399-404).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.72
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 73 (draft pagination); observed): Ranking: (p,q) is preferable to (p',q') if p \<= p' and q \<= q' (not both equal); also, for equal p + q, smaller p, since a clause cannot force anything until literals from at least p + 1 levels change sign.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.73

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 73 (draft pagination); observed): Signatures need every variable assigned: perform a 'full run' that, instead of resolving each conflict immediately, keeps propagating and deciding until every variable is on some level, resolving the conflicts afterwards (A. Goultiaeva and F. Bacchus, LNCS 7317 (2012), 30-43); the VAL fields then pass into OVAL, keeping each block's relationships.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.73

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 73 (draft pagination); observed): waerden(3,10;97), 6240 purgeable clauses tabulated by (p,q) against those later used: e.g. 536 clauses had p = q = 3 and only 86 of them proved useful; small (p,q) raises the useful fraction (Fig. 50).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.73

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/), p. 73 (draft pagination); observed): The first clause learned in the author's waerden(3,10;97) run, (122), has signature (3,1) with respect to the trail at purge time, read off the VAL fields of its literals.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz) p.73

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Purging learned clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/clause-purging/) | (observed) | pf6a p.72 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Purging learned clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/clause-purging/) | (observed) | pf6a p.72-74 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p72, match agreed |
