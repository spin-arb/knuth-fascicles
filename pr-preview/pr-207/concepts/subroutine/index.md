# Subroutine (and subroutine linkage)

> Code placed once and entered from several places, with linkage that returns control to the caller; on MMIX either GO-type linkage through a register holding the return address, with a memory stack for recursion, or PUSHJ/POP linkage on the register stack.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/subroutine/

Concept `subroutine`, type technique.

# Subroutine (and subroutine linkage)

Code placed once and entered from several places, with linkage that returns control to the caller; on MMIX either GO-type linkage through a register holding the return address, with a memory stack for recursion, or PUSHJ/POP linkage on the register stack.

- **Record**: `subroutine` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/subroutine.toml))
- **Type**: technique
- **Aliases**: subroutine linkage, calling sequence, GO linkage, PUSHJ/POP linkage, procedure

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/), p. 52 (draft pagination); observed): Transfer of control between a subroutine and a main program is subroutine linkage; parameters govern a subroutine's action, arguments are their values at a call, and the caller's code that starts it is the calling sequence. Subroutines save space, not time, and give a logical segmentation of a program.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.52, 54
- **assumption** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/), p. 62 (draft pagination); observed): Strategy: in a few special-purpose subroutines use GREG generously for constants; in large libraries avoid allocating globals per subroutine and rely on local registers; PREFIX keeps a subroutine's symbols private.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.61-62

### How it works

- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/), p. 63 (draft pagination); observed): An iterative way to write a large program: step 0 a vague plan; step 1 a top-down sketch that names subroutines when tasks recur (after Dijkstra 1972 and Wirth 1971); step 2 bottom-up coding of the lowest subroutines first with documentation of each calling sequence; step 3 re-examination of every call site; step 4 debugging.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.63-64
- **construction** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/), p. 53 (draft pagination); observed): GO linkage: 'GO $0,Sub' puts the return address in $0 and 'GO kk,$0,0' returns; arguments can follow in the instruction stream (return with offset) or, faster, in registers; multiple entrances and exits are handled by offsets. Recursive (non-leaf) GO subroutines need a memory stack with frame pointer fp and stack pointer sp, local k living at fp + 8k + 8.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.53-58 (displays (2), (4)-(6), (15))

### Results

- **formula** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/), p. 53 (draft pagination); observed): Replacing m copies of k tetrabytes by one subroutine with a one-instruction call at each site and a one-instruction return takes m + k + 1 tetrabytes, saving (m-1)(k-1) - 2: nothing if k = 1 or m = 1, and for k = 2 only when m \> 3.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.53 eq. (3)

### Cost and measurements

- **cost** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/), p. 54 (draft pagination); observed): Under Table 1 the linkage costs 4 upsilon per call with PUSHJ (1) and POP (3), and 6 upsilon with two GOs (3 each).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.54; Table 1 costs on p.20

## Where it is treated

| How | Section |
|---|---|
| defined | v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/) |
| occurs | v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/) |
| occurs | v1f1 [§1.4.2´ Coroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.2-prime/) |
| occurs | v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.3-prime/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Coroutine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/coroutine/) | (observed) | v1f1:1.4.2´ p.66: subroutines are special cases of coroutines ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |
| → requires | [MMIX register stack (PUSHJ/POP linkage, local register ring)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mmix-register-stack/) | (observed) | v1f1:1.4.1´ pp.58-61 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |
| ← generalised by | [Coroutine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/coroutine/) | (observed) | v1f1:1.4.2´ p.66 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |
| ← required by | [Interpretive routine (interpreter)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/interpretive-routine/) | (observed) | v1f1:1.4.3´ p.75 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |
| ← implemented by | [MMIX register stack (PUSHJ/POP linkage, local register ring)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mmix-register-stack/) | (observed) | v1f1:1.4.1´ pp.58-60 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all1-prepre.ps.gz:195`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all1-prepre-ps-gz-195) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1/) | p. 186, line 14 | wording | A phrase about the space saved by subroutines is reworded (by occupying less space). | (provisional) |
| [`all1-prepre.ps.gz:196`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all1-prepre-ps-gz-196) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1/) | p. 190, in (10) | program | In the program fragment (10) the label EXIT C becomes EXITC. | (observed) |
| [`all1-prepre.ps.gz:197`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all1-prepre-ps-gz-197) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1/) | p. 193, lines 4 and 5 of exercise 6 | exercise | Exercise 6 is reworded: a subroutine naturally consumes more time and space than a hardware instruction would. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68N15`](https://zbmath.org/classification/?q=cc%3A68N15) Theory of programming languages | broader external class | (provisional) | MSC2020 'Theory of programming languages'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68N01`](https://zbmath.org/classification/?q=cc%3A68N01) General topics in the theory of software | related | (provisional) | MSC2020 'General topics in the theory of software'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q190686`](https://www.wikidata.org/wiki/Q190686) | exact match | (provisional) | Wikidata item 'subroutine' (sequence of instructions that can be called from other points in a computer program), enwiki sitelink en:Function_(computer_programming), fetched from Special:EntityData rev 2575566388 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Function_(computer_programming)`](https://en.wikipedia.org/wiki/Function_(computer_programming)) | exact match | (provisional) | enwiki sitelink of Wikidata Q190686 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q759895`](https://www.wikidata.org/wiki/Q759895) | related | (provisional) | Wikidata item 'calling convention' (low-level scheme specifying how functions receive parameters and return values in a programming language implementation), enwiki sitelink en:Calling_convention, fetched from Special:EntityData rev 2525906069 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record's calling sequences are what the item calls calling conventions |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Calling_convention`](https://en.wikipedia.org/wiki/Calling_convention) | related | (provisional) | enwiki sitelink of Wikidata Q759895 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record's calling sequences are what the item calls calling conventions |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
