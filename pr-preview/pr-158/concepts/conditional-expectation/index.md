# Conditional expectation

> Expectation restricted to the world where an event holds, E(X | A); and, given another random variable Y, the random variable E(X | Y) whose value at w averages X over the atomic events where Y takes the value Y(w). The identity E X = E(E(X | Y)) is MPR's workhorse and the base of the martingale def

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/conditional-expectation/

Concept `conditional-expectation`, type mathematical-object.

# Conditional expectation

Expectation restricted to the world where an event holds, E(X | A); and, given another random variable Y, the random variable E(X | Y) whose value at w averages X over the atomic events where Y takes the value Y(w). The identity E X = E(E(X | Y)) is MPR's workhorse and the base of the martingale definitions.

- **Record**: `conditional-expectation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/conditional-expectation.toml))
- **Type**: mathematical-object
- **Aliases**: E(X | Y), E(X | A)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 2 (draft pagination); observed): E(X | A) = sum over w in A of X(w) Pr(w)/Pr(A) = sum over x of x Pr(X = x and A)/Pr(A); if Pr(A) = 0, E(X | A) is E X.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.2 (definition begins p.2, the Pr(A) = 0 convention p.3)
- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 3 (draft pagination); observed): E(X | Y) is itself a random variable: at w it is the average of X(w') over the w' with Y(w') = Y(w); likewise for E(X | Y1, ..., Yr). For Boolean Y it does not mean E(X | Y = 1), a misreading the text warns against.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.3

### Results

- **formula** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 3 (draft pagination); observed): E X = sum over y of E(X | Y = y) Pr(Y = y), written compactly as E X = E(E(X | Y)).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.3

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 3 (draft pagination); observed): For a uniformly random bit vector X1...Xn of weight m: E(X2 | X1) = (m - X1)/(n - 1), and E(Xk | X1, ..., X(k-1)) = (m - nu(X1...X(k-1)))/(n + 1 - k) for 1 \<= k \<= n.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.3

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Conditional probability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/conditional-probability/) | (observed) | pf5a:mpr p.2 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): built from conditional probabilities |
| → requires | [Random variable](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/random-variable/) | (observed) | pf5a:mpr p.3 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): E(X \| Y) is a random variable |
| ← required by | [Conditional expectation inequality (Ross)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/conditional-expectation-inequality/) | (observed) | pf5a:mpr p.5 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): stated with E(X \| Xj = 1) |
| ← required by | [Doob martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/doob-martingale/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): defined by E(Q \| X0, ..., Xn) |
| ← required by | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/martingale/) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): defined by conditional expectations |
| ← required by | [Second moment principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/second-moment-principle/) | (observed) | pf5a:mpr p.5 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): proof by conditioning on X > 0 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/msc2020/) | [`60A05`](https://zbmath.org/classification/?q=cc%3A60A05) Axioms; other general questions in probability | broader external class | (provisional) | code and label 'Axioms; other general questions in probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a foundational construction; MPR defines it on discrete spaces |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/msc2020/) | [`60G42`](https://zbmath.org/classification/?q=cc%3A60G42) Martingales with discrete parameter | related | (provisional) | code and label 'Martingales with discrete parameter' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: MPR introduces E(X\|Y) chiefly to define martingales |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: basic notion in the CCS probability subtree |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/wikidata/) | [`Q772232`](https://www.wikidata.org/wiki/Q772232) | close match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Conditional expectation' is about Q772232 ('conditional expectation') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: same notion; MPR's is the discrete case |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/wikipedia/) | `en:Conditional expectation` | close match | (provisional) | article title confirmed as the enwiki sitelink of Q772232 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
