# Nim (game)

> The take-away game on several piles, won by the player to move exactly when the nim sum of the pile sizes is nonzero; its second-order extension is decided by two linear equations over Conway's field.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/nim/

Concept `nim`, type puzzle.

# Nim (game)

The take-away game on several piles, won by the player to move exactly when the nim sum of the pile sizes is nonzero; its second-order extension is decided by two linear equations over Conway's field.

- **Record**: `nim` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/nim.toml))
- **Type**: puzzle
- **Aliases**: game of Nim

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/7.1.3/exercises/), p. 52 (draft pagination); observed): k piles of sticks; a move removes any positive number of sticks from one pile; a player with no move loses (pf1a exercise 9, p.52). The player to move can force a win iff a1 ^ ... ^ ak != 0 (answer 9, p.71, citing Bouton 1901-02): by the Sprague-Grundy rule of exercise 8 the piles are equivalent to a single pile of size a1 ^ ... ^ ak. The game gives the nim sum its name (p.2).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz) p.52, p.71, p.2
- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/7.1.3/exercises/), p. 52 (draft pagination); observed): Second-order nim (exercise 13 \[M32\]): as Nim on piles a_1..a_k, but a move may instead reduce some a_j and simultaneously replace an earlier pile a_i (i \< j) by any nonnegative integer whatever. Introduced by Berlekamp, Conway and Guy, Winning Ways, end of Chapter 14 (per answer 13).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz) p.52 (exercise 13), p.73 (answer 13)

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/7.1.3/exercises/), p. 52 (draft pagination); observed): The player to move in second-order nim can force a win iff a_2 XOR ... XOR a_k != 0 or a_1 != a_3 XOR (2 (x) a_4) XOR ... XOR ((k - 2) (x) a_k), with (x) the nim product of Conway's field. Losing positions are thus those satisfying both nim-linear equations.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz) p.52 (exercise 13)
- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/7.1.3/exercises/), p. 52 (draft pagination); provisional): Interpretation (ours, not in pf1a): the losing positions with piles below F = 2^(2^r) are the kernel of a 2 x k matrix over the subfield GF(F) whose columns (0,1), (1,0), (1,1), (1,2), ..., (1,k-2) are distinct points of the projective line over GF(F); any two are independent, so the losing positions form a linear \[k, k-2, 3\] MDS code over GF(F) when k - 2 \< F (|P| = F^(k-2), closed under nim sum and nim scaling, minimum Hamming distance 3 = no single move joins two losing positions). Checked for (k, F) = (4, 16), (5, 16), (5, 4); with k = 6 and F = 4 the coefficient 4 lies outside GF(4) and every losing position has a_6 = 0. Literature status of this reading not established here.
  Evidence: [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py); data/readback-run.txt
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/7.1.3/exercises/), p. 73 (draft pagination); observed): From a losing position no move keeps both equations: a move changes at most two piles, and keeping both would need x XOR y = x' XOR y' together with (a (x) x) XOR (b (x) y) = (a (x) x') XOR (b (x) y') for distinct coefficients a != b, which forces (x, y) = (x', y'). From a winning position: if the first sum is nonzero, reduce some a_j (j \>= 2) to zero it and set a_1 to the required value; otherwise if a_1 is too large reduce it; otherwise pick j \>= 3 and a smaller a_j' and use the mex definition of nim multiplication to find i \< j with 2 \<= i, setting a_j \<- a_j' and a_i \<- a_i XOR a_j XOR a_j'.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz) p.73 (answer 13)

### Cost and measurements

- **data** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/7.1.3/exercises/), p. 52 (draft pagination); provisional): Checks (ours): the characterisation is inductively consistent (every move from a losing position reaches a winning one; every winning position has a move to a losing one) on all 65536 four-pile positions with piles below 16 (256 losing) and all 32768 five-pile positions with piles below 8.
  Evidence: [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py); data/readback-run.txt

### Examples

- **example** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/7.1.3/exercises/), p. 52 (draft pagination); observed): With k = 4 and (a_1, a_2, a_3, a_4) = (7, 5, 0, 5): 5 XOR 0 XOR 5 = 0 but a_3 XOR (2 (x) 5) = 10 != 7, so the mover wins, and the only winning move is to (7, 5, 6, 3). Reproduced by exhaustive move enumeration (replacement values below 16 suffice, since a larger replaced pile breaks one of the equations).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz) p.52 (exercise 13); reproduced by [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py); data/readback-run.txt

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/nim-sum/) | (observed) | pf1a exercise 9 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz)) |
| → requires | [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/minimal-excludant/) | (observed) | pf1a answer 9 p.71 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz)) |
| → requires | [Nim multiplication (Conway's field)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/nim-multiplication/) | (observed) | pf1a exercise 13 p.52; answer 13 p.73 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/minimal-excludant/) | (observed) | pf1a answer 9 p.71 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/nim-sum/) | (observed) | pf1a exercise 9 p.52; answer 9 p.71 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/errata/#err4f1-textxt-24) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/v4f1/) | p. 52, new copy for last line of exercise 9 | exercise | Adds a hint to exercise 9 (Nim): use exercise 8. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [nim-field-operative](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/research/inventory/nim-field-operative/) | `research/inventory/nim-field-operative/` | 1 observation, 1 obstruction, 1 operation, 1 conjecture | 1 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/classifications/msc2020/) | [`91A46`](https://zbmath.org/classification/?q=cc%3A91A46) Combinatorial games | broader external class | (observed) | code and label 'Combinatorial games' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.52: the game Nim and its second-order variant in the exercises; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Combinatorial games' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/classifications/acm-ccs-2012/) | `10003752.10010070.10010099.10010100` | related | (observed) | concept 'Theory of computation → Theory and algorithms for application domains → Algorithmic game theory and mechanism design → Algorithmic game theory' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.52: the game Nim and its second-order variant in the exercises; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Theory of computation → Theory and algorithms for application domains → Algorithmic game theory and mechanism design → Algorithmic game theory' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/classifications/wikidata/) | [`Q724409`](https://www.wikidata.org/wiki/Q724409) | exact match | (observed) | item Q724409 'Nim', enwiki sitelink 'Nim', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.52: the game Nim and its second-order variant in the exercises; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Nim' is about Q724409 ('Nim') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/classifications/wikipedia/) | [`en:Nim`](https://en.wikipedia.org/wiki/Nim) | exact match | (observed) | 'Nim' is the enwiki sitelink of Q724409 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.52: the game Nim and its second-order variant in the exercises; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/classifications/wikidata/) | [`Q1687147`](https://www.wikidata.org/wiki/Q1687147) | related | (observed) | item Q1687147 'Sprague–Grundy theorem', enwiki sitelink 'Sprague–Grundy theorem', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.52, p.71: Nim positions valued by nim sums and mex, the Sprague-Grundy theory (p.71); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Sprague–Grundy theorem' is about Q1687147 ('Sprague–Grundy theorem') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/classifications/wikipedia/) | [`en:Sprague–Grundy_theorem`](https://en.wikipedia.org/wiki/Sprague–Grundy_theorem) | related | (observed) | 'Sprague–Grundy theorem' is the enwiki sitelink of Q1687147 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.52, p.71: Nim positions valued by nim sums and mex, the Sprague-Grundy theory (p.71); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
