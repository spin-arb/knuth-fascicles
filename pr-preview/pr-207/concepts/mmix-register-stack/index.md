# MMIX register stack (PUSHJ/POP linkage, local register ring)

> MMIX keeps subroutine locals in a stack of octabytes whose top L entries are the local registers $0..$(L-1); PUSHJ hides a prefix of them by renumbering, POP restores them and returns results, and hardware realises it as a ring of internal registers spilled to the stack segment only when needed.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mmix-register-stack/

Concept `mmix-register-stack`, type data-structure.

# MMIX register stack (PUSHJ/POP linkage, local register ring)

MMIX keeps subroutine locals in a stack of octabytes whose top L entries are the local registers $0..$(L-1); PUSHJ hides a prefix of them by renumbering, POP restores them and returns results, and hardware realises it as a ring of internal registers spilled to the stack segment only when needed.

- **Record**: `mmix-register-stack` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mmix-register-stack.toml))
- **Type**: data-structure
- **Aliases**: register stack, PUSHJ, POP, SAVE, UNSAVE, local register ring, rL, rG, rO, rS

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/), p. 58 (draft pagination); observed): Registers $k are local if k \< rL, global if k \>= rG (32 \<= rG \<= 255, $255 always global) and marginal otherwise; a marginal register reads as zero, and writing one makes it and all smaller marginal registers local (raising rL). The stack is S\[0\], S\[1\], ... up to its current size; the topmost L items are $0..$(L-1), the rest pushed down and inaccessible. Initially L = 2 with $0, $1 the command line.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.16, p.58
- **assumption** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.3´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.3-prime/), p. 92 (draft pagination); observed): SAVE pushes all locals down and stores the whole register stack, then $G..$255, then rB, rD, rE, rH, rJ, rM, rR, rP, rW, rX, rY, rZ in that order, then the octabyte 2^56 rG + rA, at the top of the stack segment (#6000...); UNSAVE restores, and SAVE sets rL to 0. If a POP would leave rL \> rG, entries are popped until rL = rG.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.16, p.36, p.92 (notes to exercises 1.4.3´-10, -11)

### How it works

- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/), p. 59 (draft pagination); observed): PUSHJ $X,Sub (X local) sets rJ to the following address, makes $(X+1).. become $0.. and hides X+1 entries; with X global it pushes all L locals and a new entry, so the callee starts with none. POP X,YZ returns to rJ + 4YZ (so YZ allows multiple exits): with X results, the main result $(X-1) lands in the caller's $X position and auxiliaries $0..$(X-2) follow it, leaving the rest of the stack unchanged; with X \> L zero is returned and the stack is kept.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.59-60
- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.3´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.3-prime/), p. 79 (draft pagination); observed): Implementation by a local register ring l\[0..rho-1\], rho a power of 2 and at least 256: local $k lives in l\[(alpha + k) mod rho\]; PUSH adds to alpha and POP subtracts, so no data moves. Pointers alpha, beta, gamma split the ring into current locals l\[alpha..beta-1\], unused l\[beta..gamma-1\] and pushed-down items l\[gamma..alpha-1\]; gamma advances by storing l\[gamma\] to memory and retreats by loading it, with alpha = (rO/8) mod rho, beta = (alpha + rL) mod rho, gamma = (rS/8) mod rho.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.79 eqs. (2)-(3), Greek letters read on the rendered page
- **construction** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/), p. 61 (draft pagination); observed): A non-leaf subroutine saves rJ in a local register (GET at entry, PUT before POP), avoiding the memory traffic of a frame-pointer/stack-pointer memory stack; scalar locals live on the register stack while local arrays still need a memory stack, and both can be combined.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.58, 61

### Limitations

- **limitation** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.2-prime/), p. 70 (draft pagination); observed): Pushing and popping are asymmetric, so two coroutines cannot both use the register stack freely; coroutine linkage uses GO instead.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.70

## Where it is treated

| How | Section |
|---|---|
| defined | v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/) |
| occurs | v1f1 [§1.3.1´ Description of MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.1-prime/) |
| occurs | v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/) |
| occurs | v1f1 [§1.4.2´ Coroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.2-prime/) |
| occurs | v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.3-prime/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Subroutine (and subroutine linkage)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/subroutine/) | (observed) | v1f1:1.4.1´ pp.58-60 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |
| → requires | [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mmix-computer/) | (observed) | v1f1:1.3.1´ p.16 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |
| ← implemented by | [The MMIX simulator written in MMIX (Section 1.4.3´)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mmix-simulator/) | (observed) | v1f1:1.4.3´ pp.78-79 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |
| ← required by | [Subroutine (and subroutine linkage)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/subroutine/) | (observed) | v1f1:1.4.1´ pp.58-61 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68M07`](https://zbmath.org/classification/?q=cc%3A68M07) Mathematical problems of computer architecture | broader external class | (provisional) | MSC2020 'Mathematical problems of computer architecture'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (provisional) | MSC2020 'Data structures'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q1322057`](https://www.wikidata.org/wiki/Q1322057) | related | (provisional) | Wikidata item 'MMIX' (hypothetical RISC architecture designed by Donald Knuth), enwiki sitelink en:MMIX, fetched from Special:EntityData rev 2498131275 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: a feature of MMIX |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:MMIX`](https://en.wikipedia.org/wiki/MMIX) | related | (provisional) | enwiki sitelink of Wikidata Q1322057 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: a feature of MMIX |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q759899`](https://www.wikidata.org/wiki/Q759899) | related | (provisional) | Wikidata item 'call stack' (stack data structure that stores information about the active subroutines of a computer program), enwiki sitelink en:Call_stack, fetched from Special:EntityData rev 2570285771 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the register stack holds subroutine frames as a call stack does |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Call_stack`](https://en.wikipedia.org/wiki/Call_stack) | related | (provisional) | enwiki sitelink of Wikidata Q759899 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the register stack holds subroutine frames as a call stack does |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
