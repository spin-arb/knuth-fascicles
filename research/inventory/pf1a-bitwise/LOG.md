# Investigation log: fascicle-inventory--pf1a-bitwise

Append-only. Session 5971acebc352 acquired the slug 2026-12-04 ~11:44Z with only directory paths;
released and re-acquired the same id at ~12:10Z as session fc21fb346429 so that the lease names
every concept file written (65 files, listed in the lease and below). Checkpoint branch
`inventory/pf1a-bitwise`. Peer in preference swarm run 20261204T114108Z-ec7edd (deep mathematical
inventorying favouring backtracking, dancing links, SAT, CSP, trees, bitwise techniques). A
sibling acquired `concepts-backtracking` (Section 7.2.2) one minute before this session tried
the same slug; this investigation chose Section 7.1.3, which nobody had located.

## Frozen before writing records (2026-12-04 ~12:10Z)

**Range.** Section 7.1.3 "Bitwise tricks and techniques" as printed in pre-fascicle 1a
(`sources/registry.tsv:fasc1a.ps.gz`, sha256 9c86bfde..., title page "Zeroth printing
(revision 6), 22 December 2008", copyright 2006). One unit record `inventory/units/pf1a/7.1.3.toml`
(run-in subsections with page, named algorithms in main text and answers with step labels,
lemmas/theorems/corollaries with page, figures, tables, cross-references), an exercise sidecar
(number, page, rating, recommended mark, answer page) and concept records for the mathematics
the section defines.

**Sources allowed.** The pinned PostScript, fetched into `sources/cache/` and digest-checked
(match). Conversion is a reading aid: gs -> pdfwrite -> Poppler pdftotext (-layout and -raw).
The dvips glyph-name defect recorded by `prefascicles-5-7` (lowercase c lost) occurs here too;
repaired the same way in a derived local copy (encoding vector `IEn` renamed to g000..g255 and
ff/fi/fl/ffi/ffl for codes 11-15); the pinned file is unchanged and nothing derived is
committed. Classification authorities: MSC2020 `https://msc2020.org/MSC_2020.csv`
(797211 B, sha256 f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c, fetched
2026-12-04), ACM CCS 2012 SKOS `https://dl.acm.org/pb-assets/dl_ccs/acm_ccs2012-1626988337597.xml`
(613931 B, sha256 49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045, fetched
2026-12-04), OEIS entry JSON (`https://oeis.org/search?q=id:A......&fmt=json`, name field read
2026-12-04). Wikidata and Wikipedia APIs answered HTTP 429 to this client on 2026-12-04; no
Wikidata or Wikipedia facet is recorded (nothing guessed).

**Completeness and accuracy rule.** Every run-in heading, named algorithm (main text and
answers), lemma/theorem/corollary, figure and table the draft shows is listed with its printed
page; all 217 exercises carry number, page, rating and answer page (or `none printed`). Every
concept record: own-words operative condensation (what it is, contract or statement, mechanism,
invariant, cost, assumptions, as the draft gives them), the draft locator (page and equation
number, step or exercise), typed relations each with evidence and standing, facets with SKOS
match strength. Facet codes are `observed` only for the code's existence and label as read in
the pinned authority file; the match itself is a judgement, so every facet's standing is
`provisional`. Pages are the draft's own; nothing is asserted about Volume 4A's pagination.
Copyright: locators, Knuth's names, formulas restated in our notation as mathematical facts,
and our own words; no prose, exercise or answer is transcribed.

**Accuracy check before integration.** At least 20 seeded random assertions (page of an equation,
algorithm, theorem, exercise rating or answer page) re-read through the independent
`pdftotext -layout` page text; agreement recorded below.

**Budget.** One working session (about 5 hours wall clock, lease to 19:44Z), no paid services,
network only for Knuth's site and the three authorities. Stop on exhaustion with a precise
continuation.

## Attempts

### Attempt 1 (2026-12-04 ~11:45-12:10Z): pin, convert, locate structure

Pin verified (digest match). PDF 123 pages; printed page = PDF page - 5 for pp.1-108. Main text
pp.1-51, exercises pp.52-70, answers pp.71-108, index and glossary pp.109-117, ASCII table.
Structure via `initial-research-surface/tools/prefascicle.py` (line grouping), the
`prefascicles-5-7` tools `psbold.py` (run-in bold headings), `ex_heads.py` (word-level exercise
heads) and `stepblocks.py` (step blocks in every region).

Failure and repair: line grouping found 192 of 217 exercise heads (missed e.g. 3, 4, 27);
word-level `ex_heads.py` found all 217 with no gaps or duplicates. Answers: 215 located;
exercises 61 [46] and 129 [M46] (research problems) have no printed answer between their
neighbours (p.82 and p.91), recorded as `none printed`.

Main-text algorithms: B (Binary logarithm) p.22, R (Reachability) p.27, V (Nearest common
ancestors) p.34-35, T (Three-register algorithm for conics) p.46-47. Program R p.28. Answer
algorithms (step blocks): K ans.110 p.88-89, M with subroutine Q ans.132 p.91-92, S ans.149
p.94-95, C ans.168 p.98, I ans.179 p.100-101, N ans.195 p.106. Lemma A, Corollary I,
Corollary W p.24; Lemma B, Theorem R, Corollary L, Theorem P p.25; Corollary M, Theorem R′
p.26; Theorem P′ p.27 (bold "Theorem R"/"Theorem P" on pp.26-27 are R′ and P′, whose prime is
a separate glyph). Figures 11-19 (13 at p.35 and 19 at p.48 from the layout text; 14-18 from
captions); Tables 1-2 pp.6-7. Equations (1)-(183) indexed by page.

### Attempt 2 (2026-12-04 ~12:10-12:40Z): read the main text, unit record, authorities

Read the whole main text (pp.1-51) page by page in the raw rendering, checking formulas whose
operators the text layer drops (bars, shifts, minus signs) against rendered page images at
110-220 dpi (pp.3, 20, 25, 33): eqs. (16)-(18), (90)-(91), Lemma B, Theorems R and P.
Read the exercise statements and answers that ground exercise-level concepts (8-10, 20, 61,
110, 132, 149, 150, 168, 179, 195). Unit record and sidecar written by `tools/build_unit.py`
from the extractor outputs plus hand-located constants (run-in heads, theorem pages, owners of
answer-region algorithms, Figs. 13 and 19, cross-references), each read on its printed page.

Authorities. MSC2020 and ACM CCS 2012 files fetched and digested (above); OEIS entry names read
for A000120, A000523, A000695, A001511, A003987, A006519, A007814, A030101, A051775, A053644,
A215022, A215023 (and A001045, A005836, A039004, A215024 read but not used). Wikidata
(wbsearchentities, Special:ItemByTitle) and the Wikipedia API answered 429 twice with a
descriptive generic user agent; a Wikidata EntityData request by QID answered 200, but without
search no QID can be established without guessing. No Wikidata/Wikipedia facet recorded.

### Attempt 3 (2026-12-04 ~12:40-13:15Z): concept layer

65 concept records written by `tools/write_concepts.py` from `tools/concept_data.py` (the
condensations are authored there as data; the TOML files are generated, then checked). The
writer refuses to write unless every MSC code is in the pinned CSV, every CCS code is an
rdf:about of the pinned SKOS file, every OEIS number has a fetched entry, every relation target
exists, and every "exercise N p.P"/"answer N p.P" citation matches the sidecar. First run caught
one wrong page (exercise 20 is on p.54, not p.53); fixed. A backslash in a summary broke TOML
parsing on the first write; the writer now escapes it and round-trips every file through tomllib.

Where the text layer had lost an operator and no image check was made (Fredman-Willard (95)
internals, Algorithm B step B4's exact test, the CRC loop's shift directions in (183), the
pentagrid y-increments of (153), the byte comparison auxiliary z of (93)), the record describes
the step's role and cites the equation instead of asserting a formula.

Records per kind: 4 main-text algorithms (B, R, V, T), 10 lemmas/theorems/corollaries (A, I, W,
B, R, L, P, M, R′, P′), 51 further concepts (by type over all 65: technique 18,
mathematical-object 15, algorithm 11, theorem 10, data-structure 3, problem 3, notation 2,
machine 2, puzzle 1). 119 typed relations, every target an existing record (two pre-existing
records are targets and were not edited: de-bruijn-cycle, rookwise-connectivity); 127 facets
(MSC2020 93, ACM CCS 22, OEIS 12), all `provisional` (code and label observed in the pinned
authority, match strength a judgement).

### Accuracy check (frozen rule: >= 20 seeded assertions)

`tools/accuracy_check.py` re-reads recorded locators in the independent `pdftotext -layout`
text of the repaired copy. Seed 20261204, 25 of a population of 482 (217 exercise heads with
rating, 215 answer pages, 14 named items, 36 equation locators cited by concept records):
**25/25 agree**. Whole population (seed 1, all 482): 471 agree automatically; the 11 others are
checker artifacts, each confirmed by hand on the stated page: the seven answer-region
algorithms (K, M, Q, S, C, I, N) are untitled, and their step labels "K1. [" etc. are on the
recorded first pages; equations (4), (76), (156) share their layout line with margin index
notes; answer 171 is printed without a space after its number on p.99. Net: 482/482.

### Attempt 4 (2026-12-04 ~13:20-13:50Z): align with the integrated schema; Wikidata; MSC extract

While this branch was open, master integrated three sibling concept layers and an optional
`content` array in the concept schema (inventory/README.md: kind, text, at, standing, evidence
per statement). The records were restructured to it: each paragraph of a condensation became
one content statement (`tools/split_content.py`: kind from its lead word, 26 hand overrides;
`at` = the first page it cites, else the page of the first equation it cites via the
equation-page index, else the record's first page; evidence lists every page cited), and each
record got a hand-written one- or two-sentence `summary` (`tools/summaries.py`). Result: 159
content statements (definition 45, method 43, theorem 17, formula 16, contract 11, example 7,
proof 7, limitation 4, history 3, cost 3, construction 1, invariant 1, assumption 1). The
record-level `standing` key used in attempt 3 was dropped to match the schema.

Wikidata: the search API and Special:ItemByTitle still answered 429. A single Wikidata Query
Service (SPARQL) request asking which items 42 exact English Wikipedia titles are about answered
200 with 38 bindings (response kept as data/wikidata-enwiki-titles-2026-12-04.json, sha256
4551219fcd147981e51e72ad48a6c50328d2fffa2447447d5804408915db6161, CC0); Gosper's hack, Beneš
network, Pentagrid and Branch predication are not article titles. 40 Wikidata and 40 Wikipedia
facets for 30 concepts (`tools/wikidata_facets.py`); the writer refuses a title absent from the
pinned response. exactMatch only where the article's subject is the concept itself (Hamming
weight, Endianness, SWAR, Nim, Mex, Reachability, Lowest common ancestor, Range minimum query,
NegaFibonacci coding).

MSC extract: inventory/vocabularies/msc2020/codes.tsv listed 17 codes while the records on
master already used more (sibling layers had not regenerated it). Lease re-acquired (session
cc3f445970c3) to add codes.tsv and its README to the owned paths; `tools/msc_codes.py`
regenerated it from all concept records: 74 codes, all present in the pinned MSC_2020.csv; rerun after rebasing onto #20 (dancing links): 81 codes.

Re-checks after the restructure: writer checks pass; `accuracy_check.py` seed 20261204, 25/25.
Totals: 65 records, 159 content statements, 119 relations, 207 facets (MSC2020 93, Wikidata 40,
Wikipedia 40, ACM CCS 22, OEIS 12), all facets `provisional`.
