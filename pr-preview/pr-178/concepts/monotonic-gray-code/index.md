# Monotonic Gray path

> A binary Gray path whose weights never fall back by more than one level: nu(v_k) <= nu(v_{k+2}) throughout (Eq. (31)); Savage and Winkler's construction appears in exercises 73-74, and err4f2 corrects answer 74's distance estimate and renames the steps of answer 73's algorithm.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/monotonic-gray-code/

Concept `monotonic-gray-code`, type mathematical-object.

# Monotonic Gray path

A binary Gray path whose weights never fall back by more than one level: nu(v_k) <= nu(v_{k+2}) throughout (Eq. (31)); Savage and Winkler's construction appears in exercises 73-74, and err4f2 corrects answer 74's distance estimate and renames the steps of answer 73's algorithm.

- **Record**: `monotonic-gray-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/monotonic-gray-code.toml))
- **Type**: mathematical-object
- **Aliases**: monotonic Gray code

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f2/7.2.1.1/) |
| defined | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf2a/7.2.1.1/) |
| defined | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4a/7.2.1.1/) |
| occurs | `v4f2:7.2.1.1:ans-73` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-74` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Gray path (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/gray-path/) | (observed) | pf2a p.15 = v4f2 p.15 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): the most important Gray paths that are not cycles |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:170`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#all4a-pre-ps-gz-170) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4a/) | p. 315, rewording of exercise 74 | new-exercise | Exercise 74 is reworded as [HM25] (Savage and Winkler): adjacent n-cube vertices are at most O(2^n/sqrt n) apart in a monotonic Gray code. | (observed) |
| [`all4a-pre.ps.gz:416`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#all4a-pre-ps-gz-416) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4a/) | p. 735, new answer 56 | answer | A new answer 56 reports the resolution of the middle levels conjecture, describing Gray paths through middle-weight strings by a shifted delta sequence and citing Mutze and others (2016-2021); exercise 56's rating changed from M49 to M41. | (observed) |
| [`err4f2.textxt:96`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#err4f2-textxt-96) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f2/) | p. 89, in answer 73 | notation | Answer 73's monotonic Gray code construction has steps renamed R1-R5 to X1-X5 and S1-S10 to Y1-Y10 (Algorithm S becomes Algorithm Y). | (observed) |
| [`err4f2.textxt:97`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/errata/#err4f2-textxt-97) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f2/) | p. 89, line 4 of answer 74 | math | Answer 74 (Savage-Winkler distances in monotonic Gray codes): estimate 3*2^n/sqrt(2 pi n) corrected to 3*2^{n+1}/sqrt(2 pi n). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-corrections-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/prefascicle-corrections-second-reader/) | `research/crosswalk/prefascicle-corrections-second-reader/` | 5 observation, 1 negative | 2 |
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/wikipedia/) | [`en:Gray_code#Monotonic_Gray_codes`](https://en.wikipedia.org/wiki/Gray_code#Monotonic_Gray_codes) | exact match | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) en:Monotonic_Gray_code redirects to this section; match strength is a classification judgement; second reading 2026-12-08: agree, page checked, section anchor not checked (Wikipedia parse API refused this client) ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) article 'Gray code' heading or anchor 'Monotonic Gray code' NOT found in its raw wikitext (rev 1390039053, sha256 0bc7b3f2f240…, 2026-12-08; [`research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv)); read on pf2a ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc2a-ps-gz), sha256 461aa5bc…, digest checked) p.15: code corrected from en:Gray_code#Monotonic_Gray_code to en:Gray_code#Monotonic_Gray_codes (article 'Gray code' heading or anchor 'Monotonic Gray codes' found in its raw wikitext (rev 1390039053, sha256 0bc7b3f2f240…, 2026-12-08; [`research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv))): the section heading in the raw wikitext is 'Monotonic Gray codes' (plural) and carries no anchor 'Monotonic Gray code'; en:Monotonic_Gray_code redirects to the singular anchor and is tagged 'Broken anchor' on Wikipedia; the section's definition (weights pass through two adjacent levels) matches (31) on p.15, so exactMatch is kept and the code corrected to the live anchor; kept provisional (one reader for this correction) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05C45 'Eulerian and Hamiltonian graphs'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/wikidata/) | [`Q332772`](https://www.wikidata.org/wiki/Q332772) | broader external class | (observed) | Wikidata item 'Gray code' (ordering of binary strings such that subsequent strings differ only in one bit), enwiki sitelink en:Gray_code, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's Wikipedia facet is a section of en:Gray_code; the item is the whole Gray code concept; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
