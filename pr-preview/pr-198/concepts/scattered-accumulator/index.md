# Scattered accumulator arithmetic

> Adding numbers whose bits are scattered under a mask among unrelated bits, by filling the gaps with 1s so that carries jump them: ((z & chi) + (z' | ~chi)) & chi.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/scattered-accumulator/

Concept `scattered-accumulator`, type technique.

# Scattered accumulator arithmetic

Adding numbers whose bits are scattered under a mask among unrelated bits, by filling the gaps with 1s so that carries jump them: ((z & chi) + (z' | ~chi)) & chi.

- **Record**: `scattered-accumulator` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/scattered-accumulator.toml))
- **Type**: technique
- **Aliases**: masked addition, addition in scattered fields

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/), p. 18 (draft pagination); observed): View z as y's bits scattered at the 1-positions of a mask chi among unrelated 'alien' bits x (pf1a p.18). Addition modulo 2^s of y and y' scattered by the same mask: ((z & chi) + (z' | ~chi)) & chi (eq. (86)): the 1s of ~chi let carries jump the gaps exactly as if the scattered bits were adjacent, and the final AND restores the gaps; x is untouched if one merges back with z & ~chi.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz) p.18

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/), p. 18 (draft pagination); observed): Generalises the submask successor (84) and subcube successor (85) (adding 1 inside the accumulator), and makes the sheep-and-goats untangling unnecessary for such arithmetic (p.18-19).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz) p.18-19

### Cost and measurements

- **data** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/), p. 19 (draft pagination); provisional): Executed: for 4000 random 16-bit masks chi with random alien bits in both operands, ((z & chi) + (z' | ~chi)) & chi equals y + y' mod 2^(nu chi) scattered back under chi. The text's derivation forms (t | ~chi) + t' with t = z & chi, t' = z' & chi, the same sum with the roles of the operands exchanged.
  Evidence: derived by fascicle-inventory--broadword-operative-readback; checked in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt); second reading 2026-12-08 (reproduce-and-verify--pf1a-broadword-second-reader, independent code from the printed text; fasc1a.ps.gz fetched afresh, sha256 9c86bfde... checked): agrees: (86) (p.19 render) and the (t | ~chi) + t' form on 4000 random 16-bit masks with alien bits ([`research/verify/pf1a-broadword-second-reader/tools/check_a.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/tools/check_a.py), [`research/verify/pf1a-broadword-second-reader/data/check_a-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_a-output.txt))

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Submask and subcube enumeration](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/submask-enumeration/) | (observed) | pf1a p.18-19 eqs. (84)-(86) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz)) |
| ← specialised by | [Submask and subcube enumeration](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/submask-enumeration/) | (observed) | pf1a p.18 (successor is y + 1 inside a scattered accumulator) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [broadword-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/broadword-operative-readback/) | `research/inventory/broadword-operative-readback/` | 3 observation, 2 operation, 1 obstruction | 1 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [pf1a-broadword-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/verify/pf1a-broadword-second-reader/) | `research/verify/pf1a-broadword-second-reader/` | 4 observation | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.18, p.19: arithmetic on numbers whose bits are scattered under a mask; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
