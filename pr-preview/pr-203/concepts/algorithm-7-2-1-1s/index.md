# Algorithm 7.2.1.1S (Generic shift register generation)

> Visits all m-ary n-tuples by repeatedly shifting in a new digit computed from the last n digits by a successor function f; valid exactly when f defines an m-ary de Bruijn cycle. Heading at pf2a p.22.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1s/

Concept `algorithm-7-2-1-1s`, type algorithm.

# Algorithm 7.2.1.1S (Generic shift register generation)

Visits all m-ary n-tuples by repeatedly shifting in a new digit computed from the last n digits by a successor function f; valid exactly when f defines an m-ary de Bruijn cycle. Heading at pf2a p.22.

- **Record**: `algorithm-7-2-1-1s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-1s.toml))
- **Type**: algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/), p. 22 (draft pagination); observed): Generic shift-register generation: given a successor function f of n m-ary digits, start from the all-zero window, repeatedly append a_k = f(previous n digits) and visit the window of the last n digits; it visits all m^n n-tuples (stopping after m^n visits) exactly when f defines a de Bruijn cycle.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.22 Algorithm S

### Cost and measurements

- **data** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/), p. 22 (draft pagination); observed): Exactly m!^(m^(n-1))/m^n functions f are valid (exercise 2.3.4.2-23); the text names three efficiently computable families: the almost-linear recurrence (55), Algorithms R and D, and prime concatenation (Algorithm F).
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) p.22; reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: count of cycles (closed successor functions); literal Algorithm S validity admits m times as many f (finding) ([`research/verify/pf2a-debruijn-computed/data/misc-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/misc-output.tsv))

## Where it is treated

| How | Section |
|---|---|
| defined | `pf2a:7.2.1.1:alg-S` (no unit record yet) |
| defined | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/de-bruijn-cycle/) | (observed) | pf2a p.22 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz)): valid f correspond to de Bruijn cycles |
| ← specialised by | [Algorithm 7.2.1.1A (Almost-linear bit-shift generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1a/) | (observed) | pf2a p.23 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz)): the case m = 2 of recurrence (55) used as Algorithm S's f |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [pf2a-debruijn-computed](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/verify/pf2a-debruijn-computed/) | `research/verify/pf2a-debruijn-computed/` | 4 observation | 6 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`94A55`](https://zbmath.org/classification/?q=cc%3A94A55) Shift register sequences and sequences over finite alphabets in information and communication theory | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 94A55 'Shift register sequences and sequences over finite alphabets in information and communication theory'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q746165`](https://www.wikidata.org/wiki/Q746165) | related | (provisional) | Wikidata item 'shift register' (cascade of flip-flops sharing the same clock, in which the output of each flip-flop is connected to the input of the next flip-flop in the chain, resulting in a circuit that shifts by one position the bit array stored in it), enwiki sitelink en:Shift_register, fetched from Special:EntityData rev 2548861619 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the algorithm generates sequences by a shift register |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Shift_register`](https://en.wikipedia.org/wiki/Shift_register) | related | (provisional) | enwiki sitelink of Wikidata Q746165 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the algorithm generates sequences by a shift register |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
