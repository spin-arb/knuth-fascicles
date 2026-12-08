# Algorithm 1.3.2´E (Date of Easter)

> The Gregorian Easter rule of Lilius and Clavius as eight integer steps (golden number, century, solar and lunar corrections, Sunday reference, epact, calendar full moon, next Sunday, month), stated in exercise 1.3.2´-32 for years after 1582.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-1-3-2e/

Concept `algorithm-1-3-2e`, type algorithm.

# Algorithm 1.3.2´E (Date of Easter)

The Gregorian Easter rule of Lilius and Clavius as eight integer steps (golden number, century, solar and lunar corrections, Sunday reference, epact, calendar full moon, next Sunday, month), stated in exercise 1.3.2´-32 for years after 1582.

- **Record**: `algorithm-1-3-2e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-1-3-2e.toml))
- **Type**: algorithm
- **Aliases**: Algorithm E (exercise 1.3.2´-32), Gregorian computus, Lilius-Clavius Easter rule

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/), p. 49 (draft pagination); observed): E5 needs a nonnegative remainder. On a machine whose remainder takes the dividend's sign the rule can fail when 11G + 20 + Z - X \< 0 (in year 14250, G = 1, X = 95, Z = 40, giving -24 instead of 6 and the date '42 April'); MMIX's floor-based mod avoids this.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.49-50 (exercise 33); values recomputed ([`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt))

### Results

- **formula** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/), p. 49 (draft pagination); observed): G = (Y mod 19) + 1; C = floor(Y/100) + 1; X = floor(3C/4) - 12; Z = floor((8C+5)/25) - 5; D = floor(5Y/4) - X - 10; E = (11G + 20 + Z - X) mod 30, raised by 1 if E = 25 and G \> 11 or if E = 24; N = 44 - E, plus 30 if N \< 21; N = N + 7 - ((D + N) mod 7); the date is N March if N \<= 31, else N - 31 April.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.49 (exercise 32)

### Cost and measurements

- **data** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.2´, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/exercises/), p. 111 (draft pagination); observed): Answer 33: the first year in which the signed-remainder error changes the date is 10317; it nearly does so in 10108 + 19k for 0 \<= k \<= 10, where the negative quantity is -6 and the corrected epact is 24 (raised to 25), whereas in 10317 it is -7 with epact 23. Recomputed exactly.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.111 (answer 33); [`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt)
- **data** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.2´, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/exercises/), p. 111 (draft pagination); observed): O'Beirne: the Easter date repeats with period 5,700,000 years; Hill: over a period April 19 is most common (220,400 times), March 22 the earliest and rarest (27,550), April 25 the latest and next rarest (42,000), and every date's count is a multiple of 25. All recomputed exactly from the algorithm over one period starting in 1583.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.111 (answer 33); [`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt)

### History

- **history** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.2´, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/exercises/), p. 111 (draft pagination); observed): Due to Aloysius Lilius and Christopher Clavius (late 16th century); the first systematic Easter algorithm was the canon paschalis of Victorius of Aquitania (A.D. 457), and Easter reckoning was perhaps medieval Europe's only nontrivial application of arithmetic. The draft's answer 32 is a placeholder asking MMIXmasters for an optimised program.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.49, p.111

## Where it is treated

| How | Section |
|---|---|
| defined | `v1f1:1.3.2´:alg-E` (no unit record yet) |
| occurs | `v1f1:1.3.2´:ex-32` (no unit record yet) |
| occurs | `v1f1:1.3.2´:ex-33` (no unit record yet) |
| defines (unit record) | v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:aloysius-lilius` (no concept record yet) | (observed) | v1f1:1.3.2´ p.49 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |
| → attributed-to | `person:christopher-clavius` (no concept record yet) | (observed) | v1f1:1.3.2´ p.49 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [v1f1-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/v1f1-concepts/) | `research/inventory/v1f1-concepts/` | 5 observation, 2 lead | 6 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`01A40`](https://zbmath.org/classification/?q=cc%3A01A40) History of mathematics in the 15th and 16th centuries, Renaissance | related | (provisional) | MSC2020 'History of mathematics in the 15th and 16th centuries, Renaissance'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | related | (provisional) | MSC2020 'Recreational mathematics'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q56318457`](https://www.wikidata.org/wiki/Q56318457) | broader external class | (provisional) | Wikidata item 'computus' (calculation of the date of Easter), enwiki sitelink en:Date_of_Easter, fetched from Special:EntityData rev 2572640902 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: computus, the calculation of the date of Easter, of which Algorithm E is one realisation |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Date_of_Easter`](https://en.wikipedia.org/wiki/Date_of_Easter) | broader external class | (provisional) | enwiki sitelink of Wikidata Q56318457 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: computus, the calculation of the date of Easter, of which Algorithm E is one realisation |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
