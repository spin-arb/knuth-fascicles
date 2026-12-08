# Theorem 7.2.2.3R (path consistency makes CRC CSPs backtrack-free)

> If a satisfiable CSP has only CRC constraints, the matrices obtained by making it path consistent satisfy the hypotheses of Lemma 7.2.2.3R, so a solution follows without backtracking.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/theorem-7-2-2-3r/

Concept `theorem-7-2-2-3r`, type theorem.

# Theorem 7.2.2.3R (path consistency makes CRC CSPs backtrack-free)

If a satisfiable CSP has only CRC constraints, the matrices obtained by making it path consistent satisfy the hypotheses of Lemma 7.2.2.3R, so a solution follows without backtracking.

- **Record**: `theorem-7-2-2-3r` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-3r.toml))
- **Type**: theorem
- **Aliases**: Theorem R (Section 7.2.2.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 85 (draft pagination); observed): For a satisfiable CSP with only CRC constraints, the path consistent matrices meet Lemma R's hypotheses (proof: exercise 382, via the median characterisation of exercise 381).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.85

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 85 (draft pagination); observed): On the balanced ternary domain {-,0,+}, variables u, v, u', v' with 'u\<0 or v\<0', 'u'\<0 or v'\<0', u' = u, v' = v: every constraint is implicational and CRC; the problem is domain consistent but not path consistent; after path consistency, removing 0 from every domain makes Lemma R apply.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.85

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 85 (draft pagination); observed): In Volume 4 Fascicle 7 Knuth corrected the statement (all-zero rows and columns must also be deleted after path consistency) and replaced the example paragraph after the proof by a different worked example.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.85; err4f7.textxt:54, err4f7.textxt:55 ([`inventory/errata/err4f7.textxt/p1-112.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f7.textxt/p1-112.tsv))

## Where it is treated

| How | Section |
|---|---|
| defined | `pf7a:7.2.2.3:thm-R` (no unit record yet) |
| defined | `v4f7:7.2.2.3:thm-R` (no unit record yet) |
| defines (unit record) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Connected row convex (CRC) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/connected-row-convex-constraint/) | (observed) | pf7a p.85 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| → requires | [Lemma 7.2.2.3R (row convex path consistent binary CSPs extend greedily)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/lemma-7-2-2-3r/) | (observed) | pf7a p.85 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| → requires | [Path consistency](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/path-consistency/) | (observed) | pf7a p.85 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Connected row convex (CRC) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/connected-row-convex-constraint/) | (observed) | pf7a p.85 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | broader external class | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.85: tractability of CRC constraint networks; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Analysis of algorithms and problem complexity' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.85: after path consistency, satisfiable CRC CSPs meet Lemma R's hypotheses, so a solution follows without backtracking in polynomial time; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q3407510`](https://www.wikidata.org/wiki/Q3407510) | related | (provisional) | Wikidata item 'local consistency' (no English description), enwiki sitelink en:Local_consistency, fetched from Special:EntityData rev 2577669908 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the theorem enforces path consistency, one of the item's local consistency conditions |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Local_consistency`](https://en.wikipedia.org/wiki/Local_consistency) | related | (provisional) | enwiki sitelink of Wikidata Q3407510 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the theorem enforces path consistency, one of the item's local consistency conditions |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
