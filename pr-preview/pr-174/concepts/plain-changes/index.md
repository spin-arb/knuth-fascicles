# Plain changes

> Running through all permutations so that each differs from its predecessor by one adjacent interchange, a pattern of 17th-century English change ringing (Fig. 18, Tintinnalogia 1668) first programmed by H. F. Trotter; Algorithm 7.2.1.2P and its transition table Algorithm T.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/plain-changes/

Concept `plain-changes`, type technique.

# Plain changes

Running through all permutations so that each differs from its predecessor by one adjacent interchange, a pattern of 17th-century English change ringing (Fig. 18, Tintinnalogia 1668) first programmed by H. F. Trotter; Algorithm 7.2.1.2P and its transition table Algorithm T.

- **Record**: `plain-changes` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/plain-changes.toml))
- **Type**: technique
- **Aliases**: Steinhaus-Johnson-Trotter order, Johnson-Trotter algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f2/7.2.1.2/) |
| defined | `pf2b:7.2.1.2:alg-P` (no unit record yet) |
| defined | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4a/7.2.1.2/) |
| occurs | `pf2b:7.2.1.2:alg-T` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ex-69` (no unit record yet) |
| occurs | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4a/7.2.1.6/) |
| occurs | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf4b/7.2.1.7/) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf2b/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← implemented by | [Algorithm 7.2.1.2P (Plain changes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-1-2p/) | (observed) | pf2b p.4 = v4f2 p.42 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): algorithm titled Plain changes |
| ← implemented by | [Algorithm 7.2.1.2T (Plain change transitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-1-2t/) | (observed) | pf2b p.5 = v4f2 p.43 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): algorithm titled Plain change transitions |
| ← implemented by | [Algorithm 7.2.1.6L (Linked binary trees by rotations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/algorithm-7-2-1-6l/) | (observed) | pf4a p.7: analogous to Algorithm 7.2.1.2P ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:46`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f2-textxt-46) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f2/) | p. 42, bottom line | history | The attribution under the Tintinnalogia quotation gains initials: R. Duckworth and F. Stedman. | (observed) |
| [`err4f2.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f2-textxt-47) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f2/) | p. 43, line $-21$ | wording | Algorithm P is viewed from a "musical" standpoint only (dropping "or mathematical"). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikipedia/) | [`en:Steinhaus–Johnson–Trotter_algorithm`](https://en.wikipedia.org/wiki/Steinhaus–Johnson–Trotter_algorithm) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (article exists, Wikidata Q4925248); title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikidata/) | [`Q4925248`](https://www.wikidata.org/wiki/Q4925248) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) wikibase_item of en:Steinhaus–Johnson–Trotter_algorithm; title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikipedia/) | [`en:Change_ringing`](https://en.wikipedia.org/wiki/Change_ringing) | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q461406); pf2b p.5 = v4f2 p.43 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) Fig. 18; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05A05 'Permutations, words, matrices'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
