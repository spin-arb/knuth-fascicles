# Buffered ran_array and ranf_array generators

> Array generation with explicit state continuation, plus the exercise 3.6-15 sampling interface that retains 100 values out of every 1009 generated values.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/ran-array-generator/

Concept `ran-array-generator`, type program.

# Buffered ran_array and ranf_array generators

Array generation with explicit state continuation, plus the exercise 3.6-15 sampling interface that retains 100 values out of every 1009 generated values.

- **Record**: `ran-array-generator` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ran-array-generator.toml))
- **Type**: program

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** (`unknown`; provisional): After initialization, ran_array(aa,n) requires n \>= 100 and destination space for n integers. It returns n consecutive recurrence values and advances the stored 100-value state by n positions. ranf_array has the same contract for fractions.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-testu01-uknuth-c) lines 429-440,612-623; historical 2002 mirror; book page unknown

### How it works

- **method** (`unknown`; provisional): Copy the 100 stored values into the start of the destination, extend the recurrence through position n-1, then compute the next 100 values into the persistent state. In the last 63 updates, the short-lag operand is already in the newly written state.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-testu01-uknuth-c) lines 437-440,620-623; historical 2002 mirror; book page unknown
- **method** (`unknown`; provisional): A negative sentinel is placed at buffer index 100, beyond all valid nonnegative output values. The pointer advances through retained values until the sentinel triggers refilling. Reinitialization must also reset that pointer; otherwise leftover buffered values would belong to the old stream.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-testu01-uknuth-c) lines 448-457,492-493; historical 2002 mirror; book page unknown
- **construction** (`unknown`; provisional): The exercise 3.6-15 interface fills a 1009-element buffer, returns its entries 0 through 99, and refills instead of exposing entries 100 through 1008. Its j-th scalar value (zero-based) is therefore X_{1009\*floor(j/100)+(j mod 100)} relative to the initialized recurrence.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-testu01-uknuth-c) lines 443-457,626-640; historical 2002 mirror; book page unknown
- **invariant** (`unknown`; provisional): Editorial invariant: if the entry state is (X_t,...,X_{t+99}), output aa\[j\] is X_{t+j} for 0 \<= j \< n and the exit state is (X_{t+n},...,X_{t+n+99}). Induction over the two tail loops explains why computing the next state does not consume an extra 100 output values.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-testu01-uknuth-c) lines 437-440,620-623; historical 2002 mirror; book page unknown

### Cost and measurements

- **cost** (`unknown`; provisional): Editorial count: one n-value array call copies 100 words and computes exactly n recurrence operations: n-100 inside the output and 100 for the next state. Persistent state is 100 words and the caller supplies n output words.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-testu01-uknuth-c) lines 437-440; historical 2002 mirror; book page unknown
- **cost** (`unknown`; provisional): The retained fraction is 100/1009; 909 recurrence values per refill are discarded. Amortized recurrence work is 1009/100 operations per returned scalar, plus copying and control costs. This is a deterministic decimation rule, not a bound on statistical error.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-testu01-uknuth-c) lines 443-457; historical 2002 mirror; book page unknown
- **data** (`unknown`; provisional): With seed 310952, 2009 calls of length 1009 and 1009 calls of length 2009 both leave integer state\[0\] = 995235265 and fractional state\[0\] = 0.36410514377569680455 (rounded decimal). Both paths advance 2027081 recurrence positions. These were computed from the pinned code by the investigation harness; this is a batching check, not a randomness test.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-testu01-uknuth-c) lines 429-440,464-493,612-623,647-680; historical 2002 mirror; [`research/inventory/v2-lagged-generators/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-lagged-generators/tools/check.py); book page unknown

### Limitations

- **limitation** (`unknown`; provisional): The historical mirrored routines require initialization before use. Current Stanford versions add automatic seed 314159, but that behavior is absent from this pin. The routines use global state; interleaving two logical streams through the same globals is not supported.
  Evidence: [testu01-uknuth.tex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-testu01-uknuth-tex) lines 10-12; historical 2002 mirror; book page unknown

## Where it is treated

| How | Section |
|---|---|
| defined | v2 [§3.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/v2/3.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Subtractive lagged Fibonacci generator (lags 100 and 37)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/subtractive-lagged-fibonacci-generator/) | (provisional) | [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-testu01-uknuth-c) lines 421-440,605-630 |
| → requires | [Initialization and separation of lagged-generator streams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/lagged-generator-stream-separation/) | (provisional) | [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-testu01-uknuth-c) lines 443-444,464-493 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [Volume 2 lagged generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/research/inventory/v2-lagged-generators/) | `research/inventory/v2-lagged-generators/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/msc2020/) | [`65C10`](https://zbmath.org/classification/?q=cc%3A65C10) Random number generation in numerical analysis | broader external class | (observed) | code and label 'Random number generation in numerical analysis' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a random number generator routine; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/msc2020/) | [`11K45`](https://zbmath.org/classification/?q=cc%3A11K45) Pseudo-random numbers; Monte Carlo methods | related | (observed) | code and label 'Pseudo-random numbers; Monte Carlo methods' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: pseudo-random numbers; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/acm-ccs-2012/) | `10002950.10003648.10003670.10003687` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics → Probabilistic reasoning algorithms → Random number generation' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: random number generation; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/wikidata/) | [`Q2719731`](https://www.wikidata.org/wiki/Q2719731) | related | (observed) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Lagged Fibonacci generator' is about Q2719731 ('Lagged Fibonacci generator') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: the generator family it implements (record relation implements subtractive-lagged-fibonacci-generator); match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/wikipedia/) | `en:Lagged Fibonacci generator` | related | (observed) | article title confirmed as the enwiki sitelink of Q2719731 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q2719731; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
