# Enigma machine

> The rotor cipher machine; 7.2.2.8 models its rotors, reflector and plugboard as permutations and breaks a toy message.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/enigma-machine/

Concept `enigma-machine`, type machine.

# Enigma machine

The rotor cipher machine; 7.2.2.8 models its rotors, reflector and plugboard as permutations and breaks a toy message.

- **Record**: `enigma-machine` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/enigma-machine.toml))
- **Type**: machine

## Where it is treated

| How | Section |
|---|---|
| defined | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf9b/7.2.2.8/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Fullswap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/fullswap/) | (observed) | pf9b:7.2.2.8 p.1 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc9b-ps-gz)) |
| → reduces-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/exact-cover-problem/) | (provisional) | pf9b p.9 margin index hints: exact cover problem; XC problem; SAT solver |
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/satisfiability-problem/) | (provisional) | pf9b p.9 margin index hints: SAT solver |
| → requires | [Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/union-find/) | (provisional) | pf9b p.7 margin index hints: equivalence algorithm; union-find algorithm |
| ← approached by | [Bombe](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/bombe/) | (observed) | pf9b:7.2.2.8 p.6 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc9b-ps-gz)) |
| ← approached by | [Delta tree](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/delta-tree/) | (observed) | pf9b:7.2.2.8 p.5 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc9b-ps-gz)) |
| ← approached by | [Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/union-find/) | (observed) | read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.7: an equivalence (union-find) algorithm such as Algorithm 2.3.3E deduces all consequences of the plugboard equivalences in the Enigma toy problem (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader); first reading: pf9b p.7 margin index hints: union-find algorithm) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/msc2020/) | [`94A60`](https://zbmath.org/classification/?q=cc%3A94A60) Cryptography | broader external class | (observed) | classification judgement; verify against a pinned MSC2020 file; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Cryptography' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikipedia/) | [`en:Enigma_machine`](https://en.wikipedia.org/wiki/Enigma_machine) | exact match | (observed) | title judgement; verify the article exists and matches; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Enigma machine' is an article, not a redirect, with wikibase_item=Q150758 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikidata/) | [`Q150758`](https://www.wikidata.org/wiki/Q150758) | exact match | (observed) | Wikidata item 'Enigma' (German cipher machine), enwiki sitelink en:Enigma_machine, fetched from Special:EntityData rev 2546751082 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:Enigma_machine facet (exactMatch); second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Enigma' (German cipher machine), enwiki sitelink Enigma machine, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
