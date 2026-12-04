# Nim multiplication (Conway's field)

> Conway's recursive nim product, defined with mex and nim sums, which with nim addition makes the nonnegative integers a field with subfields of order 2^(2^n).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/concepts/nim-multiplication/

Concept `nim-multiplication`, type mathematical-object.

# Nim multiplication (Conway's field)

Conway's recursive nim product, defined with mex and nim sums, which with nim addition makes the nonnegative integers a field with subfields of order 2^(2^n).

- **Record**: `nim-multiplication` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/nim-multiplication.toml))
- **Type**: mathematical-object
- **Aliases**: nim product, Conway's field, On_2

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/works/pf1a/7.1.3/exercises/), p. 52 (draft pagination); observed): x (x) y = mex{(x (x) j) ^ (i (x) y) ^ (i (x) j) : 0 \<= i \< x, 0 \<= j \< y} (pf1a exercise 10 \[HM40\], p.52). Claims to prove: nim sum ^ and nim product make the nonnegative integers a field (Conway's field); x, y \< 2^(2^n) implies x (x) y \< 2^(2^n), so there are subfields of order 2^(2^n); and 2^(2^n) (x) y = 2^(2^n) y for y \< 2^(2^n); efficient computation is part of the exercise. The answer (p.71ff) builds the field laws step by step (cancellation, distributive law).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/sources/#src-fasc1a-ps-gz) p.52, p.71

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/concepts/minimal-excludant/) | (observed) | pf1a exercise 10 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/sources/#src-fasc1a-ps-gz)) |
| → requires | [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/concepts/nim-sum/) | (observed) | pf1a exercise 10 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/concepts/minimal-excludant/) | (observed) | pf1a exercise 10 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/classifications/oeis/) | [`A051775`](https://oeis.org/A051775) | exact match | (provisional) | OEIS A051775 name read 2026-12-04: 'Table T(n,m) = Nim-product of n and m, read by antidiagonals, for n >= 0, m >= 0.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/classifications/msc2020/) | [`12E20`](https://zbmath.org/classification/?q=cc%3A12E20) | related | (provisional) | code and label 'Finite fields (field-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/classifications/msc2020/) | [`91A46`](https://zbmath.org/classification/?q=cc%3A91A46) | related | (provisional) | code and label 'Combinatorial games' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/classifications/wikidata/) | [`Q2392819`](https://www.wikidata.org/wiki/Q2392819) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Nimber' is about Q2392819 ('nimber') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-44/classifications/wikipedia/) | [`en:Nimber`](https://en.wikipedia.org/wiki/Nimber) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
