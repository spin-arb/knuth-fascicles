# classification-crosswalk--mcr-msc-second-reader: log

Append-only. Times UTC. Swarm run 20261208T071519Z-68abff, session 5484d0722007.

## 2026-12-08 07:35 frozen before reading

**Range.** The 87 MSC2020 facets that missing-concept-records (#176, master `e668a14d8a`) wrote on
its 55 new concept records (list in `data/concepts.txt`). Every facet is `provisional` with one
reader. These records carry no other facets. Content statements, relations, locators and unit
records are outside this investigation; a content error noticed while reading is listed, not fixed.

**Sources.** `MSC_2020.csv` from msc2020.org (pin f7c88935…) and the drafts the records cite:
fasc1a, fasc2b, fasc3a, fasc3b, fasc4a, fasc5c, fasc7a, fasc9b, each fetched from its
sources/registry.tsv URL and digest-checked against the row. Rendered locally (ghostscript
pdfwrite, then `research/inventory/v1f1-mmix-draft/tools/pagetext.py`) as a reading aid, not
committed; folios found with `research/inventory/missing-concept-records/tools/grep_pages.py`.

**Rule** (the MSC part of research/crosswalk/mpr-facets-second-reader's rule, with the convention
of inventory/vocabularies/msc2020/README.md that a concept is narrower than its MSC class):
- A facet goes from `provisional` to `observed` only if (a) its code and label are found by this
  reader in the pinned MSC_2020.csv, (b) a page of the draft that this reader cites says what the
  placement assumes about the concept, and (c) this reader agrees with the code and the match
  strength after reading that page.
- The evidence string then names the checked file and the page, and keeps the words "match
  strength is a classification judgement".
- A disagreement corrects the match or code and leaves the facet `provisional`; a facet whose basis
  is not on the pages stays `provisional` with a note.
- A new facet is written only from a code verified in the pinned file and is `provisional`.
- Nothing is guessed; what cannot be checked stays as it is and is listed.
- Before integration, all written facets are re-checked by script against the authority file.

**Budget.** About two and a half hours of reading inside the hold (until 11:25Z); no web lookups
beyond the pinned files.

## 2026-12-08 07:26 timestamp correction

- The heading above says 07:35; the rule was frozen and committed at 07:26 UTC (clock read after
  writing). Its content is unchanged.

## 2026-12-08 07:30 reading and verdicts

- Fetched `MSC_2020.csv` and fasc1a, 2b, 3a, 3b, 4a, 5c, 7a, 9b; all nine digests equal their pins.
  ghostscript was installed in the session to render the PostScript; page text is a reading aid.
- Check (a), `tools/check.py`: 87/87 codes found with the labels the records quote
  (`data/check-a.tsv`).
- Checks (b) and (c), reading the pages in `data/facet-verdicts.tsv`: 79 agree; 4 disagree; 4 held.
  - Disagree (match corrected, left provisional): binary-tree-traversal had 05C05 Trees as
    broadMatch and 68P05 Data structures as relatedMatch; the concept is a visiting order of a
    data structure (preorder of exercise 10's trees, pf3b pp.18, 52), so 68P05 is now broadMatch
    and 05C05 relatedMatch. bonferroni-inequalities had 60E15 broadMatch and 05A20 relatedMatch;
    answer 37 (pf3b p.57) states them as bounds on counts in inclusion-exclusion, never as
    probability, so 05A20 is now broadMatch and 60E15 relatedMatch.
  - Held (basis not on the pages, left provisional with a note): set-cover-problem 90C27 (pf5c
    p.29 gives the covering condition, not the optimisation); twelvefold-way 05A10 (Table 1, read
    on the rendered page image of pf3b p.0, names the objects counted but gives no factorial or
    binomial closed forms); jacobi-triple-product 11F27 (no theta series on the pages);
    integer-composition 05A17 (the pinned file's text and description for 05A17 name only
    partitions of integers; classing compositions there is a convention the authority does not
    state).
  - Supported by a page the first reader did not cite: jacobi-cube-identity 11F20 (Dedekind eta),
    by pf3b p.8, where Dedekind's eta(tau) is written as z^(1/24)/P(z), so exercise 23's product
    is its cube up to a power of z.
- `tools/apply.py` wrote the 87 verdicts (re-parsed, compared field by field; the first reader's
  evidence kept in front).
- After writing: `tools/check.py` gives the same 87/87 codes (`data/recheck-after-write.tsv`: 79
  observed, 8 provisional); 60/60 scripted page probes found (`data/probe.txt`); validate.py 0
  problems.
- Noticed, not acted on (outside this range): answer 14 on pf3b p.52 reads "the dots of the odd
  permutation are centered", where the context is the odd-parts partition; a lead for errata
  resolution against the printed Volume 4A, not checked here. A further facet the pages support
  and nobody has placed: hardy-ramanujan-rademacher-formula and 11F20, since A_k(n) is defined
  through Dedekind sums (pf3b p.8).
