# Loopless generation

> Generating each combinatorial object from its predecessor with a bounded number of operations, no inner loop (after Ehrlich; Bitner, Ehrlich and Reingold 1976); 7.2.1.1 develops loopless generators for Gray binary code, mixed-radix Gray codes and subforests.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/loopless-generation/

Concept `loopless-generation`, type technique.

# Loopless generation

Generating each combinatorial object from its predecessor with a bounded number of operations, no inner loop (after Ehrlich; Bitner, Ehrlich and Reingold 1976); 7.2.1.1 develops loopless generators for Gray binary code, mixed-radix Gray codes and subforests.

- **Record**: `loopless-generation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/loopless-generation.toml))
- **Type**: technique
- **Aliases**: loopless algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/) |
| defined | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/) |
| occurs | `pf2a:7.2.1.1:alg-L` (no unit record yet) |
| occurs | `pf2a:7.2.1.1:alg-H` (no unit record yet) |
| occurs | `pf2a:7.2.1.1:alg-K` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-15` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-91` (no unit record yet) |
| occurs | `v4a:7.2.1.1:alg-L` (no unit record yet) |
| occurs | `v4a:7.2.1.1:alg-H` (no unit record yet) |
| occurs | `v4a:7.2.1.1:alg-K` (no unit record yet) |
| occurs | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) |
| uses (unit record) | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← implemented by | [Algorithm 7.2.1.1H (Loopless reflected mixed-radix Gray generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1h/) | (observed) | pf2a p.20 = v4f2 p.20 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← implemented by | [Algorithm 7.2.1.1K (Loopless reflected subforest generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1k/) | (observed) | pf2a p.21 = v4f2 p.21 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← implemented by | [Algorithm 7.2.1.1L (Loopless Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1l/) | (observed) | pf2a p.9 = v4f2 p.9 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) (Bitner, Ehrlich and Reingold) and p.10 |
| ← implemented by | [Algorithm 7.2.1.6Q (Prepostorder successor in a triply linked forest)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6q/) | (observed) | pf4a p.30: bounded steps between stops ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Focus pointers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/focus-pointers/) | (provisional) | pf2a p.10 = v4f2 p.10 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |
| ← approached by | [Prepostorder and postpreorder traversal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/prepostorder/) | (observed) | pf4a p.30 Algorithm Q ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-5-about) | concerns | design, analyse | (observed) |
| pf3b [§7.2.1.4 exercise 64](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-64-about) | concerns | design | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:73`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-73) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | p. 78, in answer 15 | notation | The loopless algorithm in answer 15 has steps renamed T1-T6 to J1-J6. | (observed) |
| [`err4f2.textxt:101`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-101) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | p. 93, and 94, in answer 91 | notation | The loopless zigzag-tuple algorithm in answer 91 has steps renamed Q1-Q7 to U1-U7. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Loopless_algorithm`](https://en.wikipedia.org/wiki/Loopless_algorithm) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (article exists, Wikidata Q6675889); title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q6675889`](https://www.wikidata.org/wiki/Q6675889) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) wikibase_item of en:Loopless_algorithm; title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
