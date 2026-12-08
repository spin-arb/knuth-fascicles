# Zero-suppressed decision diagram (ZDD)

> Minato's variant of the BDD for families of sets: same nodes, but a branch from xi to xj with j > i+1 means the skipped variables must be 0, and nodes whose HI is FALSE are removed; it is the natural representation of sparse families (exact covers, simple paths, prime implicants) and its size Z(f) n

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/zero-suppressed-decision-diagram/

Concept `zero-suppressed-decision-diagram`, type data-structure.

# Zero-suppressed decision diagram (ZDD)

Minato's variant of the BDD for families of sets: same nodes, but a branch from xi to xj with j > i+1 means the skipped variables must be 0, and nodes whose HI is FALSE are removed; it is the natural representation of sparse families (exact covers, simple paths, prime implicants) and its size Z(f) never differs from B(f) by more than a factor of about (n+1)/2.

- **Record**: `zero-suppressed-decision-diagram` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/zero-suppressed-decision-diagram.toml))
- **Type**: data-structure
- **Aliases**: ZDD, zero-suppressed BDD, ZBDD

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 47 (draft pagination); observed): Nodes as in a BDD, interpreted differently: an arc from a branch on xi to a branch on xj, j \> i+1, means f is false unless x(i+1) = ... = x(j-1) = 0. LO = HI is permitted and FALSE need not occur at all.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.47
- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 48 (draft pagination); observed): As a family of sets: the root names the smallest element in some member; HI and LO are the subfamilies that do and do not contain it; FALSE is the empty family and TRUE the family {emptyset}. The family {{1,3},{2},{2,5}} has the same ZDD for every n \>= 5, while its BDD needs extra nodes forcing the absent variables to 0. Nodes correspond to zeads.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.48

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 49 (draft pagination); observed): Synthesis (AND, OR, XOR, ...), counting, optimisation (analogues of Algorithms C and B, a little easier than for BDDs) and sifting all carry over (exercises 197-209). ZDDs win when solutions are sparse (nu x small when f(x) = 1), the more so when they are few.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.49
- **construction** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 49 (draft pagination); observed): Exact cover: with xj selecting row j of a 0-1 matrix, the solutions are AND over columns j of S1(Xj), where Xj is the set of row variables with a 1 in column j (eq. (129)). Dominoes on the 8x8 board (112 variables): Z = 2300, 12,988,816 tilings; monominoes, dominoes and trominoes: Z = 512,227 on 468 variables, 92,109,458,286,284,989,468,604 coverings, about 75 megamems. Mutilated chessboard: 324,480 near-solutions, all with at least two 1s in column 61, so ANDing \[X61 = 1\] gives FALSE.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.49
- **construction** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 51 (draft pagination); observed): Paths: for a dag whose sources have out-degree 1 and sinks in-degree 1, the ZDD of all source-to-sink paths, on arc variables in topological order, has the dag's shape (Fig. 28, exercise 224). Simple paths in graphs: 12 corner-to-corner paths in the 3x3 grid; 789,360,053,252 in P8xP8 with a ZDD of at most 33,580 nodes (exercise 225); 603,841,648,931 simple cycles of P8xP8 from a ZDD of 22,275 nodes (exercise 226).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.51

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 48 (draft pagination); observed): As printed in the draft: qk \>= zk, qk \<= 1 + z0 + ... + z(k-1), qk \<= zk + ... + zn, Z(f) \>= 2qk - 1 (eqs. (123)-(125)), hence Z(f) \<= ((n+1)/2)(B(f)+1) and B(f) \<= ((n+1)/2)(Z(f)+1) (eq. (126)). Knuth's errata for the printed Fascicle 1 replace these: q'k, counting only nonzero subtables of order n-k, satisfies q'k \>= zk (k \< n), q'k \<= 1 + z0 + ... + z(k-1), q'k \<= zk + ... + zn, Z(f) \>= 2q'k - 1, whence Z(f) \<= (n/2)(B(f)+1) + 1 and B(f) \<= (n/2)(Z(f)+1) + 2.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.48; sources/knuth/errata/err4f1.textxt line 489 (page 4f1.118)

### Cost and measurements

- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 48 (draft pagination); observed): C6: about 40% of the BDD nodes of (12) disappear in the ZDDs (122). Contiguous USA: independent-set and kernel BDDs of 428 and 780 nodes become ZDDs of 177 and 385 (160 and 335 after sifting).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.48
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 50 (draft pagination); observed): Dictionaries: the 5757 five-letter words of the Stanford GraphBase as a 25-variable function (5 bits per letter) give Z = 6233 (B = 8870); as a 130-variable one-hot family (letter-position variables), Z = 5020 while B = 46,189. Partial-match and approximate queries are easy.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.50

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 52 (draft pagination); observed): Bryant's question (2008): a shortest tour of the 48 contiguous-state capitals crossing each state once. Paths CA to ME: ZDD 7850 nodes, 437,525,772,584 simple paths, generating function 4z^11 + 124z^12 + 1539z^13 + ... + 33385461z^46 + 2707075z^47 (eq. (134)), so 2,707,075 Hamiltonian paths CA to ME (ZDD 4726, exercise 227); all Hamiltonian paths from ME: ZDD 28,808 nodes, 68,656,026 paths; Algorithm B then gives the minimum route (exercise 230).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.52

### History

- **history** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 47 (draft pagination); observed): Introduced by Shin-ichi Minato, ACM/IEEE Design Automation Conf. 30 (1993), 272-277; retrospective in Software Tools for Technology Transfer 3 (2001) (p.56).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.47

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) |
| occurs | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/works/pf9c/7.2.2.9/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/concepts/binary-decision-diagram/) | (observed) | programs.html entry BDD15 ([programs.html](https://spin-arb.github.io/knuth-fascicles/sources/#src-programs-html)) (ZDD package for Section 7.1.4) |
| → requires | [Zead](https://spin-arb.github.io/knuth-fascicles/concepts/zead/) | (observed) | pf1b p.48 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz)) |
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/concepts/exact-cover-problem/) | (observed) | pf1b p.49 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz)) |
| → requires | [Family algebra (join, meet, delta of set families)](https://spin-arb.github.io/knuth-fascicles/concepts/family-algebra/) | (observed) | pf1b p.51 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1Z (dancing with ZDDs)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-1z/) | (observed) | pf5c:7.2.2.1 pp.55-56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5c-ps-gz)) |
| ← required by | [Family algebra (join, meet, delta of set families)](https://spin-arb.github.io/knuth-fascicles/concepts/family-algebra/) | (observed) | pf1b p.51 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/concepts/prime-implicant/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz)) |
| ← implemented by | [SIMPATH (ZDDs of simple paths)](https://spin-arb.github.io/knuth-fascicles/concepts/simpath/) | (observed) | programs.html entry SIMPATH ([programs.html](https://spin-arb.github.io/knuth-fascicles/sources/#src-programs-html)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:361`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-361) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 670, line 5 | algorithm | In a ZDD routine on page 670, a case is added: if f_o > g_o, cache and return the AND of two recursive NONSUB results; otherwise continue. The head prints a day and year but no month. | (observed) |
| [`all4a-pre.ps.gz:362`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-362) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 670, line 11 | algorithm | On page 670 an equality v = f_o is changed to an assignment. | (observed) |
| [`all4a-pre.ps.gz:363`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-363) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 670, line 16 | algorithm | On page 670 the operation NONSUP is corrected to BUTNOT. | (observed) |
| [`all4a-pre.ps.gz:137`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-137) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 253, caption to Fig. 28 | wording | The caption of Fig. 28 says omitted from this ZDD diagram. | (observed) |
| [`all4a-pre.ps.gz:138`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-138) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 256, line 2 of Theorem S | math | In Theorem S, x_1 is corrected to e_1 in a set-union formula. | (observed) |
| [`all4a-pre.ps.gz:149`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-149) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 272, append a hint to exercise 187 | exercise | Exercise 187 gains a hint: as a BDD comes from a QDD by removing nodes with HI = LO, a ZDD comes by removing nodes whose HI is the bottom sink. | (observed) |
| [`err4a.textxt:6`](https://spin-arb.github.io/knuth-fascicles/errata/#err4a-textxt-6) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. ix, new paragraph to follow line 4 | new-text | New paragraph pointing to Knuth's programs web page, singling out the BDD14 and BDD15 toolkits for BDDs and ZDDs and the SIMPATH program of exercise 7.1.4-225. | (observed) |
| [`err4f1.textxt:94`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-94) | [v4f1](https://spin-arb.github.io/knuth-fascicles/works/v4f1/) | p. 204, in answer 115 | math | Reverses a correspondence between branches and subtables and changes q_k to q'_k, matching the repaired z-profile inequalities. | (observed) |
| [`err4f1.textxt:110`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-110) | [v4f1](https://spin-arb.github.io/knuth-fascicles/works/v4f1/) | p. 230, last three lines of answer 217 | math | Replaces the stated count of strongly separated coverings and notes the ZDD size and effort needed; backtracking is faster. | (observed) |
| [`err4f1.textxt:116`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-116) | [v4f1](https://spin-arb.github.io/knuth-fascicles/works/v4f1/) | p. 240, line $-1$ of answer 255 | bibliography | Corrects the page range of the Minato-Arimura workshop citation (3-10 becomes 4-11). | (observed) |
| [`err4f1.textxt:47`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-47) | [v4f1](https://spin-arb.github.io/knuth-fascicles/works/v4f1/) | p. 118, replacement for lines $-11$ through $-6$ | math | Replaces (123)-(125) and adds (126): redefines the z-profile inequalities with q' counting only nonzero subtables, giving mutual bounds between BDD and ZDD sizes. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (observed) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/classifications/acm-ccs-2012/) | `10002950.10003648.10003649.10003653` | related | (observed) | concept 'Mathematics of computing → Probability and statistics → Probabilistic representations → Decision diagrams' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree-with-note ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A004003`](https://oeis.org/A004003) | related | (observed) | OEIS A004003 name read 2026-12-04: 'Number of domino tilings (or dimer coverings) of a 2n X 2n square.'; draft values among its terms: 12988816 (pf1b p.49) ([`research/inventory/pf1b-bdd/data/oeis-entries-2026-12-04.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/oeis-entries-2026-12-04.tsv)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (OEIS entry JSON fetched 2026-12-08, digest in [`research/crosswalk/printed-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A007764`](https://oeis.org/A007764) | related | (observed) | OEIS A007764 name read 2026-12-04: 'Number of nonintersecting (or self-avoiding) rook paths joining opposite corners of an n X n grid.'; draft values among its terms: 12; 789360053252 (pf1b p.52) ([`research/inventory/pf1b-bdd/data/oeis-entries-2026-12-04.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/oeis-entries-2026-12-04.tsv)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (OEIS entry JSON fetched 2026-12-08, digest in [`research/crosswalk/printed-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A140517`](https://oeis.org/A140517) | related | (observed) | OEIS A140517 name read 2026-12-04: 'Number of cycles in an n X n grid.'; draft values among its terms: 603841648931 (pf1b p.52) ([`research/inventory/pf1b-bdd/data/oeis-entries-2026-12-04.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/oeis-entries-2026-12-04.tsv)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (OEIS entry JSON fetched 2026-12-08, digest in [`research/crosswalk/printed-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q8069463`](https://www.wikidata.org/wiki/Q8069463) | exact match | (observed) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Zero-suppressed decision diagram' is about Q8069463 ('Zero-suppressed decision diagram') ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Zero-suppressed_decision_diagram`](https://en.wikipedia.org/wiki/Zero-suppressed_decision_diagram) | exact match | (observed) | article title confirmed to exist by the same query ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)), which gives 'wikibase_item=Q8069463'; match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
