# Algorithm 7.2.1.2E (Ehrlich swaps)

> Visits all permutations by star transpositions, swapping the first element with another at each step, driven by Ehrlich's precomputable index tables. Heading at pf2b p.19 = v4f2 p.57.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/algorithm-7-2-1-2e/

Concept `algorithm-7-2-1-2e`, type algorithm.

# Algorithm 7.2.1.2E (Ehrlich swaps)

Visits all permutations by star transpositions, swapping the first element with another at each step, driven by Ehrlich's precomputable index tables. Heading at pf2b p.19 = v4f2 p.57.

- **Record**: `algorithm-7-2-1-2e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-2e.toml))
- **Type**: algorithm
- **Aliases**: star transpositions

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:alg-E` (no unit record yet) |
| defined | `pf2b:7.2.1.2:alg-E` (no unit record yet) |
| defined | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4a/7.2.1.2/) |
| occurs | `v4f2:7.2.1.2:ans-55` (no unit record yet) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf2b/7.2.1.2/) |
| defines (unit record) | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/7.2.1.2/) |

## Neighbourhood

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:135`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-135) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 109, line 7 of answer 55 | math | Answer 55 (factorial ruler function, validity of Algorithm E): subscript (n+1)!-1-n corrected to (n+1)!-1-n!. | (observed) |
| [`err4f2.textxt:52`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-52) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 57, in step E3 | algorithm | Step E3's carry loop restated as a while loop. | (observed) |
| [`err4f2.textxt:53`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f2-textxt-53) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f2/) | p. 57, in step E5 | algorithm | Step E5's reversal of b_j..b_k restated as a while loop. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
