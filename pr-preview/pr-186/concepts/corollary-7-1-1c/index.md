# Corollary C (convex hulls from labels)

> In label coordinates the convex hull of v1..vm is the set of vertices that agree with the vj in every coordinate where all vj agree.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/corollary-7-1-1c/

Concept `corollary-7-1-1c`, type theorem.

# Corollary C (convex hulls from labels)

In label coordinates the convex hull of v1..vm is the set of vertices that agree with the vj in every coordinate where all vj agree.

- **Record**: `corollary-7-1-1c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7-1-1c.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf0b/7.1.1/), p. 23 (draft pagination); observed): If l(vj) = vj1...vjt, the hull of {v1..vm} is the set of x whose label has xj = cj wherever v1j = ... = vmj = cj.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc0b-ps-gz) p.23

### Examples

- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf0b/7.1.1/), p. 23 (draft pagination); observed): In the tree of (63) the hull of {c, g, h} is {c, d, e, g, h}, the vertices matching the label pattern of the coordinates on which c, g, h agree.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc0b-ps-gz) p.23
- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf0b/7.1.1/), p. 23 (draft pagination); provisional): Checked: the label pattern and the closure under shortest paths both give {c, d, e, g, h}.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: pattern 10**0** and geodesic closure both give {c, d, e, g, h}, read on p.23 ([`research/verify/pf0b-readbacks-second-reader/data/median-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-readbacks-second-reader/data/median-output.txt))

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f0/7.1.1/) |
| defined | `v4a:7.1.1:cor-C` (no unit record yet) |
| defines (unit record) | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Theorem C (convex hulls in a median graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/theorem-7-1-1c/) | (observed) | pf0b p.23 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [pf0b-readbacks-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/verify/pf0b-readbacks-second-reader/) | `research/verify/pf0b-readbacks-second-reader/` | 4 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`05C12`](https://zbmath.org/classification/?q=cc%3A05C12) Distance in graphs | related | (observed) | code and label 'Distance in graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Distance in graphs' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
