# Algorithm 7.2.1.2C (Permutation generation by cyclic shifts)

> Visits all permutations using only cyclic left shifts of prefixes a_1..a_k; Langdon's machine-level version follows, as MMIX fragments (45)-(46). Heading at pf2b p.18 = v4f2 p.56.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/algorithm-7-2-1-2c/

Concept `algorithm-7-2-1-2c`, type algorithm.

# Algorithm 7.2.1.2C (Permutation generation by cyclic shifts)

Visits all permutations using only cyclic left shifts of prefixes a_1..a_k; Langdon's machine-level version follows, as MMIX fragments (45)-(46). Heading at pf2b p.18 = v4f2 p.56.

- **Record**: `algorithm-7-2-1-2c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-2c.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:alg-C` (no unit record yet) |
| defined | `pf2b:7.2.1.2:alg-C` (no unit record yet) |
| defined | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4a/7.2.1.2/) |
| occurs | `v4f2:7.2.1.2:eq-45` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:eq-46` (no unit record yet) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf2b/7.2.1.2/) |
| defines (unit record) | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f2/7.2.1.2/) |

## Neighbourhood

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:178`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#all4a-pre-ps-gz-178) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4a/) | p. 336, step C4 | algorithm | Step C4 of Algorithm C adds otherwise stop. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
