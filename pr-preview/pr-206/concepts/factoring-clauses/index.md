# Factoring as SAT (factor_fifo, factor_lifo, factor_rand)

> Clauses asking whether a given (m+n)-bit z is a product of an m-bit and an n-bit number, built from a Dadda-style multiplier chain via Tseytin encoding; Knuth's benchmark families differ only in which bits are added first.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/factoring-clauses/

Concept `factoring-clauses`, type problem.

# Factoring as SAT (factor_fifo, factor_lifo, factor_rand)

Clauses asking whether a given (m+n)-bit z is a product of an m-bit and an n-bit number, built from a Dadda-style multiplier chain via Tseytin encoding; Knuth's benchmark families differ only in which bits are added first.

- **Record**: `factoring-clauses` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/factoring-clauses.toml))
- **Type**: problem
- **Aliases**: factor_fifo(m,n,z), factor_lifo(m,n,z), factor_rand(m,n,z,s)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 8 (draft pagination); observed): Given z = (z_{m+n}...z1)_2, decide whether z = x\*y with x of m bits and y of n bits; for m = 2, n = 3 the long-multiplication relations (22) are satisfiable for z = 21 and unsatisfiable for z = 19.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.8
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 10 (draft pagination); observed): factor_fifo(m,n,z), factor_lifo(m,n,z) and factor_rand(m,n,z,s) take the three bits of each full adder first-in-first-out (bin as a queue), last-in-first-out (as a stack), or at random with seed s.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.10

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 9 (draft pagination); observed): Napier-Dadda scheme: put each product bit x_i AND y_j into bin\[i+j\] (bin sizes 0, 1, 2, ..., m, ..., m, ..., 2, 1 with n-m+1 copies of m when m \<= n); process bins upward, outputting a single bit, half-adding two, or full-adding any three (sum back in bin\[k\], carry to bin\[k+1\]) until one bit remains (exercise 41 counts the work).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.9

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 10 (draft pagination); observed): Factoring by SAT uses no number theory (no gcds, no Fermat), so it cannot compete with Section 4.5.4's methods; its value is that the clauses combine freely with other constraints.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.10

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 9 (draft pagination); observed): The bin scheme goes back to John Napier's Rabdologiae (Edinburgh, 1617), pp.137-143, as modernised by Luigi Dadda, Alta Frequenza 34 (1964), 349-356.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/satisfiability-problem/) | (observed) | pf6a pp.8-10 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| → requires | [Tseytin encoding of a Boolean chain](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/tseytin-encoding/) | (observed) | pf6a p.9 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| → requires | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/boolean-chain/) | (observed) | pf6a p.9 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`11Y05`](https://zbmath.org/classification/?q=cc%3A11Y05) | related | (provisional) | code and label 'Factorization' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q5207932`](https://www.wikidata.org/wiki/Q5207932) | related | (provisional) | Wikidata item 'Dadda multiplier' (enwiki sitelink by title) read through the Wikidata Query Service 2026-12-08 ([`research/inventory/pf6a-sat-applications/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/wqs-20261208.json)); match strength is a classification judgement; related: the record's bin scheme is Dadda's multiplier |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
