# Alphametic

> A puzzle in which letters stand for distinct digits making a word sum true (SEND + MORE = MONEY); 7.2.1.2 solves additive alphametics by running through digit permutations with Algorithm T's transition table and with Algorithm X's prefix cutoffs, and exercises 22-34 include pure and doubly true alph

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/alphametic/

Concept `alphametic`, type puzzle.

# Alphametic

A puzzle in which letters stand for distinct digits making a word sum true (SEND + MORE = MONEY); 7.2.1.2 solves additive alphametics by running through digit permutations with Algorithm T's transition table and with Algorithm X's prefix cutoffs, and exercises 22-34 include pure and doubly true alphametics.

- **Record**: `alphametic` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/alphametic.toml))
- **Type**: puzzle
- **Aliases**: verbal arithmetic, cryptarithm

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4f2/7.2.1.2/) |
| defined | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/pf2b/7.2.1.2/) |
| occurs | `pf2b:7.2.1.2:alg-T` (no unit record yet) |
| occurs | `pf2b:7.2.1.2:alg-X` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ex-31` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-27` (no unit record yet) |
| occurs | `v4a:7.2.1.2:alg-T` (no unit record yet) |
| occurs | `v4a:7.2.1.2:alg-X` (no unit record yet) |
| uses (unit record) | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4a/7.2.1.2/) |

## Neighbourhood

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:173`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/errata/#all4a-pre-ps-gz-173) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4a/) | p. 324, line 23 | history | The history of alphametic solvers adds R. M. Burstall (Comp. J. 1969) as an early program before John Beidler. | (observed) |
| [`err4a.textxt:77`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/errata/#err4a-textxt-77) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4a/) | p. 707, append a new sentence at end of answer 27 | new-text | New closing sentence of answer 27: F. Stappers found a six-fold WRITE sum equal to BOOKS. | (observed) |
| [`err4f2.textxt:126`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/errata/#err4f2-textxt-126) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4f2/) | p. 104, in answer 22 | math | Answer 22 (radix b versus b+1 alphametics): the counterexample becomes X + X = XY. | (observed) |
| [`err4f2.textxt:127`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/errata/#err4f2-textxt-127) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4f2/) | p. 105, new sentence for end of answer 27 | new-text | Answer 27 (five-letter pure additive alphametics) adds two further examples credited to Brown, Szabo and Trowbridge. | (observed) |
| [`err4f2.textxt:128`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/errata/#err4f2-textxt-128) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4f2/) | p. 105, new paragraph for answer 31 | new-text | Answer 31 gains part (b), solved by Algorithm X; Volume 4A only. | (observed) |
| [`err4f2.textxt:130`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/errata/#err4f2-textxt-130) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4f2/) | p. 106, line 1 of answer 34 | answer | Answer 34 (EVEN + ODD + PRIME): the doubly true sum is shown term by term. | (observed) |
| [`err4f2.textxt:57`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/errata/#err4f2-textxt-57) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4f2/) | p. 67, replacement for exercise 31 in Volume 4A | exercise | Exercise 31 (Yoshigahara's fraction puzzle) gains a part (b) on digit strings whose prefixes are divisible by their lengths; Volume 4A only. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/classifications/wikipedia/) | [`en:Verbal_arithmetic`](https://en.wikipedia.org/wiki/Verbal_arithmetic) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (article exists, Wikidata Q1332573); title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/classifications/wikidata/) | [`Q1332573`](https://www.wikidata.org/wiki/Q1332573) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) wikibase_item of en:Verbal_arithmetic; title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 00A08 'Recreational mathematics'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
