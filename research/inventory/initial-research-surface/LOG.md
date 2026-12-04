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

### Attempt 1 (2026-12-04, ~03:00-04:30Z): extract, record, check

Method. `gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite` on each pinned PostScript, then Poppler
`pdftotext -bbox` (pre-fascicles: word coordinates; words at x >= 430 pt are Knuth's margin index
hints) and `-raw` (index sheets). Tools in `tools/`; rebuild with
`python3 -I tools/prefascicle.py fasc8a.pdf pf8a 7.2.2.4 > pf8a.json` (likewise pf9b),
`tools/appc_index.py v1 1-appc.raw.txt > v1-appc.tsv` (v2, v3),
`tools/errata_heads.py sources/knuth/errata data/errata-`,
`tools/programs_oracle.py sources/cache/programs.html > data/programs-oracle.tsv`,
`tools/build_records.py SCRATCH .`, then `../concept-seed/concepts_seed.py .`.

Failures and repairs (each a changed method, not a retry):
- Exercise heads: first pass found 153 of pf8a's exercises. Cause: Knuth's recommended-exercise
  triangle comes through his manfnt font as a lone "x" at x < 70 pt, grouped onto the head line.
  Stripping it (and recording `recommended`) recovered 215. The remaining absent numbers are
  absent from the raw text too (e.g. 12, 13, 304): the draft prints only some numbers.
- Index sheets: primes render as a trailing or next-line "0"; the folio filter first dropped the
  lone "0" lines (losing six primes in Volume 3). Fixed; 21 primed items recovered.
- Errata: 8 heads first failed to parse (date on a continuation line, one-digit month/day, a
  three-digit year). Fixed to 2232/2232. Century rule switched from the README's "before about 60"
  to Knuth's own `\date` macro (yy < 97); no non-example row changes. `\EX` (recommended) was
  first missed in new-exercise detection (made 4f2 p.75 look like a head/body mismatch); fixed.
- Programs page: unclosed and unopened `<dt>` elements paired HAMSAT's algorithm with
  DYNADIHAM; split on `<dt>` and `</dd>` instead. "October" was first read as an algorithm letter;
  fixed with a lowercase lookahead.
- Concept titles for 7.2.2.1/7.2.2.2 algorithms were first drafted from memory; replaced by the
  programs page's own descriptions, since the 4B text is not freely available.
- The "*Color coding" subsection (pf8a p.42) turned out to be a placeholder; its concept record
  says so instead of describing the technique.

Results. Units: pf8a 7.2.2.4 (6 printed algorithms + E+, 8 programs, 8 figures, 215 exercises),
pf9b 7.2.2.8 (Algorithm P, 5 figures, 70 exercises), Volumes 1-3: 80 sections, 484 indexed
items. Concepts (sibling investigation concept-seed, session ad8b1cd090a5): 48 records, 79
relations (60 observed, 19 provisional). Errata heads: 2232 (2176 errata + 56 page-0.666
examples). Programs: 276 files. Findings: 42 rows.

Accuracy check (frozen rule: >= 20 seeded random assertions against an independent path).
Seed 20261204: 14 exercise rows (page, rating, recommended mark, answer page) re-read through
`pdftotext -layout` page by page; 6 index entries through the `-layout` rendering of the sheets;
4 errata ids against the head lines of the vendored files. 24 of 24 agree. Visual check of
pf8a p.58 rendered at 80 dpi: triangles on 157, 158, 163 only and the ratings shown match the
sidecar. Preface cross-check: the research-level sets extracted from ratings (pf8a 161, 205,
210, 225; pf9b 40, 89) equal the prefaces' lists exactly.

Executability probe. `ctangle` (texlive-binaries) and Ubuntu's `sgb` package installed;
Knuth's programs/dlx1.w (sha256
a5ca5db64c2efe759bdb134ff257a883283f29178b98d526a3f36f06b1ffb697; dynaham.w
eac1766dbf2a4f57b62552930f561c54e00956e1ec3187e692bea897d7aa1b02, fetched 2026-12-04) tangle and
compile with `gcc -O2 -lgb`. Running them was declined by this session's permission policy and
was not attempted further.

Budget used: about 1.5 of the 6 hours stated. Stopping because the frozen range is complete;
what remains is other investigations' work (below).

Next levers (not owned by this investigation): v4* unit records from errata bodies + pre-fascicle
cross-references + publisher previews; reading out the questions in pf8a answers 281, 369, 370,
375; second reading of the 19 provisional relations; adopting or reshaping the exercise sidecar
schema (ontology-design); first reproduce-and-verify and open-questions investigations.
