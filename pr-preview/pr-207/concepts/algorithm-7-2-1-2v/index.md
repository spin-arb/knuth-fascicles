# Algorithm 7.2.1.2V (All topological sorts)

> Visits all permutations consistent with a given relation, that is all topological sorts of a partial order, together with their inverses; analysed in exercises 88-92 (Peczarski's estimate in answer 89). Heading at pf2b p.25 = v4f2 p.63.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-1-2v/

Concept `algorithm-7-2-1-2v`, type algorithm.

# Algorithm 7.2.1.2V (All topological sorts)

Visits all permutations consistent with a given relation, that is all topological sorts of a partial order, together with their inverses; analysed in exercises 88-92 (Peczarski's estimate in answer 89). Heading at pf2b p.25 = v4f2 p.63.

- **Record**: `algorithm-7-2-1-2v` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-2v.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:alg-V` (no unit record yet) |
| defined | `pf2b:7.2.1.2:alg-V` (no unit record yet) |
| defined | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.2/) |
| occurs | `v4f2:7.2.1.2:ex-89` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-89` (no unit record yet) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2b/7.2.1.2/) |
| defines (unit record) | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [P-partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/p-partition/) | (observed) | pf3b:7.2.1.4 p.63 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz)): enumerates the topological permutations |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 66](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/#ex-66-about) | uses | derive, design | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:405`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all4a-pre-ps-gz-405) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/) | p. 719, improvement to answer 95 | answer | Answer 95 now generates up-down permutations by Algorithm V with an explicit set of relations. | (observed) |
| [`err4f2.textxt:147`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f2-textxt-147) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/) | p. 116, line 3 | math | Answer 89 (Peczarski's estimate on topological sorts): strict inequality j > 1. | (observed) |
| [`err4f2.textxt:148`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f2-textxt-148) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/) | p. 116, line 8 | typo | Answer 89: malformed summation subscript j+1 corrected to j=1. | (observed) |
| [`err4f2.textxt:149`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f2-textxt-149) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/) | p. 116, line 9 | math | Answer 89: sign of the (-1)^j F_{r+1-j} term corrected from + to -. | (observed) |
| [`err4f2.textxt:56`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f2-textxt-56) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/) | p. 63, line 4 of Algorithm V | algorithm | Algorithm V's convention is extended so that both a_0 and the inverse's a'_0 are 0. | (observed) |
| [`err4f2.textxt:66`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f2-textxt-66) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/) | p. 73, line 1 of exercise 89 | cross-ref | Exercise 89 refers to numbers t_j "defined before" (51) rather than "in" (51). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Topological_sorting`](https://en.wikipedia.org/wiki/Topological_sorting) | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q753127); the article treats finding one sort; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`06A07`](https://zbmath.org/classification/?q=cc%3A06A07) Combinatorics of partially ordered sets | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 06A07 'Combinatorics of partially ordered sets'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q753127`](https://www.wikidata.org/wiki/Q753127) | broader external class | (observed) | Wikidata item 'topological sorting' (an ordering of the vertices of the directed graph for which each edge is directed from earlier to later in the ordering), enwiki sitelink en:Topological_sorting, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: item of the record's en:Topological_sorting facet (broadMatch); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
