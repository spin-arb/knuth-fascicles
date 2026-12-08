# Encoding three-valued data in two bits

> Choosing two-bit codes for three-valued data so that the needed operations become the cheapest Boolean functions; 60 possible codes reduce to nine equivalence classes.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/ternary-to-two-bit-encoding/

Concept `ternary-to-two-bit-encoding`, type technique.

# Encoding three-valued data in two bits

Choosing two-bit codes for three-valued data so that the needed operations become the cheapest Boolean functions; 60 possible codes reduce to nine equivalence classes.

- **Record**: `ternary-to-two-bit-encoding` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ternary-to-two-bit-encoding.toml))
- **Type**: technique
- **Aliases**: representing three states with two bits, 2-cube equivalence classes

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 28 (draft pagination); observed): Problem (pf1a p.28-31): represent x in {a, b, c} by two bits x_l x_r so that a binary operation z = x op y becomes two cheap Boolean functions z_l = f_l(x_l, x_r, y_l, y_r), z_r = f_r(...) (eq. (110)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.28-31

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 29 (draft pagination); observed): Search space reduction: 4\*3\*2 = 24 injective codes fall into 3 classes I, II, III under '2-cube equivalence' (swap the two coordinates, complement either; 8 symmetries) (eqs. (117)-(119)); 36 one-to-many codes (one value gets two codes) give classes IVa, IVb, IVc (eq. (123)) and three classes Va, Vb, Vc of four mappings each whose indeterminacy is not mere don't-cares (eqs. (124)-(126)); nine representatives must be examined for an optimum (exercise 138: Va-Vc rarely win).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.29, p.30
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 31 (draft pagination); observed): Vectors of ternary values: two parallel bit vectors (eq. (130)) usually beat interleaved 2-bit fields (eq. (131)), avoiding shifts and masks.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.31

### Examples

- **example** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 31 (draft pagination); observed): Worked case {-1, 0, +1} with multiplication: natural code x mod 3 (eq. (111)) needs 6 operations (eqs. (112)-(113)); +1 -\> 00, 0 -\> 01, -1 -\> 10 (class I) needs 3 (eqs. (114)-(116)); the one-to-many code with 0 -\> 01 or 11 (class IVb) needs 2: z_l = x_l ^ y_l, z_r = x_r | y_r (eqs. (120)-(122)). With max and min also required, the natural code (111) wins (p.31).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.31

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Łukasiewicz three-valued logic (bitwise encoding)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/lukasiewicz-three-valued-logic/) | (observed) | pf1a p.31 eqs. (127)-(129) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Łukasiewicz three-valued logic (bitwise encoding)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/lukasiewicz-three-valued-logic/) | (observed) | pf1a p.31 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.29, p.31: choosing two-bit encodings of three-valued data so that the needed Boolean operations are cheapest; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.29, p.31: choosing two-bit encodings of three-valued data so that the needed Boolean operations are cheapest; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
