# Algorithm D (Domain filtering)

> Knuth's Algorithm 7.2.2.3D: a queue-driven domain-filtering loop with time stamps that reduces the domains of a CSP to domain consistency, or reports a wipeout.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-2-2-3d/

Concept `algorithm-7-2-2-3d`, type algorithm.

# Algorithm D (Domain filtering)

Knuth's Algorithm 7.2.2.3D: a queue-driven domain-filtering loop with time stamps that reduces the domains of a CSP to domain consistency, or reports a wipeout.

- **Record**: `algorithm-7-2-2-3d` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-3d.toml))
- **Type**: algorithm
- **Aliases**: Algorithm 7.2.2.3D, Domain filtering

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf7a/7.2.2.3/), p. 52 (draft pagination); observed): Input: a CSP, possibly with some variables already assigned (all constraints without active variables assumed satisfied). Output: wipeout if some domain becomes empty; otherwise domains reduced to domain consistency with the set of solutions unchanged.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc7a-ps-gz) p.52

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf7a/7.2.2.3/), p. 53 (draft pagination); observed): Six steps D1-D6: queue all active variables; repeatedly take a variable v from the queue; for each constraint c on v certified before v last changed, revise every active variable w of c (including v, exercise 267), then certify c with a new time stamp; a changed domain stamps w and re-queues it, an emptied domain ends with wipeout.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc7a-ps-gz) p.53
- **invariant** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf7a/7.2.2.3/), p. 53 (draft pagination); observed): A queued v has changed since constraint c was certified exactly when STAMP(v) \> STAMP(c); the stamps avoid needless revise calls, and INQ(v) records queue membership.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc7a-ps-gz) p.53

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf7a/7.2.2.3/), p. 53 (draft pagination); observed): Can still make many redundant tests; exercises 268-269 reach DC with near-minimum work using the Horn core algorithm.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc7a-ps-gz) p.53

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf7a/7.2.2.3/) |
| defined | `v4f7:7.2.2.3:alg-D` (no unit record yet) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Domain filtering (constraint propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/domain-filtering/) | (observed) | pf7a pp.52-53 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc7a-ps-gz)) |
| → solves | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/constraint-satisfaction-problem/) | (provisional) | judgement: it establishes domain consistency or detects inconsistency, a partial solution of the CSP; second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader), p.52: kept provisional: second reader disagrees with 'solves': Algorithm D 'attempts to reduce the domains' and ends with wipeout or domain consistency (p.52); it does not compute the CSP's solutions, so 'computes the problem's answer' does not hold; its observed 'implements domain-filtering' already records its role |
| ← required by | [Max-closed constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/max-closed-constraint/) | (observed) | pf7a p.83: solved by a weakened Algorithm D ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.52-53: constraint propagation (domain filtering to domain consistency or wipeout), a search-pruning strategy; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.53: the text analyses its work: time stamps avoid needless revise calls, yet 'a more fine-grained analysis' shows redundant tests remain (exercises 268-269); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.52: reduces CSP domains by revising constraints over their scopes, a constraint-processing algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
