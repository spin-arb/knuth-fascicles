# classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader: log

Append-only. Times UTC.

## 2026-12-08 05:55 frozen before reading

Claim acquired 05:50Z by claude-code (swarm run 20261208T054729Z-feda89; custody deadline 07:47Z),
session lease to 07:50Z. Draws on research/crosswalk/wikidata-oeis-7-1-boolean at d2f746dcf2 (#161).

**Range.** The 165 provisional facets that classification-crosswalk--wikidata-oeis-7-1-boolean
(#161) placed on 70 Section 7.1 concept records (data/concepts.txt): 80 Wikidata facets, 80 enwiki
sitelink facets mirroring them, 5 OEIS facets. One reader; author's own check re-fetched 17. Other
facets on these records (MSC2020, CCS, earlier Wikidata/Wikipedia/OEIS) are outside this claim.

**Sources.** `fasc0b.ps.gz`, `fasc0c.ps.gz`, `fasc1a.ps.gz`, `fasc1b.ps.gz` from their registry URLs
(digests must equal the registry pins f704c4ba…, 413e1f3b…, 9c86bfde…, f48aa27b…), rendered with
ghostscript and pdftotext as a reading aid, not committed. Wikidata: this reader's own fetch by a
route different from the first reader's Special:EntityData (the wbgetentities API, labels,
descriptions, aliases, enwiki sitelinks, P31/P279), saved in data/. OEIS: this reader's own JSON
fetch of each A-number, terms compared by this reader's own script, not tools/oeis_compare.py.

**Rule.** (The rule of research/crosswalk/mpr-facets-second-reader, applied to Wikidata, Wikipedia
and OEIS.)
- A Wikidata facet goes from `provisional` to `observed` only if (a) this reader's own fetch returns
  the QID with a label and description naming the subject the placement assumes, (b) the record (and,
  where its basis is a claim about the text, a draft page this reader cites) says what the placement
  assumes about the concept, and (c) this reader agrees with the match strength under the first
  reader's frozen strength rule (exact/close only where the item is the concept; broad only to a
  named superclass; related only where the record names the item's subject).
- A Wikipedia facet goes to `observed` only if its title equals the enwiki sitelink of that item in
  this reader's answer and its Wikidata facet goes to `observed`.
- An OEIS facet goes to `observed` only if this reader's fetch has the same A-number, name and terms
  matching the record's stated values (with the stated shift), and the reader agrees with the match.
- The evidence string keeps the first reader's evidence in front, then names the checked answer and
  page, and keeps the words "match strength is a classification judgement".
- A disagreement corrects the match or code and leaves the facet `provisional`; a facet whose basis
  cannot be confirmed stays `provisional` with a note. No new QIDs are placed in this claim.
- Nothing guessed; what cannot be checked stays as it is and is listed.
- Before integration, every written facet is re-checked by script against this reader's answers.

**Budget.** About 80 minutes of reading (finish by 07:35Z); one wbgetentities batch (≤ 50 ids per
request, so ≤ 2 requests) plus ≤ 5 OEIS requests; four draft downloads.

## 2026-12-08 06:00 reading and verdicts

- Fetched the four drafts; all four digests equal their registry pins. Rendered as frozen; the
  rendering drops the letter c and the ligatures fi/fl/ff, so tools/probe.py folds text and
  patterns alike. Printed page n is form-feed page n+3 (0b), n+5 (0c), n+4 (1a), n+7 (1b).
- Wikidata: the wbgetentities API refused twice with HTTP 429 (rate limit, as recorded by earlier
  investigations); deviation from the frozen route: one Query Service request instead
  (`data/wikidata-items.rq`, answer `data/wikidata-items-2026-12-08.json`), still a route
  different from the first reader's Special:EntityData. 42/42 QIDs resolve with an English label;
  every Wikipedia facet's title equals the enwiki sitelink of its paired item.
- OEIS: five JSON fetches (`data/oeis/`); terms compared by `tools/check.py` and, independently,
  against pf0b p.33 Tables 3-5 as printed (probes in `data/probe.txt`): Horn row of Table 3 =
  A102897(0..6); Horn row of Table 4 = A193675(0..6); 'both' (monotone self-dual) row of Table 3 =
  A001206(0..6); self-dual row of Table 3, n = 1..6, = A001146(0..5); threshold row of Table 5 =
  A001529(0..6).
- Check (a), `tools/check.py`: 165/165 (`data/check-a.tsv`). Page probes: 91/91.
- Checks (b) and (c) (`tools/verdicts.py`, `data/facet-verdicts.tsv`): 149 agree; 12 corrected
  (6 facet pairs); 4 held (2 pairs).
  - Corrected relatedMatch -> broadMatch: median-graph -> partial cube Q7140363 (pf0b ex. 76 p.44
    and answer 80(b) p.65: C2m is a partial cube with no medians); truth-table-bead -> truth table
    Q219079 (a bead is a truth table that is not a square, pf1b p.2).
  - Corrected relatedMatch -> narrowMatch: boolean-normal-forms -> DNF Q903789, CNF Q846564,
    canonical normal form Q2719417, Blake canonical form Q16843005 (each a part of the record's
    subject; the first reader's own notes call the first two narrower).
  - Held: permutation-network (broadMatch) and bit-permutation-by-delta-swaps (relatedMatch) ->
    Clos network Q4418086: neither record nor pf1a names Clos; the basis is the enwiki redirect.
- Not a facet, recorded as a finding only: median-graph lists 'partial cube' among its aliases,
  but pf0b answer 80(b) p.65 shows a partial cube that is not a median graph.
- `tools/apply.py` wrote all 165 verdicts (re-parsed, compared field by field; first reader's
  evidence kept in front). Recheck after writing: 165/165 (`data/recheck-after-write.tsv`).
  software/validate: 0 problems (10 baseline accepted). frontier check: 0 errors, 0 warnings.
