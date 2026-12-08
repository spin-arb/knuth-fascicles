# Zead

> The ZDD analogue of a bead: a binary string alpha beta with |alpha| = |beta| and beta nonzero, or of odd length; every binary string has a unique zead obtained by repeatedly dropping an all-zero right half, and the zeads met in a truth table are the nodes of its ZDD.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/concepts/zead/

Concept `zead`, type mathematical-object.

# Zead

The ZDD analogue of a bead: a binary string alpha beta with |alpha| = |beta| and beta nonzero, or of odd length; every binary string has a unique zead obtained by repeatedly dropping an all-zero right half, and the zeads met in a truth table are the nodes of its ZDD.

- **Record**: `zead` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/zead.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf1b/7.1.4/), p. 48 (draft pagination); observed): A zead is a string alpha beta with |alpha| = |beta| and beta != 0...0, or a string with |alpha| = |beta| - 1 (odd length). The zead of any string is found by lopping off the right half while the length is even and the right half is zero.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/sources/#src-fasc1b-ps-gz) p.48

### Results

- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf1b/7.1.4/), p. 48 (draft pagination); observed): z-profile (z0, ..., zn): zk is the number of zeads of order n-k in f's truth table (the ZDD nodes branching on x(k+1)), zn the number of sinks; Z(f) = z0 + ... + zn. The C6 independent-set and kernel functions have z-profiles (1,1,2,2,2,1,1) and (1,1,2,2,1,1,2), so Z = 10 for each.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/sources/#src-fasc1b-ps-gz) p.48; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'z-profile of C6 independent-set function')

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf1b/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bead (of a truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/concepts/truth-table-bead/) | (observed) | pf1b p.48 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/concepts/zero-suppressed-decision-diagram/) | (observed) | pf1b p.48 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/classifications/msc2020/) | [`68R15`](https://zbmath.org/classification/?q=cc%3A68R15) Combinatorics on words | related | (observed) | code and label 'Combinatorics on words' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
