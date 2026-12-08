# open-questions--pf9b-ex40-pdi-counts

Investigation log (append-only). Claim: `open-questions--pf9b-ex40-pdi-counts`, mechanism `oq:pf9b:ex-40`.

## The located question (restated, not transcribed)

pf9b (`fasc9b.ps.gz`, sha256 d8ebee21…355f0ca, dated 5 November 2026), Section 7.2.2.8, *Perfect digital invariants*, pp.11-14; exercise 40 [HM46], p.24; answer 40, p.35. With pi_m x the sum of the m-th powers of the decimal digits of x, every order m > 0 has the two trivial solutions 0 and 1 of x = pi_m x. The exercise asks whether infinitely many orders have (a) exactly two solutions and (b) more than two. Answer 40 reports that empirical results for m <= 180 support (b) strongly and (a) mildly, regards both as true but beyond known proof techniques, and cites B. L. Schwartz, J. Recreational Mathematics 3 (1970), 88-92.

## Frozen rule and budget (written 2026-12-08 ~00:40Z, before any comparison)

- Evidence counts as evidence, never proof: a finite range of m with counts is computational evidence about (a) and (b), nothing more.
- Literature: freely available sources only, each pinned by URL, sha256 and date. Schwartz (1970) is not freely available here: recorded as cited by Knuth, unread.
- Independent implementation: `tools/pdi.c`, written for this investigation from the text's description (pp.11-12: at most m+1 digits; search over digit multisets; prune with decimal prefixes common to lower and upper bounds). Knuth's BACK-PDI was **not** compiled or run; it is the documented method, not an oracle here.
- Agreement: for each m in the reproduced range, the full sorted solution list (as (m+1)-digit strings with leading zeros) must equal Knuth's published table exactly; a count agreeing with a differing list is a disagreement.
- Phase A: every m in 1..120. Phase B: full searches of m = 173 and 174, the first two orders beyond Knuth's published table (A262094 asserts 174 has only the trivial solutions and implies 173 has more).
- Budget: 4 cores, at most 3 hours wall in all. Disagreement is re-run once (a second build with a different pruning switch or plain enumeration for small m) before it is recorded; nothing is reported outward (needs_louis if it ever came to that).

## Literature status (free sources, fetched 2026-12-08)

| source | sha256 | what it establishes |
|---|---|---|
| https://www-cs-faculty.stanford.edu/~knuth/perfect_digital_invariants.txt (Last-Modified 11 Sep 2015) | 858ec910…cb1255 | every solution for 0 <= m <= 172, as (m+1)-digit strings |
| https://www-cs-faculty.stanford.edu/~knuth/perfect_digital_invariants-sols.txt (11 Sep 2015) | d9cb8896…1e63 | the counts for 0 <= m <= 172; equal to the line counts of the table above for all 173 orders (checked) |
| https://www-cs-faculty.stanford.edu/~knuth/programs/back-pdi.w (19 May 2017) | 735cc261…f1440 | Knuth's BACK-PDI; read for its header only, not run |
| OEIS A255668 (rev #39, 4 Feb 2019; fmt=text sha 422b3543…221f) | | the counts; b-file to n = 172 from Knuth |
| OEIS A262094 (rev #25, 13 Apr 2026; fmt=text sha d214f7ee…d521; history page sha 460441b5…e104) | | orders with only the trivial solutions: Knuth's 34 terms to 166 (Sep 2015), extended by Zhao Hui Du on 12-13 Apr 2026 with 20 terms from 174 to 270 |
| OEIS A003321 (rev #45), A046761 (rev #15) | | smallest and largest nontrivial solution; b-files to n = 109 and 107 (Myers) |

So the free record of exercise 40's evidence reaches m <= 172 for full solution lists and m <= 270 for the trivial/nontrivial split (A262094 lists no term between 270 and its next unknown term, and is keyworded `more`; that the 20 new terms come from a complete search of 167..270 is the natural reading of the history thread, in which Du estimated another night's run for "4 or 5 more items", but the entry does not state its search range: provisional). Answer 40's own "m <= 180" range is therefore no longer the frontier of the free evidence. Through m = 270, A262094 lists 54 orders, of which 53 (excluding its a(1) = 1, see below) are trivial-only by the definition; the other 217 orders in 1..270 have a nontrivial solution.

Two observations from the comparison of these sources:
- Knuth's table gives 33 trivial-only orders in 1..172 (2, 12, 15, ..., 165, 166); they are exactly A262094's terms a(2)..a(34). A262094's a(1) = 1 is inconsistent with its own definition and comment: order 1 has the ten solutions 0..9 (A255668(1) = 10, A003321(1) = 2, Knuth's table). A convention that would admit m = 1 is not stated. Recorded as an observation; any OEIS correction is outward and not made here.
- Schwartz (1970), cited by answer 40: not freely available here; unread.

## Phase A result (frozen rule above)

`tools/pdi.c` (sha256 6704265…0de), gcc 13.3 -O3 -march=native, four processes, 2026-12-08 00:23-00:58Z. For every m in 1..120 the sorted solution list equals Knuth's table exactly (`data/phase-a-comparison.tsv`: 120 compared, 120 agree, 0 disagree). The run times (`data/phase-a-times.tsv`) grow roughly as m^7.6 (m = 120: 247 s on one core). All solutions in `data/phase-a-solutions.txt`.

Development notes (not verdicts): three prunings were tried on m = 40, 60, 80 before the frozen run. (1) Prefix test per child: 115 s at m = 80. (2) Adding a union test over all n_d <= K to cut the K loop: slower (156 s), dropped. (3) Using the forced prefix digits as lower and upper bounds on n_d: 37 s; with limb-wise prefix extraction, 15.8 s. Small-m counts (1..12) were checked against Knuth's table after each change.

## Phase B result (frozen rule above)

Same build, `pdi m m 4 s` for slices s = 0..3 (top-level split by n9 mod 4), 2026-12-08 01:08-01:50Z, about 21 minutes per order on four cores (`data/phase-b-times.tsv`; about 4,850 core-seconds and 14.7 and 15.3 billion search nodes). The environment restarted once at about 00:58Z; the resumed launch was found running twice over the same output files, killed, and restarted from scratch at 01:08Z; no output from the doubled run was kept.

- **m = 173: six solutions**, 0, 1 and four nontrivial 167-digit numbers (`data/phase-b-173.txt`, sha256 in the table below). Each was re-checked by direct big-integer evaluation of pi_173 x = x in Python.
- **m = 174: only 0 and 1** (`data/phase-b-174.txt`), agreeing with A262094's term 174 (Du, 2026) by an independent method.

Neither order is in Knuth's published table (which stops at 172); answer 40 implies Knuth has results to 180, unpublished in any free source found. These are the first freely published full solution lists for m = 173 and 174 that this investigation could find; that claim of priority is limited to the sources searched (Knuth's site, OEIS A252648, A255668, A262094, A003321, A046761 and a web search).

| file | sha256 |
|---|---|
| data/phase-b-173.txt | 117c5642677d419031d2c9f7431e0803986d02e0628fe3924d33d280569c37b4 |
| data/phase-b-174.txt | ae69a289523fc66ec97eb1c95873d91970852607917c0935dcc731f1237d8125 |
| data/phase-b-times.tsv | 8730b8110102c8b55e5c3a7eb97c583afdeeb682f6c93891584aa4524d7a12a3 |

Budget used: about 1 h 30 min of the frozen 3 h wall (00:23-01:50Z: phase A 35 min, phase B 43 min after the restart, the rest development and the 10 min lost to the doubled run). Stopped here by the frozen phase list; m = 175..180 are the next eligible step.
