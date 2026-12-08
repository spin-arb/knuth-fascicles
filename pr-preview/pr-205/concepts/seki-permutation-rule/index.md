# Seki's rule for live and dead permutations

> Seki's 1683 recursive scheme for listing the n! permutations split into 'alive' (even) and 'dead' (odd) ones, to write out determinants: basic permutations from the live ones of size n-1, then rotations and reflections. It works for n <= 4 and fails from n = 5; answer 8 gives a repair.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/seki-permutation-rule/

Concept `seki-permutation-rule`, type historical-note.

# Seki's rule for live and dead permutations

Seki's 1683 recursive scheme for listing the n! permutations split into 'alive' (even) and 'dead' (odd) ones, to write out determinants: basic permutations from the live ones of size n-1, then rotations and reflections. It works for n <= 4 and fails from n = 5; answer 8 gives a repair.

- **Record**: `seki-permutation-rule` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/seki-permutation-rule.toml))
- **Type**: historical-note
- **Aliases**: Seki Takakazu's determinant expansion rule, alive and dead permutations

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/7.2.1.7/), p. 6 (draft pagination); observed): Start with 12 alive, 21 dead. For n \> 2: prefix 1 to every live permutation of n-1 with entries increased by 1, giving (n-1)!/2 basic permutations; from each form its n rotations (8) and the n rotations of its reversal (9). For odd n the rotations are alive and the reversals dead; for even n each row alternates alive, dead.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz) p.6 (rules (8), (9))
- **construction** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/7.2.1.7/exercises/), p. 29 (draft pagination); observed): Repair (answer 8): replace (9) by the permutations of (8) with their two ends exchanged and the middle rotated by one place; all parities then come out right and both classes put a1 in every position (a dual Sims table for the alternating group). Bezout (1764) published a simpler signed generation.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz) p.29 (answer 8, page image read); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) with this replacement the rule splits all n! permutations exactly into even and odd for n = 3..8

### Examples

- **example** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/7.2.1.7/), p. 6 (draft pagination); observed): n = 3: basic 123 gives alive 123, 231, 312 and dead 321, 132, 213. n = 4: basic 1234, 1342, 1423; 1342 yields the eight signed terms of (10).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz) p.6 (display (10)); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) n = 3 and n = 4 give an exact even/odd split of all n! permutations

### Limitations

- **limitation** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/7.2.1.7/exercises/), p. 29 (draft pagination); observed): The rule fails for n \> 4: for n = 5 the twelve basic permutations lead to all 60 even permutations being both alive and dead, since (9) differs from (8) by an even permutation; the error went unrecognised for centuries.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz) p.29 (answer 7; p.6); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) same set of 12 basic permutations; alive and dead intersect in 60 permutations for n = 5 and 360 for n = 6

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:takakazu-seki` (no concept record yet) | (observed) | pf4b:7.2.1.7 p.6: 1683 booklet on elimination ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf4b-history-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf4b-history-concepts/) | `research/inventory/pf4b-history-concepts/` | – | 3 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`01A27`](https://zbmath.org/classification/?q=cc%3A01A27) History of Japanese mathematics | broader external class | (provisional) | code and label 'History of Japanese mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.6: Seki's 1683 scheme; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.6: generation of even and odd permutations; match strength is a classification judgement, not yet second-read |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q178546`](https://www.wikidata.org/wiki/Q178546) | related | (provisional) | Wikidata item 'determinant' (sum of signed terms of n factors from n×n matrix with no two factors sharing row or column), enwiki sitelink en:Determinant, fetched from Special:EntityData rev 2578526179 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: Seki's rule lists permutations to write out determinants |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Determinant`](https://en.wikipedia.org/wiki/Determinant) | related | (provisional) | enwiki sitelink of Wikidata Q178546 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: Seki's rule lists permutations to write out determinants |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q1064405`](https://www.wikidata.org/wiki/Q1064405) | related | (provisional) | Wikidata item 'parity of a permutation' (group homomorphism from the symmetric group over a finite set to the two-element group {±1}), enwiki sitelink en:Parity_of_a_permutation, fetched from Special:EntityData rev 2542200231 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the rule's 'alive' and 'dead' permutations are the even and odd ones |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Parity_of_a_permutation`](https://en.wikipedia.org/wiki/Parity_of_a_permutation) | related | (provisional) | enwiki sitelink of Wikidata Q1064405 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the rule's 'alive' and 'dead' permutations are the even and odd ones |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
