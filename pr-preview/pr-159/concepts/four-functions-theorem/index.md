# Four functions theorem

> If four nonnegative sequences satisfy a_j b_k <= c_(j|k) d_(j&k) for all j, k (bitwise or and and of indices), then (sum a)(sum b) <= (sum c)(sum d). Proved by reduction to the two-element case and induction on bits; the source of the FKG inequality.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/concepts/four-functions-theorem/

Concept `four-functions-theorem`, type theorem.

# Four functions theorem

If four nonnegative sequences satisfy a_j b_k <= c_(j|k) d_(j&k) for all j, k (bitwise or and and of indices), then (sum a)(sum b) <= (sum c)(sum d). Proved by reduction to the two-element case and induction on bits; the source of the FKG inequality.

- **Record**: `four-functions-theorem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/four-functions-theorem.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/mpr/exercises/), p. 17 (draft pagination); observed): For nonnegative a, b, c, d indexed by j, k \>= 0: a_j b_k \<= c_(j|k) d_(j&k) for all j, k implies (sum_j a_j)(sum_k b_k) \<= (sum_j c_j)(sum_k d_k), sums possibly infinite.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz) p.17 (exercise 59 (HM30))
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/mpr/exercises/), p. 17 (draft pagination); observed): First the case of two-term sequences, then sequences of length 2^n by induction, then the general case by limits.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz) p.17 (exercise 59(a)-(c))

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [FKG inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/concepts/fkg-inequality/) | (observed) | pf5a:mpr p.36 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz)): answer 61 derives it from the four functions theorem |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/msc2020/) | [`05A20`](https://zbmath.org/classification/?q=cc%3A05A20) Combinatorial inequalities | broader external class | (provisional) | code and label 'Combinatorial inequalities' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a combinatorial inequality on the subset lattice |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/msc2020/) | [`06D99`](https://zbmath.org/classification/?q=cc%3A06D99) Distributive lattices | related | (provisional) | code and label 'Distributive lattices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: stated on the distributive lattice of subsets (bitwise and/or of indices) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | related | (provisional) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: yields the FKG correlation inequality |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/acm-ccs-2012/) | `10002950.10003624.10003625` | broader external class | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a combinatorial inequality |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/wikidata/) | [`Q4695203`](https://www.wikidata.org/wiki/Q4695203) | exact match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Ahlswede–Daykin inequality' is about Q4695203 ('Ahlswede–Daykin inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the Ahlswede–Daykin inequality is the four functions theorem |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/wikipedia/) | `en:Ahlswede–Daykin inequality` | exact match | (provisional) | article title confirmed as the enwiki sitelink of Q4695203 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
