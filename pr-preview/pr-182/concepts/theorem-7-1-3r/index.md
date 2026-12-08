# Theorem 7.1.3R (ruler function needs Omega(log log n) steps)

> Computing the ruler function with n-bit broadword chains, n = d 2^d, needs more than lg d steps that are not shifts.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/theorem-7-1-3r/

Concept `theorem-7-1-3r`, type theorem.

# Theorem 7.1.3R (ruler function needs Omega(log log n) steps)

Computing the ruler function with n-bit broadword chains, n = d 2^d, needs more than lg d steps that are not shifts.

- **Record**: `theorem-7-1-3r` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-3r.toml))
- **Type**: theorem
- **Aliases**: Theorem R (7.1.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/7.1.3/), p. 25 (draft pagination); observed): Statement (pf1a p.25): if n = d 2^d, every n-bit broadword chain that computes rho x for 0 \< x \< 2^n has more than lg d steps that are not shifts. Hence Omega(log log n).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz) p.25
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/7.1.3/), p. 25 (draft pagination); observed): Proof idea: with l nonshift steps, |S_r| \<= 2^l and B_r \<= 2^(2^l - 1). Apply Lemma B with p = d, q = 0: the 2^d powers of 2 whose d shifted copies avoid V_d0r give at least 2^d - 2^l d distinct outputs in the low d bits; if l \<= lg d this exceeds B_r unless d \<= 2.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz) p.25

### History

- **history** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/7.1.3/), p. 27 (draft pagination); observed): Credited (p.27) to Brodnik, Miltersen and Munro (1997), after Miltersen (1996).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz) p.27

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1a/7.1.3/) |
| defined | `v4f1:7.1.3:thm-R` (no unit record yet) |
| defined | `v4a:7.1.3:thm-R` (no unit record yet) |
| defines (unit record) | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Lemma 7.1.3B (few output patterns when input windows are zero)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/lemma-7-1-3b/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |
| → analyses | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/ruler-function/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Corollary 7.1.3L (binary logarithm needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/corollary-7-1-3l/) | (observed) | pf1a p.25 (same proof) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |
| ← proved by | [Lemma 7.1.3B (few output patterns when input windows are zero)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/lemma-7-1-3b/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Theorem 7.1.3R′ (ruler function on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/theorem-7-1-3r-prime/) | (observed) | pf1a p.26 (from chains to the RAM) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:108`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/errata/#all4a-pre-ps-gz-108) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4a/) | p. 157, replacement for the display in the proof of Theorem R | math | A display in the proof of Theorem R is corrected (a set of powers of 2 that misses a vector set V). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.25: Theorem R: the ruler function needs Omega(log log n) non-shift broadword steps, a lower bound; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikidata/) | [`Q111940079`](https://www.wikidata.org/wiki/Q111940079) | related | (observed) | Wikidata item 'ruler function' (two closely related integers functions), enwiki sitelink en:Ruler_function, fetched from Special:EntityData rev 2306947427 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a lower bound for the ruler function; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q111940079 label 'ruler function' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.25 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikipedia/) | [`en:Ruler_function`](https://en.wikipedia.org/wiki/Ruler_function) | related | (observed) | enwiki sitelink of Wikidata Q111940079 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a lower bound for the ruler function; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Ruler_function re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.25 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
