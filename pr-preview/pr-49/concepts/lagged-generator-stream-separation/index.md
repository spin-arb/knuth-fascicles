# Initialization and separation of lagged-generator streams

> A seed selects a prepared state rather than serving directly as an output. The historical 2002 initialization includes bit-based preparation, a 70-step separation parameter and a 1990-position warmup; its full separation proof is outside the selected sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/concepts/lagged-generator-stream-separation/

Concept `lagged-generator-stream-separation`, type technique.

# Initialization and separation of lagged-generator streams

A seed selects a prepared state rather than serving directly as an output. The historical 2002 initialization includes bit-based preparation, a 70-step separation parameter and a 1990-position warmup; its full separation proof is outside the selected sources.

- **Record**: `lagged-generator-stream-separation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lagged-generator-stream-separation.toml))
- **Type**: technique

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** (`unknown`; provisional): For ordinary seeded use, the TestU01 interface accepts 0 \<= s \<= 1073741821 = 2^30-3; a negative argument requests explicit state loading in that wrapper. Negative seeding is not a claim about Knuth's own ran_start contract.
  Evidence: [testu01-uknuth.tex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-testu01-uknuth-tex) lines 44-60; historical 2002 mirror; book page unknown

### How it works

- **method** (`unknown`; provisional): The 199-word preparation buffer repeatedly spreads coefficients into even positions (the source calls this squaring), reduces the high positions using the two lags, and conditionally performs a cyclic shift and correction when a seed bit is one. Seed bits are consumed low bit first; after they are exhausted, 69 further iterations remain. This is a condensed account of the code, not a reconstructed proof of its polynomial interpretation.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-testu01-uknuth-c) lines 478-488; historical 2002 mirror; book page unknown
- **construction** (`unknown`; provisional): Integer preparation starts with ss = (seed+2) & (2^30-2), repeatedly doubles and reduces by 2^30-2 when needed, and fills 100 even entries. Incrementing entry 1 makes that entry alone odd before the subsequent transformations.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-testu01-uknuth-c) lines 472-477; historical 2002 mirror; book page unknown
- **construction** (`unknown`; provisional): After permuting the preparation buffer into the 100-word state, initialization makes ten array calls of length 199. By the array contract this discards 1990 recurrence positions, then resets the scalar-buffer sentinel. The 2002 version explicitly warns of incompatibility with the earlier streams.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-testu01-uknuth-c) lines 411-412,491-493; historical 2002 mirror; book page unknown
- **construction** (`unknown`; provisional): Fractional preparation uses delta = 2^-52, starts from 2\*delta\*((seed & (2^30-1))+2), cyclically doubles modulo 1-2\*delta, and adds delta only to entry 1. Thus exactly one bootstrap entry has an odd coefficient in units of delta; analogous preparation and warmup then follow.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-testu01-uknuth-c) lines 655-680; historical 2002 mirror; book page unknown

### Limitations

- **limitation** (`unknown`; provisional): The source labels TT = 70 a stream-separation guarantee, but the selected pinned files do not state the complete theorem, proof or exact overlap predicate. Do not infer that different seeds produce independent random variables, or promote this comment to a proved 2^70 bound.
  Evidence: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-testu01-uknuth-c) lines 460,643; historical 2002 mirror; book page unknown

## Where it is treated

| How | Section |
|---|---|
| defined | v2 [§3.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/works/v2/3.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Subtractive lagged Fibonacci generator (lags 100 and 37)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/concepts/subtractive-lagged-fibonacci-generator/) | (provisional) | [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-testu01-uknuth-c) lines 464-493,657-681 |
| ← required by | [Buffered ran_array and ranf_array generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/concepts/ran-array-generator/) | (provisional) | [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-49/sources/#src-testu01-uknuth-c) lines 443-444,464-493 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
