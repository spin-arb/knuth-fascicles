# classification-crosswalk--pf1a-facets-second-reader: log

Append-only. Times UTC.

## 2026-12-08 00:55 frozen before reading

**Range.** The 66 concept records whose `defined_in` is pre-fascicle 1a (Section 7.1.3, bitwise
tricks and techniques) at master `346d0f6a7a` (list: `data/population.txt`). All 211 facets in them
(94 MSC2020, 23 ACM CCS, 41 Wikidata, 41 Wikipedia, 12 OEIS; every one `provisional`) and their 5
provisional relations. Observed relations, content statements, unit records and exercise tables are
outside this claim. Pre-fascicles 5c, 9b and 9c were the first choice but their records are held by
classification-crosswalk--wikidata-oeis-7-2-2-backtracking; pf0b, pf0c, pf12a and pf14a are held too.

**Sources.** `fasc1a.ps.gz` from its registry URL (digest must equal the registry pin 9c86bfde…),
rendered with ghostscript and pdftotext as a reading aid, not committed; printed page n is form-feed
page n+4. MSC2020 `MSC_2020.csv` (pin f7c88935…) and ACM CCS 2012 SKOS (pin 49f79117…), fetched
afresh and digest-checked. Wikidata: one `wbgetentities` request for the 36 distinct items. Wikipedia:
at most two `action=query` requests. OEIS: one JSON request per A-number (12), spaced.

**Rule.** Same as research/crosswalk/pf7a-facets-second-reader, with the mechanical checks of
research/crosswalk/printed-facets-second-reader:
- A facet goes from `provisional` to `observed` only if (a) its code, label, path, item or sitelink is
  found by this reader in the pinned file or a fetched authority answer (M1) with the label the record
  relies on (M2), (b) a draft page this reader cites says what the placement assumes about the
  concept, and (c) this reader agrees with the match strength. The evidence then names the checked
  file and page and keeps the words "match strength is a classification judgement".
- A disagreement leaves the facet `provisional` with the reason appended; a correction is made only
  where it is mechanical and unambiguous. Other disagreements are reported in `findings.tsv`.
- A relation goes from `provisional` to `observed` only if the located page states it in the
  meaning inventory/README.md gives it; otherwise it stays `provisional` with the reason recorded.
- Nothing is guessed; what cannot be checked stays as it is and is listed.

**Budget.** This session, about two hours of reading; the HTTP limits above.

## 2026-12-08 01:40 fetches, mechanical check, reading

- Draft, MSC2020 and CCS digests equal their pins. Wikidata `wbgetentities` answered for all 36
  items (`data/wd-0.json`); no item missing or redirected.
- Amendment before judgement: the Wikipedia API refused both requests ("too many requests") and the
  OEIS JSON API blocked the 12th entry (A006519) twice. Wikipedia titles were instead checked as the
  enwiki sitelinks in the `wbgetentities` answer (a sitelink without a redirect badge names an existing
  article; none carries one); A006519's name was read from the `oeis/oeisdata` repository's
  `seq/A006/A006519.seq` file. Digests of everything used are in `data/pins.sha256`.
- Mechanical (`tools/mechanical.py`, `data/mechanical.tsv`): M1 211/211; M2 171 pass, 40 Wikipedia
  `no-quote` (the first evidence named no item), each resolved to the record's own Wikidata item and
  now quoted. No label mismatch. After writing, `data/mechanical-final.tsv`: 211/211 pass both checks.
- Reading: the basis page for each record is in `data/basis.tsv`, with facet-specific notes in
  `tools/verdicts.py`; `data/facet-verdicts.tsv` has 209 agree and 2 disagree. A probe phrase per record
  on its basis page: 66/66 found (`data/probe.txt`). Several first-reader content locators sit one
  page early (Algorithm B is printed on p.22, Algorithm V on p.34, Algorithm T on p.46), but every
  record's cited range includes its page, so no locator was changed.
- Disagreements: both MSC codes on two-adic-integers are p-adic codes inside unrelated sections
  (11E95 under forms and linear algebraic groups, 11D88 under Diophantine equations); p.2 uses 2-adic
  integers only as infinite bit strings. Kept provisional with the reason; no replacement code added.
- Relations: nearest-common-ancestor `reduces-to` range-minimum-query is now observed (exercise 151
  p.64 and its answer p.95 give the encoding). Four stay provisional with reasons (see
  `data/relation-verdicts.tsv`).
- `tools/apply.py` wrote the verdicts and re-parsed every record, comparing all fields; inventory
  validator: 0 problems, 12 baseline accepted.
