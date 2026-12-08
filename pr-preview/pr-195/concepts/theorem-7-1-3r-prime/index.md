# Theorem 7.1.3R′ (ruler function on a basic RAM)

> A basic n-bit RAM with memory n^(1-2^-e) needs at least lg lg n - e steps for the ruler function, as n grows.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/theorem-7-1-3r-prime/

Concept `theorem-7-1-3r-prime`, type theorem.

# Theorem 7.1.3R′ (ruler function on a basic RAM)

A basic n-bit RAM with memory n^(1-2^-e) needs at least lg lg n - e steps for the ruler function, as n grows.

- **Record**: `theorem-7-1-3r-prime` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-3r-prime.toml))
- **Type**: theorem
- **Aliases**: Theorem R' (7.1.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1a/7.1.3/), p. 26 (draft pagination); observed): Statement (pf1a p.26): let epsilon = 2^(-e). A basic n-bit RAM with memory parameter m \<= n^(1 - epsilon) requires at least lg lg n - e steps to evaluate the ruler function rho x, as n -\> infinity.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz) p.26
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1a/7.1.3/), p. 26 (draft pagination); observed): Proof sketch: with n = 2^(2^(e+f)), an omniscient observer constructs, for a suitable class of inputs that all take the same branches, shift amounts and memory addresses, a broadword chain (exercise 124), whose length is at least f by the earlier methods. The text concedes lg lg n never exceeds 6 in practice.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz) p.26

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1a/7.1.3/) |
| defined | `v4f1:7.1.3:thm-R-prime` (no unit record yet) |
| defined | `v4a:7.1.3:thm-R-prime` (no unit record yet) |
| defines (unit record) | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Basic RAM (abstract reduced-instruction-set computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/basic-ram/) | (observed) | pf1a p.26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz)) |
| → generalises | [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/theorem-7-1-3r/) | (observed) | pf1a p.26 (from chains to the RAM) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz)) |
| → analyses | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/ruler-function/) | (observed) | pf1a p.26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.26: Theorem R': a lower bound on the steps a basic RAM needs for the ruler function; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q111940079`](https://www.wikidata.org/wiki/Q111940079) | related | (observed) | Wikidata item 'ruler function' (two closely related integers functions), enwiki sitelink en:Ruler_function, fetched from Special:EntityData rev 2306947427 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a lower bound for the ruler function; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q111940079 label 'ruler function' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.26 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | [`en:Ruler_function`](https://en.wikipedia.org/wiki/Ruler_function) | related | (observed) | enwiki sitelink of Wikidata Q111940079 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a lower bound for the ruler function; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Ruler_function re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.26 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
