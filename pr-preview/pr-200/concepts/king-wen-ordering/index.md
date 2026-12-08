# King Wen ordering of the I Ching hexagrams

> The traditional order of the 64 hexagrams (binary 6-tuples of yin and yang lines) in the I Ching, Knuth's opening example of an ancient list of binary n-tuples: arranged in reflection or complement pairs but otherwise unsystematic, in contrast to Shao Yung's lexicographic order of about A.D. 1060 an

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/king-wen-ordering/

Concept `king-wen-ordering`, type historical-note.

# King Wen ordering of the I Ching hexagrams

The traditional order of the 64 hexagrams (binary 6-tuples of yin and yang lines) in the I Ching, Knuth's opening example of an ancient list of binary n-tuples: arranged in reflection or complement pairs but otherwise unsystematic, in contrast to Shao Yung's lexicographic order of about A.D. 1060 and Yang Hsiung's ranked ternary tetragrams.

- **Record**: `king-wen-ordering` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/king-wen-ordering.toml))
- **Type**: historical-note
- **Aliases**: King Wen sequence, Wen Wang order of the 64 hexagrams, I Ching (Yijing) hexagram order

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/7.2.1.7/), p. 0 (draft pagination); observed): Each of the 2^6 = 64 chapters of the I Ching is symbolized by a hexagram of six lines, each yin (broken) or yang (solid); the traditional sequence (1) is named after King Wen (c. 1100 B.C.), though no evidence dates such a list before the third century B.C. Hexagram 1 is pure yang, 2 pure yin, 64 alternates with yang on top.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz) p.0 (display (1)); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) 64 distinct 6-bit values and the stated forms of hexagrams 1, 2 and 64 checked against OEIS A102241's data

### Results

- **theorem** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/7.2.1.7/), p. 0 (draft pagination); observed): Pairing: every odd-numbered hexagram is followed by its top-to-bottom reflection unless the reflection leaves it unchanged; the eight reflection-symmetric hexagrams are paired with their complements (1 = 2, 27 = 28, 29 = 30, 61 = 62). Apart from the pairing and the placement of the four elemental trigrams the order looks random.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz) p.0; recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) 28 reflection pairs and 4 complement pairs; the symmetric hexagrams are exactly numbers 1, 2, 27, 28, 29, 30, 61, 62

### Examples

- **example** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/7.2.1.7/exercises/), p. 28 (draft pagination); observed): Exercise 2 maps codons to hexagrams (two lines per nucleotide, superimposed) so that hexagrams 34-54 of the King Wen order give 21 consecutive distinct outcomes (the 20 amino acids and the stopper); the answer shows the coincidence is unremarkable: about 31% of all orderings of the 64 hexagrams admit such a mapping.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz) p.28 (exercise 2 p.25-26, answer 2 p.28)

### History

- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/7.2.1.7/), p. 1 (draft pagination); observed): Shao Yung (about A.D. 1060) ordered the hexagrams lexicographically reading each from bottom to top, so a pattern could be found quickly; Leibniz, learning of it in 1702, wrongly inferred that Chinese mathematicians had known binary arithmetic.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz) p.1
- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/7.2.1.7/), p. 1 (draft pagination); observed): Yang Hsiung's Canon of Supreme Mystery (c. 2 B.C.) used 3^4 = 81 ternary tetragrams in strict lexicographic order, a complete ternary hierarchy (3 regions x 3 provinces x 3 departments x 3 families x 9 appraisals = 729 appraisals), with a radix-3 rule for the rank of each tetragram: ranking, but not unranking.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz) p.1; recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) 3^4 = 81 and 3*3*3*3*9 = 729

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4a/7.2.1.7/) |

## Neighbourhood

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf4b-history-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/pf4b-history-concepts/) | `research/inventory/pf4b-history-concepts/` | – | 3 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`01A25`](https://zbmath.org/classification/?q=cc%3A01A25) History of Chinese mathematics | broader external class | (provisional) | code and label 'History of Chinese mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz), sha256 95204027…) pp.0-1: the I Ching's hexagram list, Shao Yung and Yang Hsiung; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`05-03`](https://zbmath.org/classification/?q=cc%3A05-03) History of combinatorics | broader external class | (provisional) | code and label 'History of combinatorics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.0: an ancient list of all 64 binary 6-tuples; match strength is a classification judgement, not yet second-read |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/oeis/) | [`A102241`](https://oeis.org/A102241) | exact match | (observed) | OEIS A102241 name read 2026-12-08: 'Hexagrams of the Yi Jing (or I Ching) interpreted in base 10, with the top line = 2^5 (most significant bit) and the bottom line as 2^0 (least significant bit).' ([`research/inventory/pf4b-history-concepts/data/oeis-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/oeis-20261208.json)); its terms are the hexagrams in the popular (King Wen) book order and it cites TAOCP Volume 4A Section 7.2.1.7; the pairing rule of pf4b p.0 holds on all 64 terms ([`research/inventory/pf4b-history-concepts/data/recompute.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q3511080`](https://www.wikidata.org/wiki/Q3511080) | exact match | (provisional) | Wikidata item 'King Wen sequence' (an arrangement of the 64 hexagrams in I Ching), enwiki sitelink en:King_Wen_sequence, fetched from Special:EntityData rev 2532520787 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the item is the record's concept (alias and enwiki title equal) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:King_Wen_sequence`](https://en.wikipedia.org/wiki/King_Wen_sequence) | exact match | (provisional) | enwiki sitelink of Wikidata Q3511080 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the item is the record's concept (alias and enwiki title equal) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q1572403`](https://www.wikidata.org/wiki/Q1572403) | related | (provisional) | Wikidata item 'I Ching hexagram' (figure composed of six stacked horizontal broken or unbroken lines, used in Chinese divination), enwiki sitelink en:Hexagram_(I_Ching), fetched from Special:EntityData rev 2529353552 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the ordering is of the 64 I Ching hexagrams |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Hexagram_(I_Ching)`](https://en.wikipedia.org/wiki/Hexagram_(I_Ching)) | related | (provisional) | enwiki sitelink of Wikidata Q1572403 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the ordering is of the 64 I Ching hexagrams |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
