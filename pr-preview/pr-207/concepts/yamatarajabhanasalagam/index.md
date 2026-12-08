# yamatarajabhanasalagam (mnemonic de Bruijn cycle)

> A ten-syllable Sanskrit nonsense word whose syllable quantities, short and long, contain every three-syllable meter exactly once, each just after its code name; traced at least to C. P. Brown's Sanskrit Prosody (1869), it is the earliest known appearance of a binary de Bruijn sequence.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/yamatarajabhanasalagam/

Concept `yamatarajabhanasalagam`, type historical-note.

# yamatarajabhanasalagam (mnemonic de Bruijn cycle)

A ten-syllable Sanskrit nonsense word whose syllable quantities, short and long, contain every three-syllable meter exactly once, each just after its code name; traced at least to C. P. Brown's Sanskrit Prosody (1869), it is the earliest known appearance of a binary de Bruijn sequence.

- **Record**: `yamatarajabhanasalagam` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/yamatarajabhanasalagam.toml))
- **Type**: historical-note
- **Aliases**: yamatarajabhanasalagam, Pingala's ganas mnemonic

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/7.2.1.7/), p. 3 (draft pagination); observed): The quantities of ya ma ta ra ja bha na sa la gam are S L L L S L S S S L (S short, L long); its eight windows of three consecutive syllables are the eight 3-syllable meters, and the window starting at each of the first eight syllables is the meter that syllable names in (3).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz) p.3 (display (4), page image read); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) the quantity string is forced by the code names of (3) and its 8 windows are all distinct; read also on the page image of p.3

### History

- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/7.2.1.7/), p. 3 (draft pagination); observed): Origin obscure; Subhash Kak traced it at least to C. P. Brown's Sanskrit Prosody (1869), p.28, so it is the earliest known appearance of a de Bruijn cycle encoding binary n-tuples.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz) p.3

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/de-bruijn-cycle/) | (observed) | pf4b:7.2.1.7 p.3: a linear de Bruijn sequence of order 3 over {short, long} ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz)) |
| → requires | [Ranking and unranking of poetic meters (Indian prosody)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/indian-prosody-ranking/) | (provisional) | pf4b:7.2.1.7 p.2: it encodes Pingala's code names (3) ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf4b-history-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf4b-history-concepts/) | `research/inventory/pf4b-history-concepts/` | – | 3 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`01A32`](https://zbmath.org/classification/?q=cc%3A01A32) History of Indian mathematics | broader external class | (provisional) | code and label 'History of Indian mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.3: a Sanskrit mnemonic; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68R15`](https://zbmath.org/classification/?q=cc%3A68R15) Combinatorics on words | related | (provisional) | code and label 'Combinatorics on words' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.3: a word containing every 3-letter binary word once; match strength is a classification judgement, not yet second-read |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q1953457`](https://www.wikidata.org/wiki/Q1953457) | broader external class | (provisional) | Wikidata item 'De Bruijn sequence' (circular sequence of symbols that contains each possible length-k contiguous subsequence exactly once), enwiki sitelink en:De_Bruijn_sequence, fetched from Special:EntityData rev 2420471305 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the mnemonic's quantities form a binary de Bruijn cycle of order 3, so the item is a superclass the record names |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:De_Bruijn_sequence`](https://en.wikipedia.org/wiki/De_Bruijn_sequence) | broader external class | (provisional) | enwiki sitelink of Wikidata Q1953457 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the mnemonic's quantities form a binary de Bruijn cycle of order 3, so the item is a superclass the record names |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q15904388`](https://www.wikidata.org/wiki/Q15904388) | related | (provisional) | Wikidata item 'Sanskrit prosody' (Vedic-era study of poetic metre and verse, one of six Vedangas), enwiki sitelink en:Sanskrit_prosody, fetched from Special:EntityData rev 2517487104 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: a mnemonic of Sanskrit prosody |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Sanskrit_prosody`](https://en.wikipedia.org/wiki/Sanskrit_prosody) | related | (provisional) | enwiki sitelink of Wikidata Q15904388 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: a mnemonic of Sanskrit prosody |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
