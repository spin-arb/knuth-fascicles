# Algorithm 7.2.1.1H (Loopless reflected mixed-radix Gray generation)

> Visits all mixed-radix n-tuples in reflected Gray order, changing one component by +-1 per step, looplessly with focus pointers and direction bits. Heading at pf2a p.20 = v4f2 p.20.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/algorithm-7-2-1-1h/

Concept `algorithm-7-2-1-1h`, type algorithm.

# Algorithm 7.2.1.1H (Loopless reflected mixed-radix Gray generation)

Visits all mixed-radix n-tuples in reflected Gray order, changing one component by +-1 per step, looplessly with focus pointers and direction bits. Heading at pf2a p.20 = v4f2 p.20.

- **Record**: `algorithm-7-2-1-1h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-1h.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1:alg-H` (no unit record yet) |
| defined | `pf2a:7.2.1.1:alg-H` (no unit record yet) |
| defined | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4a/7.2.1.1/) |
| occurs | `v4f2:p20:l7` (no unit record yet) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf2a/7.2.1.1/) |
| defines (unit record) | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Algorithm 7.2.1.1L (Loopless Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/algorithm-7-2-1-1l/) | (provisional) | pf2a p.20 = v4f2 p.20 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): the case m_j = 2 is Gray binary |
| → implements | [Focus pointers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/focus-pointers/) | (observed) | pf2a p.20 = v4f2 p.20 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) line 7 |
| → implements | [Loopless generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/loopless-generation/) | (observed) | pf2a p.20 = v4f2 p.20 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← generalised by | [Algorithm 7.2.1.1K (Loopless reflected subforest generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/algorithm-7-2-1-1k/) | (observed) | pf2a p.20 = v4f2 p.20 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): introduced as a generalization of Algorithm H; nonbranching forests give mixed-radix tuples |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:25`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-25) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 20, line 7 | wording | coordinate becomes "component" in the introduction to Algorithm H and its focus pointers. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/wikidata/) | [`Q6675889`](https://www.wikidata.org/wiki/Q6675889) | broader external class | (observed) | Wikidata item 'loopless algorithm' (imperative algorithm that generates successive combinatorial objects in constant time and the first object in linear time), enwiki sitelink en:Loopless_algorithm, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's label and summary call the generator loopless; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/wikipedia/) | [`en:Loopless_algorithm`](https://en.wikipedia.org/wiki/Loopless_algorithm) | broader external class | (observed) | enwiki sitelink of Wikidata Q6675889 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's label and summary call the generator loopless; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
