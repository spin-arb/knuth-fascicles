# Limit shape of a random partition

> Scaled by sqrt(n), the Ferrers diagram of a uniformly random partition of n concentrates near the curve e^(-Cx) + e^(-Cy) = 1, C = pi/sqrt(6) (Temperley's curve, (49)); other constraints give other shapes, such as (50) for m parts and Vershik's for doubly bounded partitions.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/limit-shape/

Concept `limit-shape`, type theorem.

# Limit shape of a random partition

Scaled by sqrt(n), the Ferrers diagram of a uniformly random partition of n concentrates near the curve e^(-Cx) + e^(-Cy) = 1, C = pi/sqrt(6) (Temperley's curve, (49)); other constraints give other shapes, such as (50) for m parts and Vershik's for doubly bounded partitions.

- **Record**: `limit-shape` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/limit-shape.toml))
- **Type**: theorem
- **Aliases**: Temperley's curve, limiting shape

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/), p. 12 (draft pagination); observed): Superimposing all partitions of n as boxes, the occupied cells approach a limiting curve; most parts of a large random partition satisfy e^(-Ck/sqrt n) + e^(-C a_k/sqrt n) = 1 approximately, equation (49) (Fig. 30), with a rigorous treatment by later authors.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.12
- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/), p. 12 (draft pagination); observed): For partitions with a fixed number m of parts the limiting shape is different, (50) (Fig. 31).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.12
- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/exercises/), p. 58 (draft pagination); observed): Answer 42: Vershik's formula for at most theta sqrt(n) parts each at most phi sqrt(n), with a constant c fixed by area n; c = 0 gives a straight line.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.58

## Where it is treated

| How | Section |
|---|---|
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/) |
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f3/7.2.1.4/) |
| defined | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Ferrers diagram](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/ferrers-diagram/) | (observed) | pf3b:7.2.1.4 p.12 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz)): a shape of diagrams |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 42](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/exercises/#ex-42-about) | concerns | derive | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | code and label 'Combinatorial aspects of partitions of integers' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: partitions of integers; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial aspects of partitions of integers' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.12 (sha256 27406c17…, fetched afresh, digest checked): Fig. 30 and (49) give the limiting shape of a random partition's diagram; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | related | (observed) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: combinatorial probability; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial probability' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.12 (sha256 27406c17…, fetched afresh, digest checked): the shape is the typical behaviour of a uniformly random partition; match judged agree (match strength remains a classification judgement) |
