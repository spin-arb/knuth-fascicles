# Balanced Gray cycle

> A Gray cycle whose transition counts (how often each coordinate changes) are as nearly equal as possible; Theorem D and Corollary B of 7.2.1.1 show balanced n-bit cycles exist, after Tootill's 4-bit example, and err4f2 adds the title to exercise 51 and an explicit proof with the Bakos-Adam-Pollak hi

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/balanced-gray-code/

Concept `balanced-gray-code`, type mathematical-object.

# Balanced Gray cycle

A Gray cycle whose transition counts (how often each coordinate changes) are as nearly equal as possible; Theorem D and Corollary B of 7.2.1.1 show balanced n-bit cycles exist, after Tootill's 4-bit example, and err4f2 adds the title to exercise 51 and an explicit proof with the Bakos-Adam-Pollak history to answer 51.

- **Record**: `balanced-gray-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/balanced-gray-code.toml))
- **Type**: mathematical-object
- **Aliases**: balanced Gray code

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f2/7.2.1.1/) |
| defined | `pf2a:7.2.1.1:thm-D` (no unit record yet) |
| defined | `pf2a:7.2.1.1:cor-B` (no unit record yet) |
| defined | `v4a:7.2.1.1:thm-D` (no unit record yet) |
| defined | `v4a:7.2.1.1:cor-B` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ex-51` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-51` (no unit record yet) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf2a/7.2.1.1/) |
| defines (unit record) | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4a/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Gray cycle (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/gray-cycle/) | (observed) | pf2a p.14 = v4f2 p.14 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Tootill's cycle and Theorem D |
| → requires | [Gray cycle (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/gray-cycle/) | (observed) | pf2a p.14 = v4f2 p.14 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:91`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err4f2-textxt-91) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f2/) | p. 85, replacement for answer 51 | new-text | Answer 51 replaced by an explicit proof of Corollary B via Theorem D, with the history of balanced Gray codes (Bakos 1950s, Adam 1968, Pollak, Robinson and Cohn 1981). | (observed) |
| [`err4f2.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err4f2-textxt-39) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f2/) | p. 33, line 1 of exercise 51 | exercise | Exercise 51 (completing the proof of Corollary B) gains the title "Balanced Gray cycles". | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-corrections-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/crosswalk/prefascicle-corrections-second-reader/) | `research/crosswalk/prefascicle-corrections-second-reader/` | 5 observation, 1 negative | 2 |
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/wikipedia/) | [`en:Gray_code#Balanced_Gray_code`](https://en.wikipedia.org/wiki/Gray_code#Balanced_Gray_code) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) en:Balanced_Gray_code redirects to this section; match strength is a classification judgement; second reading 2026-12-08: agree, page checked, section anchor not checked (Wikipedia parse API refused this client) ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) article 'Gray code' heading or anchor 'Balanced Gray code' found in its raw wikitext (rev 1390039053, sha256 0bc7b3f2f240…, 2026-12-08; [`research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv)); read on pf2a ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc2a-ps-gz), sha256 461aa5bc…, digest checked) p.14: the anchor is the heading 'Balanced Gray code' in the raw wikitext and en:Balanced_Gray_code redirects to it; the section defines balance by transition counts, as Theorem D and Corollary B (p.14) do; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05C45 'Eulerian and Hamiltonian graphs'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/wikidata/) | [`Q332772`](https://www.wikidata.org/wiki/Q332772) | broader external class | (observed) | Wikidata item 'Gray code' (ordering of binary strings such that subsequent strings differ only in one bit), enwiki sitelink en:Gray_code, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's Wikipedia facet is a section of en:Gray_code; the item is the whole Gray code concept, of which a balanced Gray cycle is one kind; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
