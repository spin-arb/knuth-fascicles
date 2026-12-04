# Investigation log: fascicle-inventory--initial-research-surface

Append-only. Session 2840007ec5bf, lease acquired 2026-12-04 ~02:58Z, checkpoint branch
`inventory/initial-research-surface`.

## Frozen before reading (2026-12-04)

**Range.** (a) Pre-Fascicle 8a (Section 7.2.2.4, zeroth printing revision -48, 08 May 2026) and
Pre-Fascicle 9b (Section 7.2.2.8): every section heading, named algorithm, figure, table,
exercise (number, printed page, rating, answer page) and cross-reference to other sections.
(b) Volumes 1-3 "Index to Algorithms and Theorems" sheets: every entry, by section and page.
(c) Knuth's programs page: every CWEB program that names a TAOCP algorithm, section or
exercise. (d) The fourteen vendored errata TeX files: entry heads only (kind, work, page,
location, date) and every TAOCP reference in the entry bodies, as a reference graph.

**Sources allowed.** Only rows of `sources/registry.tsv`, fetched into `sources/cache/` and
digest-checked (all eight matched their pins on 2026-12-04: fasc8a.ps.gz, fasc9b.ps.gz,
fasc1.ps.gz, 1-appc.ps.gz, 2-appc.ps.gz, 3-appc.ps.gz, taocp.html, programs.html), plus the
vendored errata. PostScript converted locally with Ghostscript 10 (ps -> pdf) and Poppler
pdftotext (`-layout` and `-raw`); the conversion is a reading aid, not a source, and every
derived fact cites the pinned original by work and printed page.

**Completeness rule.** Every exercise the text shows is listed with its printed page and rating
or `unknown`; every "Algorithm L (...)" header is listed with its page; every index-sheet entry
is parsed or listed as unparsed; nothing is inferred beyond what the text prints (titles of
Volume 1-3 sections are `unknown` unless printed in a pinned source). Every assertion carries
standing and evidence. Copyright: records hold locators, Knuth's names and our own few-word
descriptions; no exercise, answer or text is transcribed.

**Accuracy check before integration.** Re-read at least 20 randomly chosen extracted assertions
(seeded random sample, seed recorded) against the PDF rendering of the pinned source and record
agreement and any corrections below.

**Budget.** One working session (about 6 hours wall clock), no paid services, network only for
the pinned sources. Stop on exhaustion with a precise continuation.

## Attempts

