# Algorithm 7.2.2.2X (Lookahead for Algorithm L)

> Algorithm L's per-node lookahead: preselect candidates by iterated scores, nest them in a forest, and explore each by propagation at graded truth degrees, forcing failed literals and scoring the rest.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-2x/

Concept `algorithm-7-2-2-2x`, type algorithm.

# Algorithm 7.2.2.2X (Lookahead for Algorithm L)

Algorithm L's per-node lookahead: preselect candidates by iterated scores, nest them in a forest, and explore each by propagation at graded truth degrees, forcing failed literals and scoring the rest.

- **Record**: `algorithm-7-2-2-2x` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2x.toml))
- **Type**: algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 44 (draft pagination); observed): Called at step L2 with L's data structures. Puts U \>= 0 forced literals in FORCE and ends by (i) satisfying all clauses, (ii) finding a contradiction, or (iii) computing scores H(l) from which L3 chooses a branch literal; it may also add binary clauses.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.44

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 41 (draft pagination); observed): Preselection: prefer 'participants' (variables some literal of which played u or v in step L8 above this node) over 'newbies', to keep focus while backtracking; rate x by r(x) = h(x) h(~x); while more than 2 C_max candidates remain, drop those rated above the mean (stop if none are dropped); then keep the top C_max.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.41
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 42 (draft pagination); observed): Nesting: the candidate literals and their BIMP implications form a dependency digraph; its strong components (Tarjan) give: unsatisfiable if l and ~l share a component, else one representative per component (S \<= 2C of them). A spanning subforest (the lookahead forest) lets a literal inherit everything implied by its parent.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.42
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 43 (draft pagination); observed): Exploration (72): for each forest literal l0 at degree T, propagate through BIMP, scan the TIMP pairs of each newly true literal, accumulate w = sum h(u)h(v) over pairs with both literals free, propagate pairs with one false literal and record those as windfalls W_i, then add the binary clauses (~l0 OR W_i).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.43
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 44 (draft pagination); observed): Outcomes per literal: a conflict makes ~l0 proto true (forced); when w = 0, step X9 forces l0 if H(l0) = 0 (an autarky) and otherwise adds the clause (l0 OR ~PARENT(l0)) (exercise 166); literals implied by both l0 and ~l0 are forced (exercise 167). The forest is swept repeatedly, BASE rising by 2S per pass and staying below PT, until a full pass forces nothing new.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.44
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 42 (draft pagination); observed): Visit the forest in preorder and assert each literal at truth degree twice its postorder rank (eq. (70)); then, during the lookahead on a node, exactly its ancestors' consequences are visible, because u is a proper ancestor of v iff u precedes v in preorder and follows it in postorder (exercise 2.3.2-20).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.42
- **invariant** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 43 (draft pagination); observed): On the stack R the truth degrees never increase from bottom to top (eq. (71)): VAL\[|R_{j-1}|\] | 1 \>= VAL\[|R_j|\] for 1 \< j \< E; real truths lie at the bottom, then near truths, proto truths and lower degrees.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.43

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 40 (draft pagination); observed): Rough score (64): h(l) = 0.1 + alpha \* sum over u in BIMP(l), u not fixed, of h^(u) + sum over (u,v) in TIMP(l) of h^(u) h^(v), with alpha a magic constant (typically 3.5) and h^ = h normalised so that the sum over all free literals is 2N (average 1).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.40
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 40 (draft pagination); observed): Refinement (65): h'(l) = 0.1 + alpha \* sum_{u in BIMP(l), u free} h(u)/h_ave + sum_{(u,v) in TIMP(l)} (h(u)/h_ave)(h(v)/h_ave), with h_ave = (1/2N) sum_l h(l). Near the root (d \<= 1) start from h = 1 and refine about five times; deeper, start from the parent's scores and refine once.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.40
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 40 (draft pagination); observed): Candidate limit (66): C_max = max(C0, C1/d), typically C0 = 30, C1 = 600.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.40
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 41 (draft pagination); observed): Sharper score (67): H(l) = sum of h(u) h(v) over all binary clauses (u OR v) that asserting l would create in step L9; computed by simulating L4-L9 without changing BIMP.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.41

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 41 (draft pagination); observed): waerden(3,3;9) at the root: H(1) = 168.6, H(2) = 157.3, H(3) = 233.4, H(4) = 231.8, H(5) = 284.0 (with symmetry H(6) = H(~6) = H(4), etc.), so the best branch is on x5.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.41

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/), p. 40 (draft pagination); observed): Based on M. Heule's lookahead solver march (2013).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz) p.40

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:alg-X` (no unit record yet) |
| defined | `v4b:7.2.2.2:alg-X` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Lookahead (for SAT branching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/lookahead-sat-solving/) | (observed) | pf6a p.40-44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz)) |
| → implements | [Autarky](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/autarky/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz)) |
| → implements | [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/strong-component/) | (observed) | pf6a p.41-42 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz)) |
| → requires | [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-2l/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz)) |
| → requires | [Algorithm 7.2.2.2Y (Double lookahead for Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-2y/) | (observed) | pf6a p.45 step X10 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-2l/) | (observed) | pf6a p.38 step L2 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Algorithm 7.2.2.2Y (Double lookahead for Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-2y/) | (observed) | pf6a p.45 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:33`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f6-textxt-33) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f6/) | p. 44, in step X2 | algorithm | Step X2 of Algorithm X now assigns N <- n - F as a separate action and explicitly zeroes VAL[l] for each free literal before computing its rough score h(l) by (65). | (observed) |
| [`err4f6.textxt:34`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f6-textxt-34) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f6/) | p. 44, line 6 of step X3 | algorithm | Reverses a comparison in step X3 of Algorithm X: candidates are those whose rating is less than, not greater than, the threshold. | (observed) |
| [`err4f6.textxt:35`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f6-textxt-35) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f6/) | p. 44, line 3 of step X7 | algorithm | Adds a warning '(beware of overflow)' to the test BASE + 2S >= PT in step X7 of Algorithm X. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p40, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | related | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p40, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | related | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p40, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/acm-ccs-2012/) | `10010147.10010178.10010205.10010206` | related | (observed) | concept 'Computing methodologies → Artificial intelligence → Search methodologies → Heuristic function construction' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p40, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q6674930`](https://www.wikidata.org/wiki/Q6674930) | broader external class | (observed) | Wikidata item 'Look-ahead' (subprocedure that attempts to predict the effects of choosing a branching variable to evaluate or one of its values), enwiki sitelink en:Look-ahead_(backtracking), fetched from Special:EntityData rev 2257021446 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: Algorithm X is Algorithm L's look-ahead procedure; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Look-ahead' (subprocedure that attempts to predict the effects of choosing a branching variable to evaluate or one of its values), enwiki sitelink Look-ahead (backtracking), not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Look-ahead_(backtracking)`](https://en.wikipedia.org/wiki/Look-ahead_(backtracking)) | broader external class | (observed) | enwiki sitelink of Wikidata Q6674930 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: Algorithm X is Algorithm L's look-ahead procedure; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Look-ahead (backtracking)' is an article, not a redirect, with wikibase_item=Q6674930 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
