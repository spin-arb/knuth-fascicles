# Levialdi shrinking transformation

> A 2x2-rule cellular automaton that shrinks every component of a picture without merging components, erasing an M x N picture in at most M+N-1 steps.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/levialdi-shrinking/

Concept `levialdi-shrinking`, type algorithm.

# Levialdi shrinking transformation

A 2x2-rule cellular automaton that shrinks every component of a picture without merging components, erasing an M x N picture in at most M+N-1 steps.

- **Record**: `levialdi-shrinking` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/levialdi-shrinking.toml))
- **Type**: algorithm
- **Aliases**: Levialdi's algorithm, Beyer-Levialdi shrinking

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/7.1.3/), p. 42 (draft pagination); observed): Rule (S. Levialdi 1972; earlier with colours reversed in T. Beyer's 1969 thesis): f = (x AND (x_W OR x_SW OR x_S)) OR (x_W AND x_S) applied at each step (pf1a p.42, eq. (161)); a 2x2 rule, though a 3x3 window is needed to notice one-pixel components vanishing.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz) p.42

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/7.1.3/), p. 42 (draft pagination); observed): Behaviour: shrinks a picture while preserving connectivity, except that isolated black or white pixels disappear; distinct components never merge or interfere (exercises 176-177); at most M + N - 1 steps erase any M x N picture, because the lowest visible northwest-southeast diagonal moves up each step. Example: the Cheshire cat (Fig. 17) loses its last pixel at step 46; components vanish in a recorded order. Cubic-time, so not the fastest way to count components (p.42).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz) p.42

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/cellular-automaton-3x3/) | (observed) | pf1a p.42 eq. (161) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4a.textxt:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err4a-textxt-64) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4a/) | p. 610, replacement for the illustration in answer 172 | figure | The illustration in answer 172 is replaced by a redrawn figure. | (observed) |
| [`err4a.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err4a-textxt-65) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4a/) | p. 610, line 3 of answer 172 | wording | Line 3 of answer 172 gains a note that the light-coloured pixels were originally black. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`68U10`](https://zbmath.org/classification/?q=cc%3A68U10) Computing methodologies for image processing | related | (observed) | code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.42: Levialdi's shrinking transformation of bitmaps, a digital-topology image method; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`54H30`](https://zbmath.org/classification/?q=cc%3A54H30) Applications of general topology to computer science (e.g., digital topology, image processing) | related | (observed) | code and label 'Applications of general topology to computer science (e.g., digital topology, image processing)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.42: Levialdi's shrinking transformation of bitmaps, a digital-topology image method; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Applications of general topology to computer science (e.g., digital topology, image processing)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
