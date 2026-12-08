# Focus pointers

> An array f_0..f_n by which a loopless Gray generator finds, in constant time, the next coordinate to change; the pointers encode the binary counter implicitly through invariant relations (pf2a p.10) and drive Algorithms L, H and K.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/focus-pointers/

Concept `focus-pointers`, type technique.

# Focus pointers

An array f_0..f_n by which a loopless Gray generator finds, in constant time, the next coordinate to change; the pointers encode the binary counter implicitly through invariant relations (pf2a p.10) and drive Algorithms L, H and K.

- **Record**: `focus-pointers` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/focus-pointers.toml))
- **Type**: technique

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f2/7.2.1.1/) |
| defined | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf2a/7.2.1.1/) |
| occurs | `pf2a:7.2.1.1:alg-L` (no unit record yet) |
| occurs | `pf2a:7.2.1.1:alg-H` (no unit record yet) |
| occurs | `pf2a:7.2.1.1:alg-K` (no unit record yet) |
| occurs | `v4a:7.2.1.1:alg-L` (no unit record yet) |
| occurs | `v4a:7.2.1.1:alg-H` (no unit record yet) |
| occurs | `v4a:7.2.1.1:alg-K` (no unit record yet) |
| occurs | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf4a/7.2.1.6/) |
| uses (unit record) | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4a/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Loopless generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/loopless-generation/) | (provisional) | pf2a p.10 = v4f2 p.10 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← implemented by | [Algorithm 7.2.1.1H (Loopless reflected mixed-radix Gray generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/algorithm-7-2-1-1h/) | (observed) | pf2a p.20 = v4f2 p.20 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) line 7 |
| ← implemented by | [Algorithm 7.2.1.1K (Loopless reflected subforest generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/algorithm-7-2-1-1k/) | (provisional) | pf2a p.21 = v4f2 p.21 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← implemented by | [Algorithm 7.2.1.1L (Loopless Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/algorithm-7-2-1-1l/) | (observed) | pf2a p.10 = v4f2 p.10 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← implemented by | [Algorithm 7.2.1.6F (Spanning and near trees of series-parallel graphs, answer 99)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/algorithm-7-2-1-6f/) | (observed) | pf4a p.27 and answer 99 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:25`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/errata/#err4f2-textxt-25) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f2/) | p. 20, line 7 | wording | coordinate becomes "component" in the introduction to Algorithm H and its focus pointers. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/wikidata/) | [`Q6675889`](https://www.wikidata.org/wiki/Q6675889) | related | (observed) | Wikidata item 'loopless algorithm' (imperative algorithm that generates successive combinatorial objects in constant time and the first object in linear time), enwiki sitelink en:Loopless_algorithm, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: the array by which a loopless Gray generator finds the next coordinate; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/wikipedia/) | [`en:Loopless_algorithm`](https://en.wikipedia.org/wiki/Loopless_algorithm) | related | (observed) | enwiki sitelink of Wikidata Q6675889 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: the array by which a loopless Gray generator finds the next coordinate; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
