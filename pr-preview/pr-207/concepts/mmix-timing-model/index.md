# MMIX running-time model (mems and oops)

> TAOCP's fixed-cost estimate of MMIX running time: every opcode costs an integer number of oops (upsilon, a pipelined clock cycle) plus mu for each memory reference (mem), so a run is reported as a mu + b upsilon.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mmix-timing-model/

Concept `mmix-timing-model`, type technique.

# MMIX running-time model (mems and oops)

TAOCP's fixed-cost estimate of MMIX running time: every opcode costs an integer number of oops (upsilon, a pipelined clock cycle) plus mu for each memory reference (mem), so a run is reported as a mu + b upsilon.

- **Record**: `mmix-timing-model` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mmix-timing-model.toml))
- **Type**: technique
- **Aliases**: mems and oops, upsilon and mu, Table 1 timing

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.1-prime/), p. 22 (draft pagination); observed): Upsilon ('oops') is the clock cycle of a pipelined implementation; mu is the average cost of a memory reference; a mem is one load or store. Times are written like 35mu + 1000upsilon, and the two units are kept separate because their ratio keeps changing with technology.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.22 (symbols checked on the rendered page)

### Cost and measurements

- **cost** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.1-prime/), p. 22 (draft pagination); observed): Table 1 defaults: most instructions 1 upsilon; loads and stores mu + upsilon; branches 1 if predicted correctly and 3 if not; floating operations mostly 4, FDIV and FSQRT 40; integer MUL 10, DIV 60; GO, PUSHGO and POP 3; TRAP and TRIP 5; RESUME 5; SAVE/UNSAVE 20 plus.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.20, 22
- **data** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/), p. 37 (draft pagination); observed): Applied to Program P: steps P1-P8 cost 641543 upsilon and steps P9-P11 124559 upsilon as printed, both recomputed exactly from line counts and Table 1. Total mems recompute to 12840 = 10037 + 2803; the draft prints the split as 10036mu and 2804mu (sum 12840), and Section 1.4.3´ reports the simulated rC as 12840mu + 766097upsilon, which is the two oops figures less the 5 of the final TRAP Halt.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.37, p.76; [`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt)

### Limitations

- **limitation** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.1-prime/), p. 22 (draft pagination); observed): Real times depend on instruction ordering, caching and fetch grouping (a DIV may cost one cycle if 60 other things can be done meanwhile; several LDBs may need one memory access), so mu is not constant; only the MMIXware meta-simulator, configured with cache, pipeline and prediction parameters, gives reliable behaviour, at the price of infinitely many configurations.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.22-23

## Where it is treated

| How | Section |
|---|---|
| defined | v1f1 [§1.3.1´ Description of MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.1-prime/) |
| occurs | v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/) |
| occurs | v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/) |
| occurs | v1f1 [§1.4.2´ Coroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.2-prime/) |
| occurs | v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.3-prime/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Algorithm 1.3.2´P (Print table of 500 primes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-1-3-2p/) | (observed) | v1f1:1.3.2´ p.37 reports its cost in mems and oops ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |
| ← required by | [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mmix-computer/) | (observed) | v1f1:1.3.1´ pp.21-23 and Table 1 attach a running time to every opcode ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |
| ← required by | [The MMIX simulator written in MMIX (Section 1.4.3´)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mmix-simulator/) | (observed) | v1f1:1.4.3´ p.76 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [v1f1-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/v1f1-concepts/) | `research/inventory/v1f1-concepts/` | 5 observation, 2 lead | 6 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (provisional) | MSC2020 'Analysis of algorithms'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68M20`](https://zbmath.org/classification/?q=cc%3A68M20) Performance evaluation, queueing, and scheduling in the context of computer systems | related | (provisional) | MSC2020 'Performance evaluation, queueing, and scheduling in the context of computer systems'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q1322057`](https://www.wikidata.org/wiki/Q1322057) | related | (provisional) | Wikidata item 'MMIX' (hypothetical RISC architecture designed by Donald Knuth), enwiki sitelink en:MMIX, fetched from Special:EntityData rev 2498131275 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: MMIX's running-time model |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:MMIX`](https://en.wikipedia.org/wiki/MMIX) | related | (provisional) | enwiki sitelink of Wikidata Q1322057 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: MMIX's running-time model |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
