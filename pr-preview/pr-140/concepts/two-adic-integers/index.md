# 2-adic integers (as the domain of bitwise arithmetic)

> Infinite binary strings with leftward carries, the domain in which Section 7.1.3 defines its bitwise operators; a method is '2-adic' when it is correct at every precision.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/concepts/two-adic-integers/

Concept `two-adic-integers`, type mathematical-object.

# 2-adic integers (as the domain of bitwise arithmetic)

Infinite binary strings with leftward carries, the domain in which Section 7.1.3 defines its bitwise operators; a method is '2-adic' when it is correct at every precision.

- **Record**: `two-adic-integers` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/two-adic-integers.toml))
- **Type**: mathematical-object
- **Aliases**: infinite-precision two's complement, 2-adic method

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf1a/7.1.3/), p. 2 (draft pagination); observed): Infinite binary strings (...x2 x1 x0)_2 with carries propagating leftward forever; Section 7.1.3 treats every integer, and every bitwise operation, in this setting (pf1a p.2; Section 4.1 exercise 31 for the theory). Negative means infinitely many leading 1s; fractions with odd denominators exist, e.g. the magic masks mu_k = -1/(2^(2^k)+1) (p.9, eq. (47)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc1a-ps-gz) p.2, p.9
- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf1a/7.1.3/), p. 21 (draft pagination); observed): A method is called 2-adic when it is correct for every precision, including infinite (x & -x extracts 2^(rho x) for any nonzero 2-adic x), in contrast with broadword methods whose cost or correctness depends on a word width n (p.21).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc1a-ps-gz) p.21

### Examples

- **example** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf1a/7.1.3/exercises/), p. 52 (draft pagination); observed): Exercise 4 (p.52) studies complement, negation, successor and predecessor as maps of infinite-precision integers.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc1a-ps-gz) p.52

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.2 (operators defined on 2-adic numbers) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/concepts/magic-masks/) | (observed) | pf1a p.9 eq. (47) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4a.textxt:63`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/errata/#err4a-textxt-63) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/v4a/) | p. 586, and page 587, new answer 23 | answer | New answer 23 spanning pages 586-587: closed forms for alternating-bit and block patterns, and a 2-adic-constant solution for part (b). | (observed) |
| [`err4f1.textxt:89`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/errata/#err4f1-textxt-89) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/v4f1/) | p. 186, new answer {(which will actually be on page 244)} | answer | Adds the answer to new exercise 218 (it is printed on page 244 for now): a table-driven algorithm computing a*x^y mod 2^d and a note on the inverse of an odd number mod 2^d. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/classifications/msc2020/) | [`11E95`](https://zbmath.org/classification/?q=cc%3A11E95) \(p\)-adic theory | related | (provisional) | code and label '\(p\)-adic theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader), pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: second reader disagrees, kept provisional: 11E95 'p-adic theory' sits under 11Exx 'Forms and linear algebraic groups' (the p-adic theory of quadratic forms); p.2 uses 2-adic integers as infinite bit strings for bitwise operations and says nothing about forms; further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label '\(p\)-adic theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…, digest checked) p.2: not confirmed: p.2 uses 2-adic integers as infinite bit strings on which &, \|, xor make sense; 11E95 sits under 11Exx forms and linear algebraic groups; this reader concurs with the 2026-12-08 dispute; 12J25 'Non-Archimedean valued fields' (read in the pinned file) is a candidate for a further reader, not added; left provisional |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/classifications/msc2020/) | [`11D88`](https://zbmath.org/classification/?q=cc%3A11D88) \(p\)-adic and power series fields | related | (provisional) | code and label '\(p\)-adic and power series fields' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader), pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: second reader disagrees, kept provisional: 11D88 'p-adic and power series fields' sits under 11Dxx 'Diophantine equations'; p.2 concerns no Diophantine equation; further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label '\(p\)-adic and power series fields' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…, digest checked) p.2: not confirmed: as for 11E95: 11D88 sits under 11Dxx Diophantine equations, which p.2 does not touch; this reader concurs with the 2026-12-08 dispute; left provisional |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/classifications/wikidata/) | [`Q311627`](https://www.wikidata.org/wiki/Q311627) | broader external class | (observed) | item Q311627 'p-adic number', enwiki sitelink 'P-adic number', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: 2-adic integers, infinite binary strings, as the domain of the bitwise operations; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'P-adic number' is about Q311627 ('p-adic number') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/classifications/wikipedia/) | [`en:P-adic_number`](https://en.wikipedia.org/wiki/P-adic_number) | broader external class | (observed) | 'P-adic number' is the enwiki sitelink of Q311627 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.2: 2-adic integers, infinite binary strings, as the domain of the bitwise operations; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
