# Subtractive lagged Fibonacci generator (lags 100 and 37)

> A deterministic recurrence on 100 residues modulo 2^30, used by the integer generator in Volume 2 section 3.6. Its fractional companion uses addition modulo one; the two companions have different streams.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/subtractive-lagged-fibonacci-generator/

Concept `subtractive-lagged-fibonacci-generator`, type algorithm.

# Subtractive lagged Fibonacci generator (lags 100 and 37)

A deterministic recurrence on 100 residues modulo 2^30, used by the integer generator in Volume 2 section 3.6. Its fractional companion uses addition modulo one; the two companions have different streams.

- **Record**: `subtractive-lagged-fibonacci-generator` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/subtractive-lagged-fibonacci-generator.toml))
- **Type**: algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** (`unknown`; provisional): Let M = 2^30. A state consists of 100 integers in \[0,M); subsequent values satisfy X_j = (X_{j-100} - X_{j-37}) mod M. The state, not a single last value, determines the future.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-testu01-uknuth-c) lines 421-440; historical 2002 mirror; book page unknown
- **assumption** (`unknown`; provisional): The bit-mask implementation computes (x-y) & (2^30-1), and the author explicitly requires two's-complement arithmetic. Inputs are residues, so each difference fits in a signed integer of at least 32 bits.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-testu01-uknuth-c) lines 419-424; historical 2002 mirror; book page unknown

### How it works

- **invariant** (`unknown`; provisional): Editorial deduction: reduction by M preserves 0 \<= X_j \< M. A state with all entries even remains even; an all-zero state remains zero. Thus arbitrary state loading cannot inherit guarantees proved only for the prescribed initialization.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-testu01-uknuth-c) lines 421-440; historical 2002 mirror; book page unknown
- **invariant** (`unknown`; provisional): The fractional initialization uses ulp = 2^-52; with binary floating arithmetic of at least 53 significant bits, its sums of two grid points are exact and reducing a sum in \[0,2) by its integer part keeps the output on the 2^-52 grid in \[0,1). This arithmetic argument is editorial, not a source theorem.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-testu01-uknuth-c) lines 605-623,655-680; historical 2002 mirror; book page unknown

### Results

- **formula** (`unknown`; provisional): The normalized integer output U_j = X_j/2^30 lies on the grid {0,2^-30,...,1-2^-30}; it has 30 bits of resolution.
  Evidence: [testu01-uknuth.tex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-testu01-uknuth-tex) lines 35-42; historical 2002 mirror; book page unknown
- **formula** (`unknown`; provisional): The companion ranf_array uses U_j = (U_{j-100}+U_{j-37}) mod 1, with 100 fractions in \[0,1). This is an alternative generator, not the normalization of the subtractive integer stream.
  Evidence: [testu01-uknuth.tex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-testu01-uknuth-tex) lines 65-85; historical 2002 mirror; book page unknown
- **proof** (`unknown`; provisional): Editorial deduction: the recurrence is reversible on states because X_{j-100} = (X_j + X_{j-37}) mod M. Therefore the finite state transition is a permutation: every starting state is on a cycle, but this alone says neither that all cycles have one length nor that samples are statistically independent.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-testu01-uknuth-c) lines 421-440; historical 2002 mirror; book page unknown

### Limitations

- **limitation** (`unknown`; provisional): Neither supplied code nor the selected documentation proves an exact period, a discrepancy bound or cryptographic security. The recurrence and reproducibility checks do not establish independence. The full section's mathematical caveats and period proof remain unrecorded.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-testu01-uknuth-c) lines 418-440; historical 2002 mirror; book page unknown

## Where it is treated

| How | Section |
|---|---|
| defined | v2 [§3.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/v2/3.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Initialization and separation of lagged-generator streams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/lagged-generator-stream-separation/) | (provisional) | [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-testu01-uknuth-c) lines 464-493,657-681 |
| ← implemented by | [Buffered ran_array and ranf_array generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/ran-array-generator/) | (provisional) | [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-testu01-uknuth-c) lines 421-440,605-630 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`65C10`](https://zbmath.org/classification/?q=cc%3A65C10) Random number generation in numerical analysis | broader external class | (provisional) | code and label 'Random number generation in numerical analysis' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a random number generator |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`11K45`](https://zbmath.org/classification/?q=cc%3A11K45) Pseudo-random numbers; Monte Carlo methods | related | (provisional) | code and label 'Pseudo-random numbers; Monte Carlo methods' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: pseudo-random numbers |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/acm-ccs-2012/) | `10002950.10003648.10003670.10003687` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics → Probabilistic reasoning algorithms → Random number generation' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: random number generation |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/wikidata/) | [`Q2719731`](https://www.wikidata.org/wiki/Q2719731) | broader external class | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Lagged Fibonacci generator' is about Q2719731 ('Lagged Fibonacci generator') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: the lagged Fibonacci family; this record is the lags-100-and-37 subtractive member |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/wikipedia/) | `en:Lagged Fibonacci generator` | broader external class | (provisional) | article title confirmed as the enwiki sitelink of Q2719731 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q2719731 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
