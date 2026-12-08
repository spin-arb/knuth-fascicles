# MMIX trips and traps (interrupts)

> MMIX's two kinds of program interruption: a trip transfers control to a handler in the user's own program (chiefly for enabled arithmetic exceptions), a trap to the operating system; special registers record the interrupted state and RESUME returns.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-interrupts/

Concept `mmix-interrupts`, type machine.

# MMIX trips and traps (interrupts)

MMIX's two kinds of program interruption: a trip transfers control to a handler in the user's own program (chiefly for enabled arithmetic exceptions), a trap to the operating system; special registers record the interrupted state and RESUME returns.

- **Record**: `mmix-interrupts` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mmix-interrupts.toml))
- **Type**: machine
- **Aliases**: trip, trap, TRIP, TRAP, RESUME, trip handler, trap handler

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/), p. 18 (draft pagination); observed): Eight arithmetic exceptions in the order DVWIOUZX (integer divide check, integer overflow, float-to-fix overflow, invalid, floating overflow, underflow, division by zero, inexact). The low byte of rA holds their event bits, the next byte their enable bits, then two bits of rounding mode; the other 46 bits are zero.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.18
- **assumption** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.4.3´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/), p. 89 (draft pagination); observed): IEEE floating point asymmetry: an underflow is reported only if the underflow trip is enabled or the result is also inexact; the simulator of Section 1.4.3´ enables its own underflow trip to record exact denormal results.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.89

### How it works

- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/), p. 18 (draft pagination); observed): An exception whose enable bit is 0 just sets its event bit; an enabled one trips to location #10 for D, #20 for V, ..., #80 for X (the leftmost of several enabled exceptions wins); TRIP forces a trip to #00. On a trip rB gets $255, $255 gets rJ, rW the next address, rX has its sign bit set over the tripping instruction, and rY, rZ the operands (for a store, the address and the value).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.18
- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/), p. 18 (draft pagination); observed): TRAP is the analogue for the operating system, using rBB, rWW, rXX, rYY, rZZ and the handler address in rT; dynamic traps from external interrupts (rK AND rQ nonzero) go to rTT. TRAP 0 (the all-zero tetrabyte) is the normal way to end a program, and other TRAP codes give the simulator's primitive input/output (Fopen, Fclose, Fread, Fgets, Fgetws, Fwrite, Fputs, Fputws, Fseek, Ftell).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) pp.18-19, 40-43
- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/), p. 19 (draft pagination); observed): RESUME 0: if rX is negative, continue at rW; if rX's leading byte is zero, execute the instruction in rX's lower half as though it stood at rW - 4 (usable even without an interrupt); other leading bytes ('ropcodes') are system actions. Exercise 1.4.3´-14 specifies ropcodes 1 (perform the inserted instruction with rY and rZ as operands) and 2 (set $X to rZ and raise a chosen set of exceptions).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.19, p.92 (exercise 1.4.3´-14)

## Where it is treated

| How | Section |
|---|---|
| defined | v1f1 [§1.3.1´ Description of MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/) |
| occurs | v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/) |
| occurs | v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-computer/) | (observed) | v1f1:1.3.1´ p.18 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz)) |
| ← implemented by | [The MMIX simulator written in MMIX (Section 1.4.3´)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-simulator/) | (observed) | v1f1:1.4.3´ pp.89-90 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68M07`](https://zbmath.org/classification/?q=cc%3A68M07) Mathematical problems of computer architecture | broader external class | (provisional) | MSC2020 'Mathematical problems of computer architecture'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68N25`](https://zbmath.org/classification/?q=cc%3A68N25) Theory of operating systems | related | (provisional) | MSC2020 'Theory of operating systems'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q220764`](https://www.wikidata.org/wiki/Q220764) | broader external class | (provisional) | Wikidata item 'interrupt' (signal to the processor emitted by hardware or software indicating an event that needs immediate attention), enwiki sitelink en:Interrupt, fetched from Special:EntityData rev 2497043814 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: trips and traps are MMIX's interrupts |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Interrupt`](https://en.wikipedia.org/wiki/Interrupt) | broader external class | (provisional) | enwiki sitelink of Wikidata Q220764 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: trips and traps are MMIX's interrupts |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q3447554`](https://www.wikidata.org/wiki/Q3447554) | narrower external class | (provisional) | Wikidata item 'trap' (program interrupt caused by an exceptional condition), enwiki sitelink en:Trap_(computing), fetched from Special:EntityData rev 1968816255 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: traps are one of the two kinds the record covers |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Trap_(computing)`](https://en.wikipedia.org/wiki/Trap_(computing)) | narrower external class | (provisional) | enwiki sitelink of Wikidata Q3447554 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: traps are one of the two kinds the record covers |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1322057`](https://www.wikidata.org/wiki/Q1322057) | related | (provisional) | Wikidata item 'MMIX' (hypothetical RISC architecture designed by Donald Knuth), enwiki sitelink en:MMIX, fetched from Special:EntityData rev 2498131275 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: a feature of MMIX |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:MMIX`](https://en.wikipedia.org/wiki/MMIX) | related | (provisional) | enwiki sitelink of Wikidata Q1322057 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: a feature of MMIX |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
