# classification-crosswalk--pf12a-pf14a-facets-second-reader: log

Append-only. Times UTC.

## 2026-12-08 00:50 frozen before reading

**Range.** The 19 concept records whose `defined_in` is in pre-fascicle 12a (Sections 7.4-7.4.1.2,
components and traversal) or 14a (Sections 7.5-7.5.1, bipartite matching) at master `3e8e4702e8`:
algorithm-7-4-1-2d, -2q, -2t, -2w, algorithm-7-5-1h, augmenting-path, bipartite-matching,
connected-component, corollary-7-4-1-2s, corollary-7-5-1k, depth-first-search, graph-search,
lemma-7-4-1-2s, lemma-7-4-1-2w, strong-component, theorem-7-4-1-2d, theorem-7-4-1-2t,
theorem-7-5-1h, weak-component. Their 37 `provisional` facets (33 MSC2020, 1 ACM CCS 2012,
3 Wikidata; none read against the drafts by a second participant) and their 2 provisional
relations. The 26 facets already `observed` are outside the range. Observed relations are
re-checked only for their page locators where a facet reading passes the same page. Content
statements, unit records and exercise tables are outside this claim. Pre-fascicle 2b was
considered first and dropped: its 14 records are all in open PR #112 (printed-facets second
reader, via Fascicle 2).

**Sources.** `fasc12a.ps.gz` and `fasc14a.ps.gz` from their registry URLs (digests must equal the
registry pins 95e0d43e… and 02a85abb…), rendered with ghostscript and pdftotext as a reading aid,
not committed. In the rendering, printed page n of pf12a is form-feed page n+3, and of pf14a n+4
(roman pages precede). MSC2020 `MSC_2020.csv` (pin f7c88935…) and ACM CCS 2012 SKOS
(`acm_ccs2012-1626988337597.xml`, pin 49f79117…), freshly fetched and digest-checked. Wikidata
only through the answer already saved in
research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json; no fresh call.

**Rule.** (The rule of research/crosswalk/pf7a-facets-second-reader and pf8a-second-reader,
applied to this range.)
- A facet goes from `provisional` to `observed` only if (a) its code and label or path is found
  by this reader in the pinned authority file or saved authority answer, (b) a page of the draft
  that this reader cites says what the placement assumes about the concept, and (c) this reader
  agrees with the match strength after reading the page. The evidence string then names the
  checked file and page and keeps the words "match strength is a classification judgement".
- A disagreement corrects the match or code and leaves the facet `provisional`.
- A relation goes from `provisional` to `observed` only if the located page states it in the
  meaning inventory/README.md gives it; otherwise it stays `provisional` with the reason recorded.
- New facets are not written in this run.
- Nothing is guessed; what cannot be checked stays as it is and is listed.

**Budget.** This session, at most about two hours of reading; no fresh Wikidata call.

## 2026-12-08 01:40 reading and verdicts

- Fetched `fasc12a.ps.gz`, `fasc14a.ps.gz`, `MSC_2020.csv` and the CCS SKOS file; all four digests
  equal their pins (95e0d43e…, 02a85abb…, f7c88935…, 49f79117…). The drafts are dated
  23 September 2026 (pf12a) and 18 September 2026 (pf14a) on every page.
- Check (a), `tools/check.py`: 36/37 codes found with the labels quoted (`data/check-a.tsv`); the
  3 Wikidata items in the saved entity answer. The one miss is Algorithm 7.4.1.2T's ACM CCS facet:
  its code `10010917` is the bare form of Wikidata P2179, while the SKOS file's identifiers are the
  dotted paths every other CCS facet in the inventory uses. The file has the concept as
  `10002950.10003624.10003633.10010917` (Mathematics of computing → Discrete mathematics → Graph
  theory → Graph algorithms). The record's evidence had said the file was unreachable on
  2026-12-04.
- Check (b), reading pf12a pp.1-16 and answer 60 (p.34), pf14a pp.0-7: every placement's basis is
  on the page cited in `data/facet-verdicts.tsv`. Check (c): this reader agrees with all 37 match
  strengths. Judgement notes: Algorithm H's relatedMatch to Dinic's algorithm rests on pf14a p.7
  (Dinitz's shortest-augmenting-path flow method, as improved by Even and Itai, is essentially
  Algorithm H for bipartite matching); weak-component's MSC 05C40 holds for Knuth's own sense
  (chains of mutually reachable or mutually unreachable vertices, p.11), which the record already
  distinguishes from undirected components.
- Correction: the CCS code is rewritten to the file's identifier and the facet stays `provisional`
  (one reader since the correction), as the rule requires.
- Relations (`data/relation-verdicts.tsv`): all 39 observed relations re-read on their located
  pages and agree. Of the 2 provisional ones, theorem-7-4-1-2t `requires` lemma-7-4-1-2s becomes
  `observed`: the proof of Theorem T (answer 60, p.34) opens "According to Lemma S" and rests on
  it. strong-component `generalises` connected-component stays provisional: p.3 makes an undirected
  graph a digraph with two opposite arcs and p.6 defines strong components, so the identity
  follows, but no page states it.
- `tools/apply.py`: 36 facets observed, 1 code corrected, 1 relation observed, 1 kept with reason.
  Validator: 0 problems, 12 accepted by the baseline. `frontier.py check`: 0 errors, 0 warnings.
- No other record in the inventory carries a bare-leaf CCS code (grep of inventory/concepts/).

## 2026-12-08 01:50 re-check after writing

`tools/probe.py` (`data/probe.txt`): all 37 touched facets re-found in the records with the
expected standing and match and their codes re-found in the authority files (37/37); 24/24 phrases
found on their stated pages of the rendered drafts. Two first-draft phrases failed only on a line
break inside a sentence and an equation-number glyph; they were replaced by phrases from the same
sentences before the final run.
