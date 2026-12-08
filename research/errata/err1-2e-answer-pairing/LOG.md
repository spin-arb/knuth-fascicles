# errata-resolution--err1-2e-answer-pairing: log

Append-only. Times UTC, 8 December 2026. Swarm run 20261208T101512Z-22fd87. Draws on
research/errata/err1-2e-resolution (#186) and research/errata/err2-2e-answer-pairing (#184), at
3aa6db6ada.

## 10:20Z pagination search (budget 30 minutes, used about 15)

err1-2e-resolution placed 280 of 507 rows only at work level because no free pagination of
Volume 1's 2nd edition (1973) was known (the archival decision searched GVK only). Its handoff names
other catalogues. Searched:
- K10plus SRU (GBV and SWB union): 99 records for "fundamental algorithms" by Knuth; 2nd-edition
  records carry only the Bowker contents list `gbv.de/dms/bowker/toc/9780201038095.pdf`, which has
  section titles without page numbers (read: 2 pages, no numbers). Ilmenau TOC URLs for six
  2nd-edition PPNs: 404.
- DNB SRU: 5 records, none 2nd edition. BVB SRU: connection reset (not pursued).
- **HeBIS SRU** (Hessian union catalogue): 32 records; four 2nd-edition (1973) records carry
  catalogue-enrichment contents scans at `scans.hebis.de` (HeBIS PPNs 009840419, 130023671 "2. ed.,
  3. pr.", 111464471 "World student series", 198162766 "world student series ed., 2. print."), each
  a 3-page 300 dpi scan (title page, contents pp.xx-xxi) with an OCR text layer.

(The scans host omits its intermediate certificate; it was fetched from the issuer's AIA URL,
`secure.globalsign.com/cacert/gsgccr46alphasslca2025.crt`, and added to a local bundle with the
system and proxy CAs. Verification was not disabled.)

The four scans' OCR layers give the same (section, start page) pairs wherever each parses a line:
0 conflicts over 54 numbered entries (one scan misses 7, one 3, one 1 by OCR layout only). The
first (PPN 009840419, TH Darmstadt copy) is pinned as registry row `v1e2-contents-scan`; both
contents pages were rendered and every start page checked by eye against the image. Facts recorded
in `data/contents-v1e2.tsv`: section numbers, our short titles and start pages only.

Fit with the list, before the rule (heads only): err1-2e's answer zone starts at p.465 = the
contents' Answers to Exercises; its index zone at p.608-637 lies after Appendix A (p.607); the
2.3.4.2 heading change is keyed to p.371 = the contents' start of 2.3.4.2. Answer bodies had not
been read beyond the first four rows of p465-606.tsv, seen when listing the file.

## 10:35Z frozen rule (before any further answer-page body is read and before any row is changed)

**Question.** (a) Place err1-2e's text-page rows (pp.1-463) by section using the 2nd-edition
contents. (b) Place the answer-page rows (pp.465-606, 211 in `v1e2:answers`) in the sections whose
exercises they answer, by the method of err2-2e-answer-pairing.

**Sources.** `err1-2e.ps.gz` (registry, SHA-256 fdcdb6d6...05de26, re-fetched 10:18Z into the
gitignored `sources/cache/`, digest equal), rendered `gs -sDEVICE=pdfwrite`, `pdftotext -layout`.
`v1e2-contents-scan` (new registry row; SHA-256 c336b3fa...30c7d0) and the three corroborating
HeBIS scans (digests in findings).

**Assumption, tested.** Pagination is fixed across printings of the 2nd edition. T0: every err1-2e
row already observed in a named section (the 7 anchors of err1-2e-resolution and its 1.2.11.2
sandwich row) has a page in that section's span (text) or in the Answers (answers). A failure
stops part (a) and is the finding.

**(a) Text rows**, pp.1-463, rows whose unit is `v1e2` or `v1e2:2.3`: the contents-span rules of
research/errata/v1-v3-contents-units (LOG 02:45Z) with units `v1e2:<section>`. Spans: a listed
entry runs from its start page to the page before the next listed entry (a section with
subsections owns only its introduction); entries sharing a start page are not shared, the deepest
wins.
- R1: the page lies inside one span and is not a shared start page: that section, observed.
- R2: the page is the start page of E and the previous entry P starts earlier (shared page). If
  the head or body names an exercise or answer, P, observed (exercises close a section); if it names
  E's heading, epigraph, title or opening lines, E, observed. Otherwise the row is unchanged.
- Rows already in a named section are unchanged. Front matter, appendices and index unchanged
  (appendix and index rows may move from `v1e2` to `v1e2:appendix-a`, `v1e2:appendix-b` or
  `v1e2:index` by the spans, observed).
- Items: a page item stays; where the head names exercise N, the item becomes `v1e2:<S>:ex-N`.

**(b) Answers**: the frozen rule of err2-2e-answer-pairing (LOG 08:15Z with its 09:20Z amendments)
with work `v1e2`:
- A1 pair: an answer-page row naming answer N and an err1-2e text row placed in (a) or before in
  section S, observed, naming exercise N (new exercise N, a change to exercise N), whose changes
  match in topic or date, judged by reading both. Recorded in `data/pairs.tsv` with the reason.
- A2: an answer row that names its section (the 5 A3 anchors of err1-2e-resolution).
- T1: anchors monotone in contents order as page increases; violators dropped with a reason.
- Rule S (strict): a row on page p is placed in S, observed, when anchors of S lie at pages a < p < b
  and no anchor of another section lies on [a, b]; an anchor row itself is placed observed.
- Rule P (provisional): a row not placed by S on a page whose candidate sections (from the latest
  section anchored strictly before p to the earliest anchored strictly after p, in contents order)
  include exactly one whose subject matches the row's body (a named algorithm, method or topic of
  that section): that section, provisional, with its reason in `data/provisional.tsv`.
- Otherwise the row stays in `v1e2:answers`, observed, unchanged. Items: `v1e2:<S>:ans-N` when the
  head or body names the number, else the page item unchanged.

`incorporated` and every other field unchanged in both parts.

**Checks, frozen.** (1) an independent checker re-derives every (a) placement from the contents
table and every rule-S placement from `data/anchors.tsv`, and confirms the changed rows equal
`data/changes.tsv`, with no other row or field changed; (2) T0 and T1 pass; (3) a seeded re-read
(seed 20261208) of 10 pairs and 10 shared-page decisions agrees in at least 9 of 10 each;
(4) the validator and `frontier.py check` pass; (5) err1-2e-resolution's `tools/check.py` is run
and any disagreement explained by this rule.

**Budget.** This session (lease to 15:21Z). No paid or non-free source.

## 10:55Z amendments while implementing (a), before any row is changed

- **R1 spans** (`tools/spans.py`): 212 text rows at `v1e2` or `v1e2:2.3` lie on pages inside one
  span; 57 lie on shared start pages. T0 for the text: the two named text anchors lie on shared
  pages and on the side they name (row 216, the epigraph before 2.3.2 on p.332; row 224, the 2.3.4.2
  heading on p.371). Pass.
- **R2P (added).** Of the 57 shared-page rows, 34 name an exercise (R2: the earlier section,
  observed). The bodies of the other 23 were read: a row whose subject matches exactly one of the
  two candidates (history and bibliography, logarithms, complex numbers, Fibonacci's book, the
  O-notation's date, MIX and its replacement, interpreters, input/output devices, the storage pool)
  goes there, **provisional**, its reason in `data/shared.tsv`. A bare misprint or one-word change
  stays unchanged (rows 57, 125, 166, 248, 249).
- **Items.** err1-2e-resolution's annotations (`data/annotations.psv`) already read each head and
  body for an item (`ex-N`, `eq-N`, `alg-X`, `prog-X`, `table-N`, `fig-N`) and kept the page item
  only because the section was unknown. A row placed observed in (a) takes that item as
  `v1e2:<S>:<item>`; a provisional or unchanged row keeps its page item.
- **Counts corrected** (the R2P paragraph above was written before the placer ran): of the 57
  shared-page rows, 31 name an exercise (R2) and 26 were read: 21 placed by R2P, 5 unchanged.
- **Back matter.** Appendix units are written `v1e2:app-a` (Index to Notations, pp.607-612) and
  `v1e2:app-b` (Tables, pp.613-616) as in the other volumes' rows, with the 2nd edition's own
  lettering; the Index and Glossary runs from p.617 to p.634, the book's last page (extent
  "XXI, 634 S." in all four HeBIS records). Row 510 (p.636, the endpaper tables) stays at work level.

## 11:30Z part (a) applied; pairs

`tools/place_text.py --apply`: 275 rows changed (`data/changes-text.tsv`): 212 R1 observed,
31 R2 (shared page, exercise named) observed, 21 R2P provisional, 11 back matter observed.

`tools/pairs.py` lists 59 same-date candidate pairs (answer N, exercise N of a text row placed
observed). Read: 58 kept; one rejected: answer 12 on p.534 (row 404, 1995-03-28) is about
asymptotic coefficients of a product, while the same-day 1.2.11.1 exercise 12 (row 124) is Logan's
series, already paired with its own answer on p.498 (row 357). `--topic` lists 414 same-number
pairs of other dates; restricted to sections lying between the neighbouring same-date anchors in
contents order, 47 remain; read, 7 are kept as A1 by topic (reasons in `data/pairs.tsv`); the rest
share only a number (e.g. answer 22 on p.562, Morris's traversal, is not 2.3's exercise 22).
`data/pairs.tsv`: 65 A1 pairs.

## 12:05Z part (b) applied; checks

`tools/place.py --apply`: 65 anchors (60 A1 rows, as 5 answer rows pair twice or are also A2;
5 A2) in 25 sections, T1 0 violations. 135 answer rows changed (`data/changes-answers.tsv`):
60 anchors not already placed, 22 by strict rule S (observed), 53 by rule P (provisional,
reasons in `data/provisional.tsv`, each inside its page's candidate sections). 76 rows stay in
`v1e2:answers`: mostly one-line fixes (a digit, a program line, a misprint) on pages whose
candidates span several sections, chiefly the MIX answers pp.502-529 where no exercise change of
1.3 or 1.4 pairs with its answer.

Checks: (1) `tools/check.py origin/master`, independent code reading base rows by `git show`:
410 changed rows (336 observed, 74 provisional) re-derived, equal to the two changes tables, no
other field changed, T0 and T1 pass; 0 problems. (2) Re-read, seed 20261208, pairs 352/116,
307/44, 392/162, 459/227, 427/200, 355/118, 350/114, 313/56, 408/182, 364/139 against the rendered
list: 10 of 10 agree in number and topic; shared-page decisions 89, 209, 174, 247, 256, 228, 244,
221, 101, 207: 10 of 10 agree (exercises closing the earlier section; history notes in the history
sections; the heap paragraph before 2.5's subsection A). (4) err1-2e-resolution's checker reports
473 problems, all from its frozen anchors-only rule: 399 rows now in a section its LCA rule
cannot reach, and 74 provisional rows (it expects every row observed). Explained, not a defect.
