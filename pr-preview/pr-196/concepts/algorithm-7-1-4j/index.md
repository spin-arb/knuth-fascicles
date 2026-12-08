# Algorithm J (Sifting a variable)

> Rudell's sifting step: move one variable through every position of the current order by adjacent swaps, remember the smallest BDD-base size seen, and return the variable there; applied once per variable it is the standard dynamic reordering heuristic.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-1-4j/

Concept `algorithm-7-1-4j`, type algorithm.

# Algorithm J (Sifting a variable)

Rudell's sifting step: move one variable through every position of the current order by adjacent swaps, remember the smallest BDD-base size seen, and return the variable there; applied once per variable it is the standard dynamic reordering heuristic.

- **Record**: `algorithm-7-1-4j` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-4j.toml))
- **Type**: algorithm
- **Aliases**: sifting, Rudell sifting, autosifting

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 41 (draft pagination); observed): Moves xk to an optimum position relative to the fixed order of the other variables, by repeated adjacent swaps xj-1 \<-\> xj (exercise 147); S is the current size of the base.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.41

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 41 (draft pagination); observed): Sift towards the nearer end first (up if k \<= n/2, else down), recording the minimum size s; then go back past the start to the other end; finally return to the position where S = s (steps J1-J7).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.41
- **invariant** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 42 (draft pagination); observed): During the swaps the original variable xk occupies the moving position; the draft says it is the variable currently called xj, and Knuth's errata for the printed Fascicle 1 correct this to 'currently called either x(j-1) or xj'.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.42; sources/knuth/errata/err4f1.textxt line 475 (page 4f1.112)

### Cost and measurements

- **cost** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 42 (draft pagination); observed): About n to 2.5n swaps per variable; aborting a direction when S exceeds 1.2s, 1.1s or 1.05s saves time with little loss. Full sifting applies Algorithm J once to each variable (exercise 151); it explores only about (n-1)^2 orderings of n!.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.42
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 42 (draft pagination); observed): USA independent sets: the hand ordering (104) gives 428 nodes; moving WV up between MD and DC saves 18; sifting every variable (4663 swaps, under 4 megamems) gives 345 with ordering (106). From alphabetic order (306,214 nodes) sifting yields 2871 for 430 megamems (210 M with the 1.1s abort, 155 M and 2946 nodes with 1.05s); autosifting during construction whenever the size doubles gives 419 nodes in about 60 megamems with ordering (108), and further sifts give 354 (ordering (109)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.42

### Limitations

- **limitation** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 43 (draft pagination); observed): Sifting can be stuck at a non-optimum ordering even for a function of four variables (exercise 134); repeated passes usually gain little.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.43

### History

- **history** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/), p. 41 (draft pagination); observed): Proposed by Richard Rudell together with the swap-in-place algorithm (ICCAD-93).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz) p.41

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf1b/7.1.4/) |
| defined | `v4f1:7.1.4:alg-J` (no unit record yet) |
| defined | `v4a:7.1.4:alg-J` (no unit record yet) |
| defines (unit record) | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4a/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Swapping adjacent levels of a BDD base (Rudell's swap in place)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/bdd-level-swap/) | (observed) | pf1b p.41 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz)) |
| → analyses | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/binary-decision-diagram/) | (observed) | pf1b p.42 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f1-textxt-43) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f1/) | p. 110, line $-14$ | wording | Rephrases the claim that each bead of level j-1 of f spawns at most two half-size beads. | (observed) |
| [`err4f1.textxt:44`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f1-textxt-44) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f1/) | p. 112, line 8 | math | Corrects which index a variable has after the move: the original x_k is currently x_{j-1} or x_j. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/acm-ccs-2012/) | `10010583.10010682.10010690` | related | (observed) | concept 'Hardware → Electronic design automation → Logic synthesis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): concept and path 'Hardware → Electronic design automation → Logic synthesis' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (observed) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: reorders the variables of a BDD base; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q864155 label 'binary decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.41 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: reorders the variables of a BDD base; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.41 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
