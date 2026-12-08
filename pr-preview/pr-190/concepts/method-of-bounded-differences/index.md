# Method of bounded differences

> If changing any one independent input of a function Q changes Q by at most cn, the Doob martingale of Q has bounded increments, so Hoeffding-Azuma gives Pr(Q - E Q >= x) <= exp(-2x^2/sum cn^2). It proves concentration even when E Q is unknown, as for bin packing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/method-of-bounded-differences/

Concept `method-of-bounded-differences`, type technique.

# Method of bounded differences

If changing any one independent input of a function Q changes Q by at most cn, the Doob martingale of Q has bounded increments, so Hoeffding-Azuma gives Pr(Q - E Q >= x) <= exp(-2x^2/sum cn^2). It proves concentration even when E Q is unknown, as for bin packing.

- **Record**: `method-of-bounded-differences` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/method-of-bounded-differences.toml))
- **Type**: technique
- **Aliases**: Lipschitz condition in a coordinate

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5a/mpr/), p. 10 (draft pagination); observed): If Q(x1, ..., xt) satisfies a Lipschitz condition in each coordinate n, |change in Q when xn alone changes| \<= cn, and the Xn are independent, then for the Doob martingale Pr(Y1 + ... + Yt \>= x) \<= exp(-2x^2/(c1^2 + ... + ct^2)).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz) p.10

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5a/mpr/), p. 10 (draft pagination); observed): Empty lists after hashing t objects into m lists change by at most 1 per object, so the number of empty lists exceeds (m - 1)^t/m^(t-1) + sqrt(t ln f(t)) with probability at most 1/f(t)^2, and likewise below.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz) p.10
- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5a/mpr/), p. 11 (draft pagination); observed): Bin packing (NP-complete to evaluate; Garey and Johnson, SICOMP 4 (1975)) of t independent sizes into bins of capacity m satisfies the condition with cn = 1, so the optimum is tightly concentrated around its unknown mean; for identically distributed sizes the means are subadditive, so beta_t/t tends to a limit (answer 2.5-39).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz) p.11 (the example begins p.10)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5a/mpr/), p. 10 (draft pagination); observed): The bin-packing example is due to C. McDiarmid, London Math. Soc. Lecture Notes 141 (1989), 148-188, section 8(a); the Lipschitz name echoes R. Lipschitz, Crelle 63 (1864), 296-308.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz) p.10

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Hoeffding-Azuma inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/hoeffding-azuma-inequality/) | (observed) | pf5a:mpr p.10 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz)): the bound is Hoeffding-Azuma applied to the Doob martingale |
| → requires | [Doob martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/doob-martingale/) | (observed) | pf5a:mpr p.10 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz)): uses the Doob martingale of Q |
| → attributed-to | `person:c-mcdiarmid` (no concept record yet) | (observed) | pf5a:mpr p.10 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz)): McDiarmid 1989 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | broader external class | (observed) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a concentration inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Inequalities; stochastic orderings' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.10: the method of bounded differences through the Doob martingale, with McDiarmid's example and a Lipschitz condition; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`60G42`](https://zbmath.org/classification/?q=cc%3A60G42) Martingales with discrete parameter | related | (observed) | code and label 'Martingales with discrete parameter' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: proved through the Doob martingale; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Martingales with discrete parameter' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.10: the method of bounded differences through the Doob martingale, with McDiarmid's example and a Lipschitz condition; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: used to analyse algorithms' costs; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Analysis of algorithms' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.10: the method of bounded differences through the Doob martingale, with McDiarmid's example and a Lipschitz condition; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probabilistic technique; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.10: the method of bounded differences through the Doob martingale, with McDiarmid's example and a Lipschitz condition; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikidata/) | [`Q113127691`](https://www.wikidata.org/wiki/Q113127691) | close match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'McDiarmid's inequality' is about Q113127691 ('McDiarmid's inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: McDiarmid's inequality is the bounded-differences inequality the method yields; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q113127691 returned as McDiarmid's inequality (enwiki 'McDiarmid's inequality'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.10: the method of bounded differences through the Doob martingale, with McDiarmid's example and a Lipschitz condition; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikipedia/) | `en:McDiarmid's inequality` | close match | (observed) | article title confirmed as the enwiki sitelink of Q113127691 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q113127691 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.10: the method of bounded differences through the Doob martingale, with McDiarmid's example and a Lipschitz condition; match judged agree (match strength remains a classification judgement) |
