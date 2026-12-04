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
