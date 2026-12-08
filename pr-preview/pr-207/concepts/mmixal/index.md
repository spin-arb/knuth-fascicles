# MMIXAL (the MMIX assembly language)

> The symbolic language in which TAOCP writes MMIX programs: lines with LABEL, OP and EXPR fields, symbols equivalent to pure octabytes or register numbers, pseudo-operations (IS, LOC, GREG, BYTE, WYDE, TETRA, OCTA, PREFIX, LOCAL, BSPEC/ESPEC), local symbols nH/nB/nF, and octabyte expressions.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mmixal/

Concept `mmixal`, type notation.

# MMIXAL (the MMIX assembly language)

The symbolic language in which TAOCP writes MMIX programs: lines with LABEL, OP and EXPR fields, symbols equivalent to pure octabytes or register numbers, pseudo-operations (IS, LOC, GREG, BYTE, WYDE, TETRA, OCTA, PREFIX, LOCAL, BSPEC/ESPEC), local symbols nH/nB/nF, and octabyte expressions.

- **Record**: `mmixal` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mmixal.toml))
- **Type**: notation
- **Aliases**: MMIX Assembly Language, MMIX symbolic language, .mms / .mmo files

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/), p. 30 (draft pagination); observed): Pseudo-operations give information to the assembler rather than instructions: IS sets a symbol's equivalent, LOC the current location @, GREG allocates global registers downward from $254 (a nonzero value makes it a constant usable as a base address, so 'LDA t,BUF+4' assembles relative to it), BYTE/WYDE/TETRA/OCTA assemble data.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.30-35
- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/), p. 35 (draft pagination); observed): Local symbols: a digit d with H in the label field defines dH repeatedly; dB in an expression means the nearest preceding dH and dF the nearest following one, never the current line; ten such symbols d = 0..9. Attributed to M. E. Conway's 1958 UNIVAC I assembler.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.35
- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/), p. 38 (draft pagination); observed): Expressions over unsigned octabytes: unary + - ~ $ (registerization); strong binary \* / // (fractional division, floor(2^64 x/y) when x \< y) % \<\< \>\> &; weak binary + - | ^; equal-strength operators associate to the left. Future references (like 2F) cannot be combined with anything.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) p.38
- **assumption** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/), p. 36 (draft pagination); observed): Run-time environment: user space #0..#7fff... is split into text, data (#2000...), pool (#4000..., command-line arguments) and stack (#6000..., the register stack) segments of 2^61 bytes, kernel space above; the text segment is treated as read-only; text and data start zero and doubly assembled bytes are XORed. A program starts at Main with $0 = argc and $1 = argv.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.31, 36

### How it works

- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/), p. 40 (draft pagination); observed): Primitive input/output by 'SET $255,arg; TRAP 0,function,handle': ten functions (Fopen with modes TextRead, TextWrite, BinaryRead, BinaryWrite, BinaryReadWrite; Fclose; Fread; Fgets; Fgetws; Fwrite; Fputs; Fputws; Fseek; Ftell) on one-byte handles, with StdIn, StdOut, StdErr = 0, 1, 2 preopened; a negative result in $255 signals an error.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.40-43
- **construction** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.4.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/), p. 61 (draft pagination); observed): PREFIX makes structured private symbols: every symbol not beginning with ':' gets the current prefix (initially ':'), so PREFIX Foo: then PREFIX Bar: makes y mean :Foo:Bar:y; LOCAL $n warns if GREG allocations would make $n global; BSPEC...ESPEC pass linkage information to the object file.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.61-62

### Examples

- **example** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.1-prime/), p. 28 (draft pagination); observed): Introduced through Program M (maximum of X\[1..n\], Algorithm 1.2.10M, with a Times column giving the profile and a cost of n mu + (5n + 4A + 5) upsilon), Program H ('Hello, world' via TRAP Fputs) and Program P (500 primes).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz) pp.28-34

## Where it is treated

| How | Section |
|---|---|
| defined | v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/) |
| occurs | v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.1-prime/) |
| occurs | v1f1 [§1.4.2´ Coroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.2-prime/) |
| occurs | v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.4.3-prime/) |
| occurs | v1f1 [§1.3.1´ Description of MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.1-prime/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mmix-computer/) | (observed) | v1f1:1.3.2´ p.28 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |
| ← required by | [Algorithm 1.3.2´P (Print table of 500 primes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-1-3-2p/) | (observed) | v1f1:1.3.2´ pp.32-37 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68N15`](https://zbmath.org/classification/?q=cc%3A68N15) Theory of programming languages | broader external class | (provisional) | MSC2020 'Theory of programming languages'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q1322057`](https://www.wikidata.org/wiki/Q1322057) | related | (provisional) | Wikidata item 'MMIX' (hypothetical RISC architecture designed by Donald Knuth), enwiki sitelink en:MMIX, fetched from Special:EntityData rev 2498131275 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: MMIX's assembly language |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:MMIX`](https://en.wikipedia.org/wiki/MMIX) | related | (provisional) | enwiki sitelink of Wikidata Q1322057 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: MMIX's assembly language |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q165436`](https://www.wikidata.org/wiki/Q165436) | broader external class | (provisional) | Wikidata item 'assembly language' (any low-level programming language in which there is a very strong correspondence between the instructions in the language and the architecture's machine code instructions), enwiki sitelink en:Assembly_language, fetched from Special:EntityData rev 2567652699 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: an assembly language |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Assembly_language`](https://en.wikipedia.org/wiki/Assembly_language) | broader external class | (provisional) | enwiki sitelink of Wikidata Q165436 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: an assembly language |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
