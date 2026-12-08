# MMIX (Knuth's 64-bit RISC computer)

> The mythical 64-bit RISC machine that replaces MIX in TAOCP: 2^64 bytes of virtual memory, 256 general-purpose and 32 special registers, and 256 opcodes in a few uniform OP X Y Z formats, each instruction either moving data between memory and a register or working only on registers.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/mmix-computer/

Concept `mmix-computer`, type machine.

# MMIX (Knuth's 64-bit RISC computer)

The mythical 64-bit RISC machine that replaces MIX in TAOCP: 2^64 bytes of virtual memory, 256 general-purpose and 32 special registers, and 256 opcodes in a few uniform OP X Y Z formats, each instruction either moving data between memory and a register or working only on registers.

- **Record**: `mmix-computer` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mmix-computer.toml))
- **Type**: machine
- **Aliases**: MMIX, the 2009, MMIX architecture

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.3.1-prime/), p. 2 (draft pagination); observed): Its identifying number 2009 is the equal-weight average of the numbers of 14 real machines on which MMIX could be simulated (their sum is 28126; 28126/14 = 2009), and is also MMIX read as a Roman numeral.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz) p.2, eq. (1); 28126/14 = 2009 recomputed ([`research/inventory/v1f1-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-concepts/data/checks-run.txt))
- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.3.1-prime/), p. 4 (draft pagination); observed): Data units: byte (8 bits), wyde (2 bytes), tetrabyte or tetra (4 bytes), octabyte or octa (8 bytes); unsigned and two's complement signed ranges for each (a signed octa covers -2^63 .. 2^63-1). Hexadecimal constants are marked with #; ASCII, Latin-1 and Unicode (UCS-2) character codes are introduced alongside.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz) pp.3-4
- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.3.1-prime/), p. 4 (draft pagination); observed): Memory M\[0..2^64-1\] of bytes; M2\[x\], M4\[x\], M8\[x\] name the aligned wyde, tetra and octa containing byte M\[x\] (the low lg t bits of x are ignored), and addresses are taken mod 2^64. Registers $0..$255 hold octabytes; 32 special registers rA..rZ, rBB, rTT, rWW, rXX, rYY, rZZ (Fig. 13; Table 2 gives their code numbers, which are saved by SAVE and which may be PUT).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz) pp.4-5 (Fig. 13), p.21 (Table 2)
- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.3.1-prime/), p. 5 (draft pagination); observed): An instruction is a tetrabyte OP X Y Z; with two operands the second is the 16-bit YZ, and a few take the 24-bit XYZ. Each mnemonic like ADD names a register-operand opcode and its immediate twin (ADDI), and JMP/JMPB etc. distinguish forward and backward relative addresses, so the 256 opcodes have unique names (Table 1).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz) pp.5, 19-20 (Table 1)
- **assumption** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.3.1-prime/), p. 16 (draft pagination); observed): Probable-branch opcodes (PB...) let the programmer predict a branch taken more than half the time; the cost model charges 1 oop for a correctly predicted branch and 3 for a mispredicted one.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz) p.16, p.22

### How it works

- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.3.1-prime/), p. 6 (draft pagination); observed): Instruction families described in turn: loads and stores of each size (signed, unsigned, high-tetra, address), integer and floating arithmetic with rD/rH/rR for wide dividends, products and remainders, conditional sets and zero-or-sets, bitwise and bytewise operations (including MOR and MXOR, the 8x8 bit-matrix products), immediate wyde constants, jumps and (probable) branches, register-stack calls, system hints (PRELD, PREGO, SYNCID, CSWAP etc.), trips and traps, GET/PUT for special registers, and the no-op SWYM.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz) pp.6-21

### Limitations

- **limitation** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.3.1-prime/), p. 23 (draft pagination); observed): MMIX versus reality: unlike commercial machines of 2000 it ignores low-order address bits on M8 accesses, gives true floor quotients and remainders for negative operands and a 128-bit dividend, has efficient FINT/FREM, MOR/MXOR, 256 registers and a more flexible register stack; each advantage has a cost, the design goal being simplicity, cleanness and consistency without much loss of speed or realism.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz) p.23

### History

- **history** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/) [§1.3.1´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.3.1-prime/), p. 2 (draft pagination); observed): Software for running MMIX programs, including the assembler, a simple simulator and a pipeline meta-simulator, is published in the book MMIXware (Lecture Notes in Computer Science 1750, 1999), cited throughout as 'the MMIXware document'.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz) p.2, p.22

## Where it is treated

| How | Section |
|---|---|
| defined | v1f1 [§1.3´ MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.3-prime/) |
| defined | v1f1 [§1.3.1´ Description of MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.3.1-prime/) |
| occurs | v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.3.2-prime/) |
| occurs | v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.4.1-prime/) |
| occurs | v1f1 [§1.4.2´ Coroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.4.2-prime/) |
| occurs | v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v1f1/1.4.3-prime/) |
| occurs | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [MMIX running-time model (mems and oops)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/mmix-timing-model/) | (observed) | v1f1:1.3.1´ pp.21-23 and Table 1 attach a running time to every opcode ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz)) |
| ← required by | [MMIX trips and traps (interrupts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/mmix-interrupts/) | (observed) | v1f1:1.3.1´ p.18 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz)) |
| ← required by | [MMIX register stack (PUSHJ/POP linkage, local register ring)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/mmix-register-stack/) | (observed) | v1f1:1.3.1´ p.16 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz)) |
| ← required by | [MMIXAL (the MMIX assembly language)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/mmixal/) | (observed) | v1f1:1.3.2´ p.28 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [v1f1-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/v1f1-concepts/) | `research/inventory/v1f1-concepts/` | 5 observation, 2 lead | 6 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`68M07`](https://zbmath.org/classification/?q=cc%3A68M07) Mathematical problems of computer architecture | broader external class | (provisional) | MSC2020 'Mathematical problems of computer architecture'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`68M01`](https://zbmath.org/classification/?q=cc%3A68M01) General theory of computer systems | related | (provisional) | MSC2020 'General theory of computer systems'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikidata/) | [`Q1322057`](https://www.wikidata.org/wiki/Q1322057) | exact match | (observed) | Wikidata item 'MMIX' (hypothetical RISC architecture designed by Donald Knuth), enwiki sitelink en:MMIX, fetched from Special:EntityData rev 2498131275 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the item is Knuth's MMIX architecture; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q1322057 label 'MMIX' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.28 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikipedia/) | [`en:MMIX`](https://en.wikipedia.org/wiki/MMIX) | exact match | (observed) | enwiki sitelink of Wikidata Q1322057 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the item is Knuth's MMIX architecture; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:MMIX re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.28 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
