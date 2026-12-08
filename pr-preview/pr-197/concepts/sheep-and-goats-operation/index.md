# Sheep-and-goats operation

> A proposed instruction that stably separates the bits a mask marks from the rest; any bit permutation of 2^d bits is at most d of them.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/sheep-and-goats-operation/

Concept `sheep-and-goats-operation`, type technique.

# Sheep-and-goats operation

A proposed instruction that stably separates the bits a mask marks from the rest; any bit permutation of 2^d bits is at most d of them.

- **Record**: `sheep-and-goats-operation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sheep-and-goats-operation.toml))
- **Type**: technique
- **Aliases**: SAG, unshuffle by mask

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/), p. 17 (draft pagination); observed): A proposed hardware operation extending extraction (pf1a p.17, eq. (81)): given z and mask chi, output the bits at positions where chi = 0 (in order) to the left of the bits where chi = 1 (in order), i.e. a stable partition of the bit positions by the mask.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz) p.17

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/), p. 18 (draft pagination); observed): Fact: any permutation of 2^d bits is a composition of at most d sheep-and-goats operations (exercise 73). It would untangle a scattered accumulator, but the text shows cheaper arithmetic that avoids it (p.18).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz) p.18

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4a/7.1.3/) |
| occurs | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1b/7.1.4/) |
| occurs | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/bit-extraction-by-delta-shifts/) | (observed) | pf1a p.17 (extends (78)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:74`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err4f1-textxt-74) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/) | p. 161, replacement for lines 6--$\infty$ of answer 70 | new-text | Replaces the end of answer 70: when the mask computation stops, minimal masks, and historical notes on compress (Hacker's Delight, a US patent, the BESM-6 instructions). | (observed) |
| [`err4f1.textxt:75`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err4f1-textxt-75) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/) | p. 161, replacement for answers 72 and 73 | answer | Replaces answers 72 and 73 for the rewritten exercises: gather-flip as a cyclic shift of a bitonic permutation, mask computation, and the radix-sort argument for d steps. | (observed) |
| [`err4f1.textxt:11`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err4f1-textxt-11) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/) | p. 17, a few lines before {\eq(81)} | wording | Softens 'the necessary masks' to 'suitable masks' just before (81). | (observed) |
| [`err4f1.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err4f1-textxt-12) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/) | p. 17, replacement for the paragraph containing {\eq(81)} | new-text | Rewrites the paragraph around (81): presents the sheep-and-goats (grouping) operation, introduces the gather-flip variant (81') as easier to implement, and says d steps of either give any permutation of 2^d bits (exercises 72-73); the layout shift moves lines from page 16 to 15 and alters the index. | (observed) |
| [`err4f1.textxt:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err4f1-textxt-28) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/) | p. 57, replacement for exercise 72 | exercise | Replaces exercise 72: now asks to show gather-flip is Omega-routable, crediting Hilewitz and Lee. | (observed) |
| [`err4f1.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err4f1-textxt-29) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/) | p. 58, replacement for exercise 73 | exercise | Replaces exercise 73: d well-chosen sheep-and-goats or gather-flip steps implement any 2^d-bit permutation. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | related | (observed) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.17, p.18: the sheep-and-goats operation that separates the bits selected by a mask, a bit permutation primitive; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
