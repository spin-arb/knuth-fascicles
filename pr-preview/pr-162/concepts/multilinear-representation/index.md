# Multilinear representation (Zhegalkin polynomial)

> Every Boolean function is uniquely a sum modulo 2 of some of the 2^n monomials x_{i1}...x_{ik}, obtained by repeatedly splitting f = g XOR (h AND xn) with g = f(...,0) and h = f(...,0) XOR f(...,1).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/concepts/multilinear-representation/

Concept `multilinear-representation`, type mathematical-object.

# Multilinear representation (Zhegalkin polynomial)

Every Boolean function is uniquely a sum modulo 2 of some of the 2^n monomials x_{i1}...x_{ik}, obtained by repeatedly splitting f = g XOR (h AND xn) with g = f(...,0) and h = f(...,0) XOR f(...,1).

- **Record**: `multilinear-representation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/multilinear-representation.toml))
- **Type**: mathematical-object
- **Aliases**: algebraic normal form, Reed-Muller expansion, Zhegalkin polynomial

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf0b/7.1.1/), p. 6 (draft pagination); observed): Recursing on g and h down to constants and using x AND 0 = 0, x AND 1 = x XOR 0 = x gives a unique polynomial, linear in each variable, over the 2^n terms 1, x1, x2, x1x2, x3, ...; the constant 0 is needed only for f = 0 and the constant 1 only when f(0..0) = 1.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc0b-ps-gz) p.6
- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf0b/7.1.1/), p. 5 (draft pagination); observed): (16)-(17), after Zhegalkin (1928): f(x1..xn) = g(x1..x(n-1)) XOR (h(x1..x(n-1)) AND xn) with g = f(..., 0) and h = f(..., 0) XOR f(..., 1), where AND binds tighter than XOR.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc0b-ps-gz) p.5
- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf0b/7.1.1/), p. 4 (draft pagination); observed): x XOR y = (x + y) mod 2 (5), so XOR and AND are addition and multiplication in the two-element field; XOR is associative, x XOR x = 0, and (x XOR y) AND z = (x AND z) XOR (y AND z) (6).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc0b-ps-gz) p.4

### Examples

- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf0b/7.1.1/), p. 6 (draft pagination); observed): Worked instance: f(x,y,z) = (1 + xy + xz + yz + xyz) mod 2.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc0b-ps-gz) p.6

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf0b/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/concepts/bitwise-boolean-operations/) | (observed) | pf0b p.4 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:261`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/errata/#all4a-pre-ps-gz-261) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/v4a/) | p. 536, line 8 | wording | A sentence on page 536 is rewritten to describe the latter expansion, with k stars, as a k-variable form. | (observed) |
| [`all4a-pre.ps.gz:280`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/errata/#all4a-pre-ps-gz-280) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/v4a/) | p. 556, lines 4{6 | answer | Lines 4-6 of page 556 are replaced by an explicit example function whose Walsh-type coefficients are all zero but one, with the leading term of its multilinear representation. | (observed) |
| [`err4f0.textxt:33`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/errata/#err4f0-textxt-33) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/v4f0/) | p. 52, lines 16--17 | notation | The multilinear representation is also named the exclusive normal form. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.6: every Boolean function has a unique multilinear representation, a sum mod 2 of some of the 2^n monomials (19); a representation of Boolean functions; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.6: the mod-2 sum-of-monomials form is the ring-sum (Reed-Muller) expansion used in switching theory; associative, not hierarchical; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/wikidata/) | [`Q4370006`](https://www.wikidata.org/wiki/Q4370006) | exact match | (provisional) | Wikidata item 'Zhegalkin polynomial' (Closely related to ANF), enwiki sitelink en:Zhegalkin_polynomial, fetched from Special:EntityData rev 2467724642 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the item is the Zhegalkin polynomial, the record's alias |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/wikipedia/) | [`en:Zhegalkin_polynomial`](https://en.wikipedia.org/wiki/Zhegalkin_polynomial) | exact match | (provisional) | enwiki sitelink of Wikidata Q4370006 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the item is the Zhegalkin polynomial, the record's alias |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/wikidata/) | [`Q2154043`](https://www.wikidata.org/wiki/Q2154043) | close match | (provisional) | Wikidata item 'algebraic normal form' (algebraic normal form, closely related to Zhegalkin polynomial), enwiki sitelink en:Algebraic_normal_form, fetched from Special:EntityData rev 2307461753 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record's alias; the item is described as closely related to the Zhegalkin polynomial |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/wikipedia/) | [`en:Algebraic_normal_form`](https://en.wikipedia.org/wiki/Algebraic_normal_form) | close match | (provisional) | enwiki sitelink of Wikidata Q2154043 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record's alias; the item is described as closely related to the Zhegalkin polynomial |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/wikidata/) | [`Q7306612`](https://www.wikidata.org/wiki/Q7306612) | related | (provisional) | Wikidata item 'Reed-Muller expansion' (no English description), enwiki sitelink en:Reed–Muller_expansion, fetched from Special:EntityData rev 2467732498 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record's alias names the Reed-Muller expansion |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/wikipedia/) | [`en:Reed–Muller_expansion`](https://en.wikipedia.org/wiki/Reed–Muller_expansion) | related | (provisional) | enwiki sitelink of Wikidata Q7306612 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record's alias names the Reed-Muller expansion |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
