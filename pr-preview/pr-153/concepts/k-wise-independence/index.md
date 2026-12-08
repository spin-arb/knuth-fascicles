# Independence and k-wise independence of random variables

> Random variables are independent when their joint probabilities factor; a system is k-wise independent when every k of its variables are independent. (k+1)-wise independence implies k-wise but not conversely; events are independent when their indicator variables are.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/concepts/k-wise-independence/

Concept `k-wise-independence`, type mathematical-object.

# Independence and k-wise independence of random variables

Random variables are independent when their joint probabilities factor; a system is k-wise independent when every k of its variables are independent. (k+1)-wise independence implies k-wise but not conversely; events are independent when their indicator variables are.

- **Record**: `k-wise-independence` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/k-wise-independence.toml))
- **Type**: mathematical-object
- **Aliases**: pairwise independence, independent random variables, independent events

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/pf5a/mpr/), p. 1 (draft pagination); observed): X1, ..., Xk are independent if Pr(X1 = x1 and ... and Xk = xk) = Pr(X1 = x1) ... Pr(Xk = xk) for all (x1, ..., xk); a system of n variables is k-wise independent if no k of them are dependent.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc5a-ps-gz) p.1

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/pf5a/mpr/), p. 1 (draft pagination); observed): Pairwise independence does not imply that three variables are independent (exercise 6); k-wise independence does not imply (k+1)-wise independence, but (k+1)-wise does imply k-wise.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc5a-ps-gz) p.1
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/pf5a/mpr/), p. 2 (draft pagination); observed): Events A1, ..., Ak are independent (their indicators are) if and only if Pr(intersection of Aj, j in J) = product of Pr(Aj), j in J, for every J subset of {1..k} (exercise 20); A and B are independent iff Pr(A | B) = Pr(A).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc5a-ps-gz) p.2

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/pf5a/mpr/), p. 1 (draft pagination); observed): The top and bottom cards of a shuffled pack are not independent: Pr(T = t and B = b) differs from 1/52^2 for every t and b.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc5a-ps-gz) p.1

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Random variable](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/concepts/random-variable/) | (observed) | pf5a:mpr p.1 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc5a-ps-gz)): defined on random variables |
| → requires | [Conditional probability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/concepts/conditional-probability/) | (observed) | pf5a:mpr p.2 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc5a-ps-gz)): characterised through Pr(A \| B) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/msc2020/) | [`60A05`](https://zbmath.org/classification/?q=cc%3A60A05) Axioms; other general questions in probability | broader external class | (provisional) | code and label 'Axioms; other general questions in probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: independence is a foundational notion of probability |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | related | (provisional) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: k-wise independence is used to derandomise or cheapen randomized algorithms |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/acm-ccs-2012/) | `10003752.10010061.10010062` | related | (provisional) | concept 'Theory of computation → Randomness, geometry and discrete structures → Pseudorandomness and derandomization' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: limited independence is a standard derandomisation tool |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/wikidata/) | [`Q625303`](https://www.wikidata.org/wiki/Q625303) | broader external class | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Independence (probability theory)' is about Q625303 ('independent events') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article treats independence in general; the record adds k-wise independence |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/wikipedia/) | `en:Independence (probability theory)` | broader external class | (provisional) | article title confirmed as the enwiki sitelink of Q625303 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/wikidata/) | [`Q17104952`](https://www.wikidata.org/wiki/Q17104952) | narrower external class | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Pairwise independence' is about Q17104952 ('pairwise independence') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: pairwise independence is the record's k = 2 case (an alias of the record) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/wikipedia/) | `en:Pairwise independence` | narrower external class | (provisional) | article title confirmed as the enwiki sitelink of Q17104952 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
