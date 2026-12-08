# Markov's inequality

> If f is nonnegative and at least s > 0 on a set S, then Pr(X in S) <= E f(X)/s; the general form of the basic tail bound of Section 1.2.10, from which Chebyshev's inequality and exponential (f = e^(ax)) bounds follow by choosing f.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/markovs-inequality/

Concept `markovs-inequality`, type theorem.

# Markov's inequality

If f is nonnegative and at least s > 0 on a set S, then Pr(X in S) <= E f(X)/s; the general form of the basic tail bound of Section 1.2.10, from which Chebyshev's inequality and exponential (f = e^(ax)) bounds follow by choosing f.

- **Record**: `markovs-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/markovs-inequality.toml))
- **Type**: theorem
- **Aliases**: Pr(X in S) <= E f(X)/s

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5a/mpr/), p. 4 (draft pagination); observed): Pr(X in S) \<= E f(X)/s whenever f \>= 0 everywhere and f(x) \>= s \> 0 on S (both sides existing); with f(x) = |x|, Pr(|X| \>= m) \<= E|X|/m for m \> 0.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5a-ps-gz) p.4
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5a/mpr/), p. 4 (draft pagination); observed): E f(X) \>= Pr(X in S) s + Pr(X not in S) 0.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5a-ps-gz) p.4

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5a/mpr/), p. 4 (draft pagination); observed): Named because A. A. Markov treated f(x) = |x|^a in Izvestiya Imp. Akad. Nauk (6) 1 (1907), 707-716.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5a-ps-gz) p.4

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:a-a-markov` (no concept record yet) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5a-ps-gz)): Markov 1907 |
| ← specialised by | [Chebyshev's inequality (Bienaymé-Chebyshev)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/chebyshevs-inequality/) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5a-ps-gz)): the case f(x) = (x - E X)^2 |
| ← specialised by | [First moment principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/first-moment-principle/) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5a-ps-gz)): the integer-valued case of the general tail bound |
| ← required by | [Hoeffding-Azuma inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/hoeffding-azuma-inequality/) | (observed) | pf5a:mpr p.20 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5a-ps-gz)): exercise 90(a) is Markov's inequality with f = e^(tx) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | broader external class | (observed) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a probability inequality; 60E15's scope is inequalities in probability; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Inequalities; stochastic orderings' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: Markov's inequality Pr(X in S) <= E f(X)/s; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probability inequality; CCS has no finer class for inequalities; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: Markov's inequality Pr(X in S) <= E f(X)/s; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q842436`](https://www.wikidata.org/wiki/Q842436) | exact match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Markov's inequality' is about Q842436 ('Markov's inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q842436 returned as Markov's inequality (enwiki 'Markov's inequality'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: Markov's inequality Pr(X in S) <= E f(X)/s; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | `en:Markov's inequality` | exact match | (observed) | article title confirmed as the enwiki sitelink of Q842436 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q842436 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: Markov's inequality Pr(X in S) <= E f(X)/s; match judged agree (match strength remains a classification judgement) |
