# Algorithm 7.2.1.1A (Almost-linear bit-shift generation)

> Loopless binary shift-register generation of all n-bit vectors from a primitive trinomial or a product-form pentanomial whose offsets are tabulated in Table 1; the binary case of the almost-linear recurrence (55). Heading at pf2a p.23.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-1-1a/

Concept `algorithm-7-2-1-1a`, type algorithm.

# Algorithm 7.2.1.1A (Almost-linear bit-shift generation)

Loopless binary shift-register generation of all n-bit vectors from a primitive trinomial or a product-form pentanomial whose offsets are tabulated in Table 1; the binary case of the almost-linear recurrence (55). Heading at pf2a p.23.

- **Record**: `algorithm-7-2-1-1a` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-1a.toml))
- **Type**: algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2a/7.2.1.1/), p. 23 (draft pagination); observed): Binary case of the almost-linear recurrence (55): visits all 2^n bit vectors looplessly, using one offset s (Case 1, polynomial x^n + x^s + 1) or two offsets s, t (Case 2, x^n + (x^s + 1)(x^t + 1)) primitive mod 2.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc2a-ps-gz) p.23 Algorithm A

### How it works

- **method** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2a/7.2.1.1/), p. 23 (draft pagination); observed): Keep the n bits in a circular buffer with a moving origin k (initially the vector 1 0 ... 0); each step moves k and the tap indices (j = s, and in Case 2 also i = t, h = s+t) down by one mod n and XORs the tapped bits into the new position; the visited window is read from k downwards around the buffer. A counter r of consecutive zero bits ends the run when r = n-1, after which the all-zero vector is visited last.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc2a-ps-gz) p.23 steps A1-A6 (outline in own words); executed by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py); reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: steps A1-A6 executed literally visit all 2^n tuples for every valid Table 1 entry, n = 3..32 ([`research/verify/pf2a-debruijn-computed/data/alg_a-table1-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/alg_a-table1-output.tsv))

### Cost and measurements

- **data** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2a/7.2.1.1/), p. 23 (draft pagination); observed): Table 1 lists the smallest offsets for n = 3..32 (Stahnke 1973 goes to n = 168); for n = 32 eight (s,t) pairs work. Erratum err4f2.textxt:27: the n = 22 entry is s = 1 alone; the draft's extra pair (1, 7) is not primitive (with it the run closes after 262141 vectors).
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc2a-ps-gz) p.23 Table 1; err4f2.textxt:27; Table 1 entries n=3..18 and both n=22 readings executed by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py); reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: all 30 printed entries read at 220 dpi; 29 primitive and minimal (lexicographic), n = 22's (1,7) closes after 262141 and s = 1 works (err4f2.textxt:27); n = 32 has exactly eight pairs s<t, s+t<32 ([`research/verify/pf2a-debruijn-computed/data/alg_a-table1-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/alg_a-table1-output.tsv))

### Limitations

- **limitation** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2a/7.2.1.1/), p. 24 (draft pagination); observed): Suitable s (or s, t) almost certainly exist for every n, but a proof of existence is beyond current knowledge (p.23-24).
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc2a-ps-gz) p.23-24

### History

- **history** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2a/7.2.1.1/), p. 23 (draft pagination); observed): The almost-linear construction goes back to W. Mantel, Nieuw Archief voor Wiskunde (2) 1 (1897), 172-184.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc2a-ps-gz) p.23

## Where it is treated

| How | Section |
|---|---|
| defined | `pf2a:7.2.1.1:alg-A` (no unit record yet) |
| defined | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4a/7.2.1.1/) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2a/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Algorithm 7.2.1.1S (Generic shift register generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-1-1s/) | (observed) | pf2a p.23 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc2a-ps-gz)): the case m = 2 of recurrence (55) used as Algorithm S's f |
| → requires | [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/de-bruijn-cycle/) | (observed) | pf2a p.23-24 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc2a-ps-gz)): the first (algebraic) construction of de Bruijn cycles |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [debruijn-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/debruijn-operative-readback/) | `research/inventory/debruijn-operative-readback/` | 4 observation, 1 counterexample | 1 |
| [pf2a-debruijn-computed](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/verify/pf2a-debruijn-computed/) | `research/verify/pf2a-debruijn-computed/` | 4 observation | 6 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`94A55`](https://zbmath.org/classification/?q=cc%3A94A55) Shift register sequences and sequences over finite alphabets in information and communication theory | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 94A55 'Shift register sequences and sequences over finite alphabets in information and communication theory'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q6675889`](https://www.wikidata.org/wiki/Q6675889) | broader external class | (observed) | Wikidata item 'loopless algorithm' (imperative algorithm that generates successive combinatorial objects in constant time and the first object in linear time), enwiki sitelink en:Loopless_algorithm, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary calls the generation loopless; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Loopless_algorithm`](https://en.wikipedia.org/wiki/Loopless_algorithm) | broader external class | (observed) | enwiki sitelink of Wikidata Q6675889 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary calls the generation loopless; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q681101`](https://www.wikidata.org/wiki/Q681101) | related | (observed) | Wikidata item 'linear feedback shift register' (type of shift register in computing), enwiki sitelink en:Linear-feedback_shift_register, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary names shift-register generation from a primitive trinomial (a linear recurrence mod 2); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Linear-feedback_shift_register`](https://en.wikipedia.org/wiki/Linear-feedback_shift_register) | related | (observed) | enwiki sitelink of Wikidata Q681101 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary names shift-register generation from a primitive trinomial (a linear recurrence mod 2); match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
