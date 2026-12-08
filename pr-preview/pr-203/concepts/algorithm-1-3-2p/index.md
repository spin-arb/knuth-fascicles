# Algorithm 1.3.2´P (Print table of 500 primes)

> Builds a table of the first 500 primes by trial division of odd candidates by the primes already found, stopping a candidate's trials once the quotient does not exceed the divisor, then prints them in 10 columns of 50; Program P is its MMIXAL realisation.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-1-3-2p/

Concept `algorithm-1-3-2p`, type algorithm.

# Algorithm 1.3.2´P (Print table of 500 primes)

Builds a table of the first 500 primes by trial division of odd candidates by the primes already found, stopping a candidate's trials once the quotient does not exceed the divisor, then prints them in 10 columns of 50; Program P is its MMIXAL realisation.

- **Record**: `algorithm-1-3-2p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-1-3-2p.toml))
- **Type**: algorithm
- **Aliases**: Algorithm P (Section 1.3.2´), Program P, table of primes by trial division

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/), p. 32 (draft pagination); observed): Output: a title line and 50 lines holding PRIME\[m\], PRIME\[50+m\], ..., PRIME\[450+m\] as four-digit decimals; the table runs from 0002 to 3571 (the 500th prime), with 0229 heading the last row of the first column.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.32; recomputed ([`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt))

### How it works

- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/), p. 32 (draft pagination); observed): Steps P1-P8 fill the table: start with 2 and candidate 3; for each odd candidate n divide by PRIME\[2\], PRIME\[3\], ... until a remainder is zero (not prime) or the quotient is at most the divisor (prime, recorded); P9-P11 print.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.32
- **construction** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/), p. 33 (draft pagination); observed): Program P counts registers toward zero (jj is negative and reaches 0 at the 500th prime), stores the table as wydes in the data segment, and converts to decimal by repeated division by 10 into a buffer preloaded with ' 0000'.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) pp.33-37

### Results

- **proof** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.3.2´, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/exercises/), p. 100 (draft pagination); observed): When no prime p = PRIME\[k\] so far divides n and the quotient q \<= p, then n = pq + r \< p^2 + p \< (p+1)^2, so any prime divisor would exceed sqrt(n): n is prime. The table never runs short because Bertrand's postulate puts the next prime below p_k^2 + p_k.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.100 (answer 11)

### Cost and measurements

- **data** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/), p. 37 (draft pagination); observed): DIV in line 27 executes 9538 times; steps P1-P8 cost 641543 oops and P9-P11 124559 oops (excluding operating-system time), both recomputed exactly; the printed mems (10036 and 2804) recompute as 10037 and 2803 under Table 1's one mem per load or store, with the same total 12840.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.37; [`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | `v1f1:1.3.2´:alg-P` (no unit record yet) |
| occurs | `v1f1:1.3.2´:prog-P` (no unit record yet) |
| occurs | `v1f1:1.3.2´:fig-14` (no unit record yet) |
| occurs | `v1f1:1.3.2´:fig-15` (no unit record yet) |
| occurs | v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/) |
| defines (unit record) | v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [MMIXAL (the MMIX assembly language)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmixal/) | (observed) | v1f1:1.3.2´ pp.32-37 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz)) |
| → requires | [MMIX running-time model (mems and oops)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-timing-model/) | (observed) | v1f1:1.3.2´ p.37 reports its cost in mems and oops ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [v1f1-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/v1f1-concepts/) | `research/inventory/v1f1-concepts/` | 5 observation, 2 lead | 6 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11Y11`](https://zbmath.org/classification/?q=cc%3A11Y11) Primality | related | (provisional) | MSC2020 'Primality'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11A41`](https://zbmath.org/classification/?q=cc%3A11A41) Primes | related | (provisional) | MSC2020 'Primes'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1333681`](https://www.wikidata.org/wiki/Q1333681) | broader external class | (provisional) | Wikidata item 'Trial division' (primality test), enwiki sitelink en:Trial_division, fetched from Special:EntityData rev 2306483585 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record's table of primes is built by trial division |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Trial_division`](https://en.wikipedia.org/wiki/Trial_division) | broader external class | (provisional) | enwiki sitelink of Wikidata Q1333681 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record's table of primes is built by trial division |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
