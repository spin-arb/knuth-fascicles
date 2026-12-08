# Algorithm 7.2.2.2Y (Double lookahead for Algorithm X)

> A second level of lookahead under the hypothesis l0, run only when l0's score exceeds a self-tuning trigger, to discover that l0 fails or implies new binary clauses.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-2-2y/

Concept `algorithm-7-2-2-2y`, type algorithm.

# Algorithm 7.2.2.2Y (Double lookahead for Algorithm X)

A second level of lookahead under the hypothesis l0, run only when l0's score exceeds a self-tuning trigger, to discover that l0 fails or implies new binary clauses.

- **Record**: `algorithm-7-2-2-2y` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2y.toml))
- **Type**: algorithm
- **Aliases**: double lookahead

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 45 (draft pagination); observed): Double truth DT bounds a band of truth degrees between the current context T and DT, of width set by a parameter Y (typically below 10); literals fixed at level DT are conditionally true or false ('Dtrue', 'Dfalse') given l0. Double truth is less trustworthy than proto truth.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.45
- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 45 (draft pagination); observed): Called in step X10 for a literal l0 under lookahead. Tentatively asserts further literals l^0 under the hypothesis l0, to find branches that die early: new implications of l0 (binary clauses (~l0 OR W_k)) or a proof that l0 is false.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.45

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 45 (draft pagination); observed): The inner loop (73) is (72) without the weight computation: propagate binary implications and act only on ternary pairs with one false literal or two false literals (conflict). A conflict on l^0 makes ~l^0 Dtrue and records it as a new implication of l0; a conflict at the top level makes l0 proto false.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.45
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 46 (draft pagination); observed): Self-tuning trigger tau (initially 0): double-look only if H(l0) \> tau, otherwise decay tau to beta\*tau (damping factor beta, typically 0.999); after a double look that fails to refute l0, set tau = H(l0). DFAIL(l0) = ISTAMP prevents repeating l0 in the same round; it is skipped if T + 2S(Y+1) \> PT.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.46

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 45 (draft pagination); observed): On waerden(3,3;9) with Y = 8 and S = 8, DT = 130; double lookahead below literal 1 reaches a contradiction that makes 1 proto false before Algorithm X even looks at literal 2.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.45

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 46 (draft pagination); observed): Trigger mechanism from M. Heule and H. van Maaren, LNCS 4501 (2007), 258-271.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.46

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:alg-Y` (no unit record yet) |
| defined | `v4b:7.2.2.2:alg-Y` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Lookahead (for SAT branching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/lookahead-sat-solving/) | (observed) | pf6a p.45 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| → requires | [Algorithm 7.2.2.2X (Lookahead for Algorithm L)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-2-2x/) | (observed) | pf6a p.45 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Algorithm 7.2.2.2X (Lookahead for Algorithm L)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-2-2x/) | (observed) | pf6a p.45 step X10 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f6-textxt-36) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/) | p. 46, line 1 of step Y3 | algorithm | Step Y3 of Algorithm Y indexes LL and LO by the hatted subscript (j-hat) rather than j. | (observed) |
| [`err4f6.textxt:37`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f6-textxt-37) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/) | p. 46, in step Y7 | algorithm | Step Y7 of Algorithm Y is relabelled '[Assume also l.]' (instead of making l-hat-0 false) and no longer resets l, only T <- DT. | (observed) |
| [`err4f6.textxt:38`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f6-textxt-38) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/) | p. 46, in step Y8 | algorithm | Step Y8 of Algorithm Y must also restore BASE <- LBASE before setting CONFLICT <- X13 and exiting. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p46, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10010147.10010178.10010205.10010206` | related | (observed) | concept 'Computing methodologies → Artificial intelligence → Search methodologies → Heuristic function construction' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p46, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q6674930`](https://www.wikidata.org/wiki/Q6674930) | broader external class | (observed) | Wikidata item 'Look-ahead' (subprocedure that attempts to predict the effects of choosing a branching variable to evaluate or one of its values), enwiki sitelink en:Look-ahead_(backtracking), fetched from Special:EntityData rev 2257021446 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: a second level of look-ahead; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Look-ahead' (subprocedure that attempts to predict the effects of choosing a branching variable to evaluate or one of its values), enwiki sitelink Look-ahead (backtracking), not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Look-ahead_(backtracking)`](https://en.wikipedia.org/wiki/Look-ahead_(backtracking)) | broader external class | (observed) | enwiki sitelink of Wikidata Q6674930 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: a second level of look-ahead; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Look-ahead (backtracking)' is an article, not a redirect, with wikibase_item=Q6674930 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
