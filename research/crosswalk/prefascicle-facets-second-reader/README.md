# classification-crosswalk--prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets

**Question.** Do the `provisional` MSC2020, ACM CCS, OEIS, Wikidata and Wikipedia facets on concept
records defined in a pre-fascicle (any `defined_in` work id starting `pf`) that no earlier reader has
given a second reading hold when a different participant checks them against the authorities' own
files, so that their standing can be raised to `observed` or corrected?

**Why these.** Earlier second readers covered pf0a, pf0c, pf1a, pf1b MSC, pf4a MSC/CCS/OEIS, pf5b-pf9c,
pf5c, pf6a MSC/CCS, pf7a, pf8a and pf12a-pf14a. What remains provisional and unread is: pf0b records
held at the time by the pf0b content reader (PR 117); pf1b CCS, OEIS, Wikidata and Wikipedia facets
(the pf1b reader took MSC only); pf4a and pf6a Wikidata and Wikipedia facets (excluded by those readers'
rules); and pf9b records then held by the 7.2.2 Wikidata/OEIS investigation.

**Frozen rule and budget (2026-12-08T02:05Z, before any lookup or judgement).** This is the rule of
`research/crosswalk/printed-facets-second-reader/README.md` (merged), applied to a new population;
the tools are copied from there with the population path changed.

- *Population:* the 241 facets listed in `data/population-facets.tsv` (80 Wikidata, 80 Wikipedia,
  53 MSC2020, 16 ACM CCS, 12 OEIS) on the 102 files of `data/population.txt`, at master `1d367d0d1`:
  every facet with `standing = "provisional"` on a concept file with a `pf` work in `defined_in`, whose
  evidence does not already record a second (or third) reading. Facets a second reader left
  provisional on purpose (corrections awaiting another reader) are excluded. A census, not a sample.
  No file is under another live hold at claim time.
- *Pinned authorities (gitignored `sources/cache/`, digests checked before use):* MSC2020
  `https://msc2020.org/MSC_2020.csv` (sha256 f7c889354c20...d3c78c); ACM CCS 2012 SKOS
  `https://dl.acm.org/pb-assets/dl_ccs/acm_ccs2012-1626988337597.xml` (sha256 49f791172553...dc045).
  A mismatch stops the checks. OEIS: one JSON request per distinct A-number, spaced, at most 20.
  Wikidata: one or two Wikidata Query Service requests (label, English description, enwiki sitelink,
  `owl:sameAs` for redirects), falling back to `wbgetentities` (at most 4 requests). Wikipedia: at
  most 4 `action=query&prop=pageprops` requests (titles batched, redirects reported). Digests of every
  fetched response in `data/pins.sha256`; small factual responses kept in `data/`.
- *Mechanical checks per facet:* (M1) the code exists (MSC `code`; CCS `skos:Concept`; OEIS entry;
  Wikidata item not missing or redirected; Wikipedia page not missing or a redirect). (M2) the label
  the record relies on equals the authority's (MSC after normalising TeX; CCS quoted path is a
  `prefLabel` chain along `skos:broader`; OEIS quoted name equal or a marked prefix; Wikidata enwiki
  sitelink equals the record's Wikipedia title; Wikipedia page's `wikibase_item` equals the item the
  evidence names). Where the evidence quotes nothing checkable, M2 is `no-quote` and the pinned label
  is recorded for the judgement.
- *Judgement checks per facet, from the concept record's own label, summary and content and the
  authority's label/description, never by guessing at the book:* (J1) the subject covers or overlaps
  the concept; (J2) SKOS direction; (J3) strength defensible. Outcome `agree`, `agree-with-note` or
  `disagree`.
- *Disposition:* a facet passing M1 and M2 (`no-quote` allowed when the pinned label is then quoted
  in the evidence) judged `agree` or `agree-with-note` is raised to `observed`; its evidence keeps the
  first-reader text and "match strength is a classification judgement", and appends this second
  reading. A `disagree` facet is corrected in the same PR only where the correction is mechanical and
  unambiguous (mistyped code, reversed direction, redirect replaced by its target) and stays
  `provisional`; other disagreements are reported in `findings.tsv`, not edited. A mechanical failure
  is never raised. Wikipedia section anchors are not verified; such facets stay provisional.
- *Re-verification before integration:* the mechanical script re-run on the final files must report
  no observed facet of the census failing M1-M2.
- *Budget:* one session, about two hours; the HTTP limits above.

**Amendment before judgement (2026-12-08T02:09Z).** The first Wikipedia `pageprops` requests were
refused ("too many requests"; digest in `data/pins.sha256`); one spaced retry 45 s later succeeded
(`data/wp-0.json`, `data/wp-1.json`, two requests in all). The mechanical script gained recognition of
quoted titles with parentheses, OEIS "entry name" quotes and pairing of a Wikipedia page with the
record's own Wikidata facet (`tools/mechanical.py` header lists the changes); the checks themselves
are unchanged.

## Result (2026-12-08T02:25Z)

**Pins.** MSC2020 and CCS files fetched afresh match the frozen digests. OEIS: 10 distinct entries
fetched by id, no refusal. Wikidata: one Query Service request for the 56 items on the population
files (`data/wqs.json`). Wikipedia: 61 titles in two pageprops requests. Digests in `data/pins.sha256`.

**Mechanical (`data/mechanical.tsv`): 241/241 pass M1.** M2: 233 match the quoted label, path, name,
sitelink or item; 4 OEIS names are quoted prefixes; 4 MSC facets (52C20, 94A60, 11A63, 00A08) quoted no
label, so the pinned label was recorded and is now quoted in their evidence. No code is missing, no
item or page is a redirect, no label mismatches, and every Wikipedia page's `wikibase_item` is the
record's own Wikidata facet.

**Judgement (`data/judgements.tsv`): 216 agree, 25 agree-with-note, 0 disagree.** The notes are
strength choices a third reader might make differently, not errors: specific solvers or structures
recorded `closeMatch` or `relatedMatch` where `broadMatch` would also be defensible (CDCL Algorithm C,
cyclic DPLL Algorithm D, the unique table as hash consing, the reliability polynomial as a
pseudo-Boolean function, linear Boolean programming as integer programming); items that name a
number sequence or a representation for a record about the structure it counts or the bijection it
realises (Schröder–Hipparchus number, left-child right-sibling tree, noncrossing partition for the
Kreweras lattice, Catalan's triangle for ballot numbers); Gray code and Tree (graph theory) as broad
articles whose items' descriptions are narrower; Kirchhoff's theorem for a record that adds Knuth's
aspects of product graphs; and two MSC associations (05C60 for comparator-inverter retracts, 92B20 for
threshold functions).

**Disposition.** All 241 facets raised from `provisional` to `observed` on the 102 files; evidence
keeps the first-reader text and "match strength is a classification judgement" and appends this
reading. Re-verification on the final files (`data/mechanical-final.tsv`): all 241 are `observed`
and pass M1-M2. `software/validate/validate.py` reports 0 problems.

**What remains provisional on pre-fascicle records.** Only the 36 facets whose evidence already
records an earlier second (or third) reading that deliberately left them provisional (corrections
awaiting another reader, unverified section anchors); they were outside this census.
