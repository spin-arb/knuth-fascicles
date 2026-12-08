# Bytewise comparison (SWAR less-than flags)

> Flags t_j = 128[x_j < y_j] (or [x_j <= y_j]) for all eight bytes of two words at once, by a median formula (2008 draft) or Juffa's 6-step average formula (2016); also bytewise max/min, Lamport's mixed test, and the borrow test h & (x - L) & ~x against a constant L, whose flags we characterise exactl

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/bytewise-comparison/

Concept `bytewise-comparison`, type technique.

# Bytewise comparison (SWAR less-than flags)

Flags t_j = 128[x_j < y_j] (or [x_j <= y_j]) for all eight bytes of two words at once, by a median formula (2008 draft) or Juffa's 6-step average formula (2016); also bytewise max/min, Lamport's mixed test, and the borrow test h & (x - L) & ~x against a constant L, whose flags we characterise exactly.

- **Record**: `bytewise-comparison` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bytewise-comparison.toml))
- **Type**: technique
- **Aliases**: byte comparison, SWAR comparison, multibyte max and min, bytes, testing relative order of

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 21 (draft pagination); observed): Given x = (x7...x0)_256 and y = (y7...y0)_256, compute a test word t with t_j = 128\[x_j \< y_j\] in each byte position, i.e. flags in the high bit of each byte (pf1a p.21; exercise 96 asks also for t_j = 128\[x_j \<= y_j\]). With h = #8080808080808080 and l = #0101010101010101 as in (87)-(88).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.21 and exercise 96 p.59

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 21 (draft pagination); observed): 2008 draft, 8 steps (eq. (93)): t = h & ~\<x ybar z\> with z = (x | h) - (y & hbar), where \<uvw\> is the bitwise median (majority); no borrow crosses a byte because (x_j | 128) - (y_j mod 128) \>= 1. With y = l only the high bits matter and the median collapses to x | z, giving (91).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.21 eq. (93), read from a 150 dpi render (the text layer loses the bars)
- **method** ([v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.1.3/), p. 153; observed): Replacement of (93) in Volume 4A p.153 (change dated 30 Jun 2016): a 6-step formula due to Norbert Juffa (2013), t = ((xbar & y) + (((xbar xor y) \>\> 1) & hbar)) & h; the shifted term ((xbar xor y) \>\> 1) & hbar equals ((xbar xor y) & lbar) \>\> 1, the quantity of the averaging formula (88).
  Evidence: [all4a-pre.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-all4a-pre-ps-gz) p.10 (entry 'Page 153 replacement for lines 7-11', 30 Jun 2016), read from a 130 dpi render
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/exercises/), p. 86 (draft pagination); observed): Bytewise max and min (exercise 98): flag the bytes with x_j \< y_j, widen each flag to a byte mask, AND it with x xor y to get v, then max = x xor v, min = y xor v. 2008 answer: 14 steps, evaluating the median of answer 96 in three steps by the footprint method of 7.1.2 because x xor y is known, mask by (t \<\< 1) - (t \>\> 7). 2016 answer: 13 steps using the new (93), mask by (t - (t \>\> 7)) + t. MMIX: BDIF t,x,y; ADDU z,y,t; SUBU w,x,t, since min(x,y) = x - (x monus y).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) answer 98 pp.86-87; [all4a-pre.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-all4a-pre-ps-gz) p.27 (new answer 98, 30 Jun 2016)
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/exercises/), p. 86 (draft pagination); observed): Lamport's 1975 compiler-optimisation problem (exercise 97): t_j != 0 iff x_j != 0, x_j != '\*' and x_j != y_j, and z_j = y_j if x_j = 0, '\*' if x_j is neither '\*' nor y_j, else x_j. Answer: three nonzero-byte tests in the form of (91) on x, x xor y and x xor '\*\*\*\*\*\*\*\*', a widened mask, and a blend; 20 steps.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) exercise 97 pp.59-60, answer 97 p.86

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/exercises/), p. 86 (draft pagination); provisional): Ours: for n fields of b bits, h & (x - L) & ~x flags field j iff x_j \< 2^(b-1) and 0 \< L_j - X_j \<= 2^(b-1) \* 2^(bj), where X_j = x mod 2^(b(j+1)) and L_j = L mod 2^(b(j+1)). Proof: byte j holds v = x_j - l_j - b_j with b_j = \[X_(j-1) \< L_(j-1)\], -v = ceil((L_j - X_j)/2^(bj)), and the high bit of v mod 2^b with x_j \< 2^(b-1) is set iff -2^(b-1) \<= v \<= -1. Hence Knuth's clause is exact for every x iff each l_j \< 2^(b-1) or l_j = 2^(b-1) with all lower fields of L zero (16513 of the 65536 two-byte constants); and the existence test t != 0 iff some x_j \< l_j is exact for every x iff every l_j \<= 2^(b-1), so the bound c \<= 128 on p.21 is sharp (L = #8101, x = #ffffffffffff0001 has x_1 = 0 \< 129 but t = 0).
  Evidence: [`research/inventory/swar-byte-comparison/tools/swar.py:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/tools/swar.py:) exhaustive for (b,n) = (3,3), (4,3), (8,2) over all x and all L, and at 64 bits (data/swar-run.txt)
- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/exercises/), p. 86 (draft pagination); observed): Borrow test against a constant (answer 94): (x - l)_j = (x_j - 1 - b_j) mod 256 with b_j the borrow from the right, so in (90) t_j != 0 iff (x_j...x0)_256 \< (1...1)_256 = (256^(j+1) - 1)/255; hence t_j can be nonzero when x_j is nonzero, never zero when x_j is zero. The answer adds a general clause: for any constant l = (l7...l0)_256, (90) gives t_j != 0 iff (x_j...x0)_256 \< (l_j...l0)_256 and x_j \< 128. Main text p.21: with l replaced by c\*l, 1 \<= c \<= 128, (90) and (91) test for bytes less than c, and the c need not be equal across positions.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) answer 94 p.86 (read from a 150 dpi render), p.21
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/exercises/), p. 86 (draft pagination); observed): Answer 96 (2008): for 0 \<= x, y \< 256 split x = 128 x_h + x_l, y = 128 y_h + y_l; then \[x \< y\] = \<xbar_h y_h \[x_l \< y_l\]\> (exercise 7.1.1-106) and \[x_l \< y_l\] = \[y_l + 127 - x_l \>= 128\]; hence \[x \< y\] = floor(\<xbar y z\>/128) with z = (xbar & 127) + (y & 127), so t = h & \<xbar y z\>, z = (xbar & hbar) + (y & hbar), equivalently h & ~\<x ybar zbar\> since zbar = (x | h) - (y & hbar) by (18). \[x \<= y\] = 1 - \[y \< x\]: swap x and y and complement, t = h & \<xbar y zbar\> with z = (x & hbar) + (ybar & hbar).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) answer 96 p.86, read from a 150 dpi render
- **proof** ([v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.1.3/exercises/), p. 598; observed): New answer 96 in Volume 4A p.598 (30 Jun 2016): for bytes, x \< y iff xbar + y \>= 256 iff floor((xbar + y)/2) \>= 128, so the bytewise average (88) applied to xbar and y, keeping only the high bits, gives the flags. For \[x \<= y\] the swap-and-complement step, with ybar xor x = xbar xor y, complement(u + v) = ubar - v and complement(ybar & x) = xbar | y, gives t = ((xbar | y) - (((xbar xor y) \>\> 1) & hbar)) & h; before the final & h each byte holds floor((xbar_j + y_j + 1)/2), a rounded-up average (Juffa).
  Evidence: [all4a-pre.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-all4a-pre-ps-gz) pp.26-27 (entry 'Page 598 new answer 96', 30 Jun 2016), read from 130 dpi renders

### Cost and measurements

- **cost** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 21 (draft pagination); observed): Steps: 8 for (93) as drafted, 6 for Juffa's (93); 14 (2008) or 13 (2016) for bytewise max and min; 20 for Lamport's problem; one MMIX BDIF gives monus directly.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.21, answers 97-98; [all4a-pre.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-all4a-pre-ps-gz) pp.10, 27
- **data** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 21 (draft pagination); provisional): Ours: every formula above (2008 (93) and answer 96 both forms, 2016 (93) and answer 96, Juffa's rounded-up-average remark, answers 97 and 98 in both versions) executes exactly: exhaustively over all 2^24 word pairs in a radix-16 three-field model, over all 65536 byte pairs at every byte position of 64-bit words with random context, and on 2\*10^5 random 64-bit pairs.
  Evidence: [`research/inventory/swar-byte-comparison/tools/swar.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/tools/swar.py), 59 of 59 checks pass (data/swar-run.txt)

### Limitations

- **limitation** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/exercises/), p. 86 (draft pagination); provisional): Ours, not Knuth's: the general-constant clause of answer 94 is false. Counterexamples at 64 bits: L = 128\*l (c = 128, which p.21 allows) and x = 0 give t = #0000000000000080, so bytes 1-7 are unflagged although each x_j = 0 \< 128 and (x_j...x0) \< (l_j...l0); and any field l_j \>= 129 fails already at j = 0 (L = 129, x = 0 gives t = 0). Exhaustive counts: 1069531136 field mismatches over all 2^16 x and all 2^16 L in two bytes; 6011904 in the radix-16 model with 3 fields. No admitted erratum corrects it (err4f1.textxt, all4a-pre.ps.gz, err4a.textxt checked 2026-12-06); the wording of the printed Volume 4A answer is unknown (not freely available).
  Evidence: [`research/inventory/swar-byte-comparison/tools/swar.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/tools/swar.py), run in data/swar-run.txt; LOG.md attempt 2
- **limitation** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 21 (draft pagination); provisional): Ours: (91) with l replaced by c\*l flags exactly the bytes x_j \< c for every c in 1..128 (no borrow occurs because (x_j | 128) \>= c); for c = 129 it fails (x = 0 gives t = 0). For constants above 128, or flags exact at every position for an arbitrary L, use (93) with y = L, which is exact for all byte pairs.
  Evidence: [`research/inventory/swar-byte-comparison/tools/swar.py:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/swar-byte-comparison/tools/swar.py:) every byte value at every position with random context, c = 1..129 (data/swar-run.txt)

### History

- **history** ([v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.1.3/), p. 153; observed): Juffa found the 6-step comparison in 2013 (Volume 4A change of 30 Jun 2016); Lamport posed the mixed byte test in 1975.
  Evidence: [all4a-pre.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-all4a-pre-ps-gz) p.10; [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) exercise 97 p.59

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/concepts/swar/) | (observed) | pf1a p.21 eq. (93) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| → generalises | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/concepts/zero-byte-test/) | (observed) | pf1a p.21: (93) reduces to (91) when y = l ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.21 eq. (93) uses the median <xyz> ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/concepts/swar/) | (observed) | pf1a p.21 eq. (93) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:320`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-320) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 598, new answer 96 | answer | A new answer 96 justifies the bytewise less-than test via complements and derives a companion formula, with N. Juffa's observation about rounded-up averages. | (observed) |
| [`all4a-pre.ps.gz:321`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-321) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 598, new answer 98 | answer | A new answer 98 gives a 13-step bytewise min/max swap using (93), and a 3-instruction MMIX alternative with BDIF. | (provisional) |
| [`all4a-pre.ps.gz:107`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-107) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 153, replacement for lines 7{11 | new-text | Lines 7-11 of page 153 are replaced by a new 6-step broadword formula (93) comparing bytes even when c exceeds 128, credited to Norbert Juffa in 2013. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [swar-byte-comparison](https://spin-arb.github.io/knuth-fascicles/research/inventory/swar-byte-comparison/) | `research/inventory/swar-byte-comparison/` | 1 counterexample, 1 theorem, 1 errata-candidate, 1 observation, 1 derivation, 1 next | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`68W10`](https://zbmath.org/classification/?q=cc%3A68W10) Parallel algorithms in computer science | related | (observed) | code and label 'Parallel algorithms in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.21: the zero-byte tests reread as tests for bytes less than a constant, comparing all eight bytes of a word at once; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Parallel algorithms in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a SWAR technique, placed as the swar concept is |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/classifications/acm-ccs-2012/) | `10003752.10003809.10010170` | related | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Parallel algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.21: the zero-byte tests reread as tests for bytes less than a constant, comparing all eight bytes of a word at once; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Theory of computation → Design and analysis of algorithms → Parallel algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: as for swar |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q3460296`](https://www.wikidata.org/wiki/Q3460296) | broader external class | (observed) | item Q3460296 'SWAR', enwiki sitelink 'SWAR', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.21: the zero-byte tests reread as tests for bytes less than a constant, comparing all eight bytes of a word at once; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-07: the English Wikipedia article 'SWAR' is about Q3460296 ('SWAR') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: SWAR, which the record's relation 'specialises swar' names (pf1a p.21) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:SWAR`](https://en.wikipedia.org/wiki/SWAR) | broader external class | (observed) | 'SWAR' is the enwiki sitelink of Q3460296 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.21: the zero-byte tests reread as tests for bytes less than a constant, comparing all eight bytes of a word at once; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed as the enwiki sitelink of Q3460296 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q3460296 |
