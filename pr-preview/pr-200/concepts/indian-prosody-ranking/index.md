# Ranking and unranking of poetic meters (Indian prosody)

> Pingala's Chandahsastra (before A.D. 400) gave procedures to find the index of any n-syllable pattern of short and long syllables and the pattern of any index, the earliest known ranking and unranking of binary n-tuples; Kedara (8th century) gave a step-by-step listing procedure, possibly the first 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/indian-prosody-ranking/

Concept `indian-prosody-ranking`, type historical-note.

# Ranking and unranking of poetic meters (Indian prosody)

Pingala's Chandahsastra (before A.D. 400) gave procedures to find the index of any n-syllable pattern of short and long syllables and the pattern of any index, the earliest known ranking and unranking of binary n-tuples; Kedara (8th century) gave a step-by-step listing procedure, possibly the first explicit algorithm for combinatorial generation.

- **Record**: `indian-prosody-ranking` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/indian-prosody-ranking.toml))
- **Type**: historical-note
- **Aliases**: Pingala's prastara, uddishta and nashta, Chandahsastra enumeration, Kedara's listing of meters

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### History

- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/7.2.1.7/), p. 1 (draft pagination); observed): Sanskrit syllables are short or long; Vedic verses have n syllables per line (n \<= 8 typically), so prosodists classified all 2^n patterns. Pingala's Chandahsastra (written before A.D. 400, date uncertain) explained how to rank a pattern and unrank an index, going beyond Yang Hsiung's ranking-only scheme; his methods were also related to exponentiation (Algorithm 4.6.3A).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz) p.1 (pp.1-2)
- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/7.2.1.7/), p. 2 (draft pagination); observed): Kedara's Vrttaratnakara (thought to be 8th century) gave a step-by-step listing of all n-tuples of shorts and longs, essentially Algorithm 7.2.1.1M for radix 2; perhaps the first explicit algorithm for combinatorial sequence generation.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz) p.2
- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/7.2.1.7/), p. 2 (draft pagination); observed): Pingala's code names for the eight three-syllable meters (3) are memorised through the nonsense word yamatarajabhanasalagam (see that record).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz) p.2 (display (3))
- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/7.2.1.7/), p. 21 (draft pagination); observed): Of all pre-computer authors surveyed, only Kedara and Narayana explained a way of passing directly from one pattern to its successor without auxiliary tables.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz) p.21

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4a/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.1.1M (Mixed-radix generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-1-1m/) | (observed) | pf4b:7.2.1.7 p.2: Kedara's procedure is essentially Algorithm 7.2.1.1M with radix 2 ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz)) |
| → applied-to | [Morse code sequence (meters of m beats)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/morse-code-sequence/) | (provisional) | pf4b:7.2.1.7 p.2: the m-beat ranking of Prakrta Paingala extends the n-syllable ranking ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz)) |
| → attributed-to | `person:pingala` (no concept record yet) | (observed) | pf4b:7.2.1.7 p.1: Chandahsastra ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz)) |
| → attributed-to | `person:kedara` (no concept record yet) | (observed) | pf4b:7.2.1.7 p.2: Vrttaratnakara ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz)) |
| ← required by | [yamatarajabhanasalagam (mnemonic de Bruijn cycle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/yamatarajabhanasalagam/) | (provisional) | pf4b:7.2.1.7 p.2: it encodes Pingala's code names (3) ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`01A32`](https://zbmath.org/classification/?q=cc%3A01A32) History of Indian mathematics | broader external class | (provisional) | code and label 'History of Indian mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz), sha256 95204027…) pp.1-2: Pingala, Kedara and Prakrta Paingala; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`05-03`](https://zbmath.org/classification/?q=cc%3A05-03) History of combinatorics | broader external class | (provisional) | code and label 'History of combinatorics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.1: ranking and unranking of binary n-tuples in antiquity; match strength is a classification judgement, not yet second-read |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q15904388`](https://www.wikidata.org/wiki/Q15904388) | related | (provisional) | Wikidata item 'Sanskrit prosody' (Vedic-era study of poetic metre and verse, one of six Vedangas), enwiki sitelink en:Sanskrit_prosody, fetched from Special:EntityData rev 2517487104 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the procedures are those of the Sanskrit prosodists (Pingala, Kedara) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Sanskrit_prosody`](https://en.wikipedia.org/wiki/Sanskrit_prosody) | related | (provisional) | enwiki sitelink of Wikidata Q15904388 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the procedures are those of the Sanskrit prosodists (Pingala, Kedara) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
