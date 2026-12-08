# The MMIX simulator written in MMIX (Section 1.4.3´)

> A one-instruction-at-a-time simulator of user-level MMIX written in MMIXAL, the longest program in the book: simulated memory as a self-organizing list of 4096-byte chunks, simulated registers in arrays, a master info table per opcode, the register stack as a ring, and trip handling, with several pa

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-simulator/

Concept `mmix-simulator`, type program.

# The MMIX simulator written in MMIX (Section 1.4.3´)

A one-instruction-at-a-time simulator of user-level MMIX written in MMIXAL, the longest program in the book: simulated memory as a self-organizing list of 4096-byte chunks, simulated registers in arrays, a master info table per opcode, the register stack as a ring, and trip handling, with several parts left as exercises.

- **Record**: `mmix-simulator` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mmix-simulator.toml))
- **Type**: program
- **Aliases**: MMIX-in-MMIX simulator, MemFind, local register ring simulator

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.4.3´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/), p. 76 (draft pagination); observed): Input: a binary file of groups (lambda, x0, ..., x_{l-1}, 0) meaning M8\[lambda + 8k\] = x_k with each x_k nonzero; it then mimics MMIX from Main (or from #90 if an instruction is loaded there, for library initialisation), simulating only user instructions; privileged ones like LDVTS are errors and traps only perform the primitive I/O of Section 1.3.2´. It ignores pipelining, caches and virtual translation (the MMIXware meta-simulator covers those).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.76, p.91, pp.92-93 (exercise 20)

### How it works

- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.4.3´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/), p. 81 (draft pagination); observed): Each cycle: Fetch the instruction at inst_ptr (or the one inserted by RESUME), load packed flags f from the master table Info (Table 1, p.88: immediate Z, sources, destination, relative address, timing), gather operands, dispatch, store the result if X is a destination, merge new arithmetic exceptions into rA (suppressing exact underflow unless enabled) and trip if enabled, then Update the clocks.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) pp.81-82, 89-90
- **construction** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.4.3´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/), p. 77 (draft pagination); observed): Simulated memory: MemFind maps an address to its chunk by the leading 52 bits, chunks of 2^12 bytes held in nodes (KEY, LINK, 4096 DATA bytes, 8 zero pad bytes) kept in most-recently-used order so repeated references find their chunk near the head (a self-organizing search, Section 6.1); unseen locations read as zero. Data segment holds 256 simulated globals g\[0..255\] (the first 32 are the special registers) and a local register ring of 256 octabytes.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) pp.76-77

### Cost and measurements

- **cost** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.4.3´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/), p. 76 (draft pagination); observed): The simulated clock rC advances 2^32 per mem and 1 per oop, so after simulating Program 1.3.2´P it holds #0000 3228 000b b091, i.e. 12840 mems + 766097 oops; rU counts instructions and rI counts down.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.76, pp.89-90; hex split recomputed ([`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt))

### Limitations

- **limitation** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) [§1.4.3´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/), p. 91 (draft pagination); observed): Incomplete by design: GET, PUT, POP, SAVE, UNSAVE, trip interrupts, RESUME and the file traps are exercises 8-17; it stops at Error on any problem; it records only running time and instruction count. Exercise 21 asks whether it can simulate itself.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) pp.91-93

## Where it is treated

| How | Section |
|---|---|
| defined | v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Interpretive routine (interpreter)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/interpretive-routine/) | (observed) | v1f1:1.4.3´ p.75 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz)) |
| → implements | [MMIX register stack (PUSHJ/POP linkage, local register ring)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-register-stack/) | (observed) | v1f1:1.4.3´ pp.78-79 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz)) |
| → implements | [MMIX trips and traps (interrupts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-interrupts/) | (observed) | v1f1:1.4.3´ pp.89-90 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz)) |
| → requires | [MMIX running-time model (mems and oops)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-timing-model/) | (observed) | v1f1:1.4.3´ p.76 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz)) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68N20`](https://zbmath.org/classification/?q=cc%3A68N20) Theory of compilers and interpreters | related | (provisional) | MSC2020 'Theory of compilers and interpreters'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68M07`](https://zbmath.org/classification/?q=cc%3A68M07) Mathematical problems of computer architecture | related | (provisional) | MSC2020 'Mathematical problems of computer architecture'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1322057`](https://www.wikidata.org/wiki/Q1322057) | related | (provisional) | Wikidata item 'MMIX' (hypothetical RISC architecture designed by Donald Knuth), enwiki sitelink en:MMIX, fetched from Special:EntityData rev 2498131275 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: a simulator of MMIX |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:MMIX`](https://en.wikipedia.org/wiki/MMIX) | related | (provisional) | enwiki sitelink of Wikidata Q1322057 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: a simulator of MMIX |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
