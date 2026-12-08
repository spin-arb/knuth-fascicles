# Interpretive routine (interpreter)

> A program that carries out the instructions of another program written in a machine-like language (operation codes, addresses); used either to encode many similar special cases compactly or to let an earlier pass tell a later pass what to do. A simulator interprets another computer's machine languag

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/concepts/interpretive-routine/

Concept `interpretive-routine`, type technique.

# Interpretive routine (interpreter)

A program that carries out the instructions of another program written in a machine-like language (operation codes, addresses); used either to encode many similar special cases compactly or to let an earlier pass tell a later pass what to do. A simulator interprets another computer's machine language.

- **Record**: `interpretive-routine` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/interpretive-routine.toml))
- **Type**: technique
- **Aliases**: interpreter, virtual machine, simulator, emulator, trace routine

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1f1/) [§1.4.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1f1/1.4.2-prime/), p. 73 (draft pagination); observed): An interpretive routine performs the instructions of a program in a machine-like language; Knuth notes the boundary is deliberately imprecise. When that language is another computer's machine language, the interpreter is a simulator (or emulator).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc1-ps-gz) p.73, p.75
- **definition** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1f1/) [§1.4.3´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1f1/1.4.3-prime/), p. 93 (draft pagination); observed): A trace routine differs from a simulator by letting the traced program occupy its normal locations and run at full speed, modifying the instruction stream only enough to keep control; a jump trace records the pairs (x_i, y_i) of transfers of control, from which execution frequencies can be reconstructed (exercise 22).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc1-ps-gz) p.93 (exercise 22)
- **assumption** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1f1/) [§1.4.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1f1/1.4.2-prime/), p. 73 (draft pagination); observed): Advantages: compact representation, machine independence (only the interpreter is rewritten), easy diagnostics; an interpretive program can equally be seen as a packed sequence of subroutine calls.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc1-ps-gz) pp.73, 75

### How it works

- **method** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1f1/) [§1.4.2´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1f1/1.4.2-prime/), p. 73 (draft pagination); observed): Type (a): a compact ad hoc language for a mass of similar special cases, e.g. a table of 100 one-word programs for adding any pair of ten classes of quantity in a compiler (later examples: the recursive interpreter of Chapter 8, the Parsing Machine of Chapter 10). Type (b): communication between passes, the later pass being an interpreter and the earlier a compiler, 'telling the later pass what to do' (Knuth's 1963 computer-drawn flowcharts; ALGOL 60 implementations; TeX to DVI to PostScript, three interpretive passes).
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc1-ps-gz) pp.73-75

### Limitations

- **limitation** ([v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1f1/) [§1.4.3´](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1f1/1.4.3-prime/), p. 75 (draft pagination); observed): Knuth judges that far too much effort goes into simulators for running old programs on new machines (a reprogramming he took part in ran five times faster and fixed a long-standing error); simulating a new machine before it is built is the sound exception. Computer simulators are distinct from the discrete system simulators of Section 2.2.5.
  Evidence: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc1-ps-gz) pp.75-76

## Where it is treated

| How | Section |
|---|---|
| defined | v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1f1/1.4.3-prime/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Subroutine (and subroutine linkage)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/concepts/subroutine/) | (observed) | v1f1:1.4.3´ p.75 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc1-ps-gz)) |
| → applied-to | [Coroutine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/concepts/coroutine/) | (provisional) | v1f1:1.4.3´ pp.73-74 relates type (b) interpreters to multipass processes, whose one-pass form is coroutines (v1f1:1.4.2´ p.70); our reading ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc1-ps-gz)) |
| ← implemented by | [The MMIX simulator written in MMIX (Section 1.4.3´)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/concepts/mmix-simulator/) | (observed) | v1f1:1.4.3´ p.75 ([fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc1-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all1-prepre.ps.gz:203`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/errata/#all1-prepre-ps-gz-203) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1/) | p. 202, line 22 | typo | The name TeX is typeset with its logo. | (provisional) |
| [`all1-prepre.ps.gz:204`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/errata/#all1-prepre-ps-gz-204) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1/) | p. 202, line 25 | typo | A registered mark on PostScript is set properly. | (provisional) |
| [`all1-prepre.ps.gz:205`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/errata/#all1-prepre-ps-gz-205) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v1/) | p. 202, line -3 | typo | The closing parenthesis after the italic word emulator is set upright. | (provisional) |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/classifications/msc2020/) | [`68N20`](https://zbmath.org/classification/?q=cc%3A68N20) Theory of compilers and interpreters | broader external class | (provisional) | MSC2020 'Theory of compilers and interpreters'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
