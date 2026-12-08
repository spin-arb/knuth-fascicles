# Lemma 7.2.2.3M (Maltsev seeds: equal forkings suffice)

> If R has a Maltsev polymorphism f, any subset with the same forkings as R generates R under f.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/lemma-7-2-2-3m/

Concept `lemma-7-2-2-3m`, type theorem.

# Lemma 7.2.2.3M (Maltsev seeds: equal forkings suffice)

If R has a Maltsev polymorphism f, any subset with the same forkings as R generates R under f.

- **Record**: `lemma-7-2-2-3m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-2-2-3m.toml))
- **Type**: theorem
- **Aliases**: Lemma M (Section 7.2.2.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 104 (draft pagination); observed): If f is a Maltsev polymorphism of R and R' has the same forkings as R, then \<R'\>_f = R; the level-1 forkings give equal first projections and the later ones give \<projection to the first i coordinates of R'\> equal to that of R for i = 2..m (exercise 467).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.104

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 105 (draft pagination); observed): The 12-tuple P' of (201) has all the forkings of the 64-tuple relation P of Fig. 120 and generates it under bitwise parity.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.105; recomputed in [`research/inventory/pf7a-tractable-csp/data/stubs-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/stubs-run.txt)

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 104 (draft pagination); observed): The text after the proof says the construction is 'for use in Theorem M'; Volume 4 Fascicle 7 corrects this to Algorithm M.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.104; err4f7.textxt:61

## Where it is treated

| How | Section |
|---|---|
| defined | `pf7a:7.2.2.3:lemma-M` (no unit record yet) |
| defined | `v4f7:7.2.2.3:lemma-M` (no unit record yet) |
| defines (unit record) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Maltsev operation (and Maltsev stubs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/maltsev-operation/) | (observed) | pf7a p.104 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Maltsev operation (and Maltsev stubs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/maltsev-operation/) | (observed) | pf7a p.104 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf7a-tractable-csp](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf7a-tractable-csp/) | `research/inventory/pf7a-tractable-csp/` | 4 observation, 1 operation, 1 counterexample | 4 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`08A70`](https://zbmath.org/classification/?q=cc%3A08A70) Applications of universal algebra in computer science | broader external class | (observed) | code and label 'Applications of universal algebra in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.104: generating Maltsev-closed relations from forkings; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Applications of universal algebra in computer science' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.104: if R has a Maltsev polymorphism, any subset with the same forkings is a seed of R; used for the compact Maltsev stubs of CSP solving (pp.104-105); match judged agree (match strength remains a classification judgement) |
