# errata-resolution--archival-edition-changes: log

Append-only. Times UTC, 8 December 2026. Run 20261208T063331Z-24ff31.

## 06:35Z frozen rule (before any entry body was read beyond page 4 of err3-1e)

**Question.** Are the archival files `err1-2e.ps.gz`, `err2-2e.ps.gz` and `err3-1e.ps.gz`
(sources/registry.tsv rows 2, 13, 20) errata to a printed edition, and so in scope for row sets
under the errata-resolution programme, or a description of the next edition? Decide from each
file's own text; record the decision and what it implies for rows.

Read so far, to find the question's terms: each file's introduction (pdf pages 1-2) and, for
err3-1e, the first four pages of entries.

**Decision rule.** A file is *errata to edition E* when all three hold:
- D1: its own text says it applies to printed copies of edition E;
- D2: its entry heads are keyed to pages of E, tested against an independent source of the
  pagination of E and of the next edition E' where one is freely available (D2a), and otherwise
  by an internal test that would fail if the keys were E' pages: entries naming an answer must lie
  past every entry naming a text exercise, and answer-keyed pages must disagree with where E'
  places its Answers (D2b);
- D3: its entries are dated, marked changes of the programme's kinds (bug, amendment, plan) to
  that printed text.
It is a *description of the next edition* if instead its text says it previews E' or keys entries
to E' pages. Mixed evidence is recorded as such, not forced.

Plans are kept either way as `kind = plan` (the schema's existing kind for Knuth's intentions).

**Measurements, frozen with the rule.** Heads extracted with the all1-prepre extractor
(`research/errata/all1-prepre-resolution/tools/heads.py`, unchanged) on Ghostscript renderings of
the digest-checked files; kind from the list's own typography (x-mark = bug, dotted leader = plan,
otherwise amendment). The three worked examples on page 666 are not entries. Head counts are
re-derived independently by counting `Page ` / `xPage ` line starts in a `pdftotext -layout`
dump; the two counts must agree or the difference is explained.

**Budget.** This session; at most 30 minutes searching for free pagination sources of the three
earlier editions.

## 06:40Z measurements (tools/decide.py; output frozen in data/decide.out)

All seven Volume 2-3 earlier lists fetched into `sources/cache/` and digest-checked: every SHA-256
matches its registry row. Rendered with `gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite` (err1-2e 80
pages, err2-2e 142, err3-1e 109; as the registry's %%Pages) and dumped with `pdftotext -layout`.

Head counts. Extractor: 510 / 728 / 708 heads. The frozen independent count (layout lines starting
`Page`/`xPage`) gave 503 / 716 / 697: lower, because poppler interleaves formula glyphs into some
head lines or splits the date onto another line. Every extractor-only (page, date) pair was
accounted for: 5 / 8 / 8 are head lines that poppler printed without their date, the rest are
heads with glyphs or spaces interleaved before `Page` (spot-read: err1-2e p.42, pp.488 x2, p.587;
err2-2e p.54, p.78). A second independent count, layout lines ending in a date (dates occur only in
heads), gives 510 / 727 / 707; the two differences are the err2-2e p.258 head (date on its own
line) and the err3-1e p.243 head (date followed by a word). Counts confirmed: 507 / 725 / 705
entries after the three worked examples. Correction before any conclusion: the first run dropped
every page-666 head as a worked example, but err2-2e has a real entry on its p.666 (Appendix B);
the filter is now the first three ordinals.

D1 (introductions, pdf p.1-2, read in full): err1-2e is a transcript of Knuth's notes in his copy
of Volume 1, 2nd ed., 1975-1996, and says the third edition (1997) made thousands of changes beyond
those listed; err2-2e applies to all copies of Volume 2, 2nd ed., printed since January 1981 (16
years of notes); err3-1e applies to all copies of Volume 3, 1st ed., printed since March 1975 (22
years). All three use the same bug / amendment / plan conventions and say a bug's date is the date
the finder's fee was earned. D1 holds for all three.

D2a (err2-2e only). A free contents scan of Volume 2, 2nd ed. exists (GBV catalogue enrichment,
TU Ilmenau record 030660297, catalogued 1981; pinned as registry row `v2e2-contents-scan`; start
pages read from the OCR layer and checked on the page images, one OCR misread `4Л/` = 4.1). All 200
answer-keyed heads lie in its Answers (pp.516-658), all 125 text-exercise-keyed heads before it;
32 of the 200 answer heads lie before the 3rd edition's Answers (p.538), so the keys are not
3rd-edition pages. D2a holds.

D2b. err3-1e: no text-exercise head follows the first answer head, and 20 of 216 answer heads lie
before the 2nd edition's Answers (p.584). err1-2e: two text-exercise-keyed heads follow the first
answer head (p.500 "replacement for exercise 5", p.573 "exercise 18 line 5"); both were read: the
p.500 body is an answer's text and p.573 is an answer correction worded by exercise, so both are
answer-zone entries and the internal test holds. Against the 3rd edition only 1 of 161 answer
heads precedes its Answers (the first err1-2e answer head is on p.465; 3e Answers begin at p.466), a weak test; two named
answers decide it: the better answer to exercise 1.1-3 on p.465 (3e p.465 is text) and to
exercise 1.2.2-3 on p.468 (3e p.468 holds 1.2.1's answers; 1.2.2's begin on p.470, Appendix C
anchor in research/errata/all1-prepre-resolution/data/answer-anchors.tsv). D2b holds for both.

D3: every head is dated (one err3-1e head prints its date after a stray word), marked bug,
amendment (unmarked) or plan (dotted leader). D3 holds.

## 06:45Z decision

All three are **errata to a printed earlier edition**, in scope. They are also, by Knuth's account,
the change record behind the next edition, and their 54 plans (17 / 18 / 19) are next-edition
intentions; these keep `kind = plan` as in every other list. Not a description of the next
edition: no file keys anything to next-edition pages.

Search for free pagination of the earlier editions (budget 30 minutes, used about 10): the GVK
union catalogue (SRU, title "art of computer programming" / volume titles and author Knuth, 201 +
46 + 52 + 43 records) has catalogue-enrichment contents scans for one pre-1997 record only, Volume
2, 2nd ed. (1981). None for Volume 1, 2nd ed. (1968-1981 records) or Volume 3, 1st ed. (1973-1978
records).
