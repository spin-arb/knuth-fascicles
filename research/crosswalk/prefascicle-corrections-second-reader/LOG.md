# classification-crosswalk--prefascicle-corrections-second-reader: log

Append-only. Times UTC.

## 2026-12-08 02:27 range, rule and budget (fixed at claim time; written down 02:50, before any record was edited)

**Range.** Every provisional facet on a concept record defined in a pre-fascicle at master
`2c55a1058f` whose evidence already carries a second reading: 36 facets on 26 records. These are
the placements an earlier second reader corrected, added, disputed without a replacement, or agreed
without checking a section anchor, so each rests on one reader. Census by `tomllib` over
`inventory/concepts/`; no pre-fascicle facet without a second reading remained. Provisional
relations, content statements and observed facets are outside the range. No live hold owned any of
these records.

**Sources.** The 14 drafts `fasc{0a,0b,0c,1a,1b,2a,2b,3b,5b,5c,6a,8a,9b,12a}.ps.gz` from their
registry URLs, each digest equal to its registry pin; rendered with ghostscript and pdftotext as a
reading aid, not committed. `MSC_2020.csv` (pin f7c88935…) and the ACM CCS 2012 SKOS file (pin
49f79117…), fetched afresh. Wikidata: one Special:EntityData call per item in range (8), saved
trimmed. Wikipedia: raw wikitext (`action=raw`) of the articles in range and of the redirects that
bear on them; the parse and REST APIs were rate-limited for this client, so revision ids come from
REST where it answered and the raw text's digest is recorded throughout. Only headings, anchors and
redirect lines are saved, no article prose.

**Rule.** As in research/crosswalk/pf5b-pf9c-facets-second-reader, with a third outcome:
- `observed` only if (a) this reader finds the code, label, sitelink or section anchor in the
  pinned file or this reading's saved answer, (b) a cited draft page says what the placement
  assumes, and (c) this reader agrees with the current match. Evidence is appended to, never
  replaced, so the earlier correction and its reason stay visible.
- A disagreement corrects the match, or the code to one this reader found, and stays
  `provisional` (one reader for that correction).
- Where an earlier reader disputed a placement without proposing a replacement and this reader
  also cannot confirm it, the facet stays `provisional` with this reading appended (`unconfirmed`).
- No new facets; candidates are listed in README.md.

**Budget.** This session, at most two hours of reading; one Special:EntityData call per item; raw
wikitext reads spaced out against rate limits.

## 2026-12-08 02:55 reading and writing

- All 14 draft digests, the MSC2020 digest and the CCS digest equal their pins. ghostscript was
  installed in the container.
- 8 Special:EntityData answers saved (`data/wikidata-items.json`); 9 article texts and 6 redirect
  pages read (`data/wikipedia-structure.tsv`, `data/wikipedia-redirects.tsv`). The S-box and
  Hamiltonian path revision ids were not obtained (HTTP 429); their raw-text digests are recorded.
- Verdicts (`data/facet-verdicts.tsv`): 26 agree, 7 disagree, 3 unconfirmed. `en:Hamiltonian cycle`
  turned out to be a redirect page; that facet was moved to `en:Hamiltonian_path` and a first run
  of `tools/apply.py`, which stopped on it, was discarded with `git checkout -- inventory/` before
  the clean run. A second run stopped on the broken monotonic anchor (expected, the old code of a
  correction) and was likewise discarded; the tool now checks a corrected facet's old code without
  requiring it to resolve.
- `tools/apply.py`: 26 observed, 7 corrected and kept provisional, 3 left provisional; every edit
  re-parsed and compared field by field. `data/check-a.tsv` lists what each authority reads.
- `tools/probe.py` after writing: 31/31 phrases found on their cited pages (`data/probe.txt`).
- software/validate/validate.py: 0 problems, 10 accepted by the baseline.
