# v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read

Investigation `fascicle-inventory--v4f3-concepts-printed` (across `classification-crosswalk`),
hold acquired 2026-12-07T23:16Z, lease to 2026-12-08T01:16Z.

## Question

Which of the 43 concept records defined in pf3a/pf3b (7.2.1.3-7.2.1.5) can be located in the
printed Fascicle 3 (v4f3, 2005) through the observed draft-to-print zone offsets of
`research/inventory/v4f3-printed-units/data/page-zones.tsv`, and which of their provisional
MSC2020 facets does a second reading against the pinned authority file confirm, correct or leave
provisional? Where a concept has no ACM CCS facet, does a CCS concept's published scope cover it?

## Frozen rule (written before reading any range)

Range: exactly the 43 concept records whose `defined_in` names `pf3a:` or `pf3b:` on master
03c305fad.

Sources: pinned, digest-checked copies only, rendered locally and never committed:
fasc3a.ps.gz (sha256 d590ed46...), fasc3b.ps.gz (27406c17...) from sources/registry.tsv;
MSC_2020.csv (f7c88935..., inventory/vocabularies/msc2020/README.md); ACM CCS 2012 SKOS
acm_ccs2012-1626988337597.xml (49f79117..., the pin of earlier investigations). No OEIS,
Wikidata or Wikipedia queries (launch preference: local sources first); facets in those
schemes are left exactly as they are.

Printed location, per concept:
1. Defining draft page = the page the record's own evidence names for its definition or
   statement (first page cited for the definition). It is re-read in the rendered draft: the
   concept's name, symbol or item heading must be found on that page, otherwise the row is a
   miss and nothing printed is asserted.
2. Printed page = draft page + the zone offset. Section membership (`v4f3:<section>`) is
   asserted only when the draft page lies in a zone whose offset standing is `observed`; it is
   then added to `defined_in`. A named algorithm or theorem is also given its printed item id
   when the v4f3 unit record lists that item.
3. The printed page number is `observed` only when an errata anchor of
   v4f3-printed-units fixes that very item or page exactly; otherwise `provisional`. Printed
   page numbers live in this investigation's table, not as bare page claims in the records.

Facets, per MSC2020 facet with standing `provisional`: read the code's label and description in
the pinned file. Raise to `observed` only if the code exists, the scope text covers the concept,
and the match strength is the right SKOS relation under inventory/vocabularies/msc2020/README.md;
correct the code or strength when the scope text contradicts it; otherwise leave `provisional`
with the reason recorded. New ACM CCS facets enter as `provisional` (first placement), with the
CCS id and prefLabel path read from the pinned SKOS file; none is added where no CCS concept's
scope covers the concept. No exactMatch to an MSC or CCS class.

Completeness: every one of the 43 concepts gets a row in each table (location, facets), with a
verdict, never a silent skip. Before integration, re-check at least 10 assertions against the
cited source and record the agreement here.

Budget: this session, at most about 90 minutes of work, within the lease.

## Attempts

### Attempt 1: printed location (23:20-23:35Z)

`tools/locate.py` re-reads the defining draft page of each concept (data/defining-pages.tsv) in
the locally rendered drafts and maps it through page-zones.tsv. First pass: 41 of 43 terms found
on the chosen page. The two misses were my page choices, not the records': conjugate-partition is
defined on pf3b p.4 as the record's own evidence says (I had picked p.3); for the pentagonal
number theorem the word "pentagonal" is not on p.5, but eq. (18), the identity itself, is (record
evidence: pf3b p.5, eq. (18)), so the term became "(18)". Second pass: 43 of 43 found; every
defining page lies in an observed text zone, so all 43 records gain their printed section unit,
and the 20 named algorithms and theorems their printed item ids (all listed in the v4f3 unit
records). Printed page numbers: 5 observed (an errata anchor fixes that item's page exactly),
38 provisional (zone offset only).

Correction (23:36Z, before any facet reading): the range holds 43 records, the number of concept paths the hold declares; "44" in the first draft of this rule was a miscount.

### Attempt 2: facet second reading (23:40-23:58Z)

Read every provisional MSC2020 facet of the 43 records against the pinned MSC_2020.csv (digest
matched): 56 facets. Verdicts in data/facet-review.tsv: 52 confirmed and raised to `observed`
(code present, label covers the concept, match strength right under the msc2020 README), 4 left
`provisional` with the reason recorded (theorem-7-2-1-3w 05D05; binomial-tree 68P05;
revolving-door-gray-code and near-perfect-combination-scheme 94B25), 0 corrected. Facets already
`observed` were not touched. For theorem-7-2-1-3p the 05C45 reading rests on pf3a p.16, where
the draft itself speaks of Hamiltonian paths for these schemes.

None of the 43 records had an ACM CCS facet. data/ccs-placements.tsv adds 32 first placements
to 31 records, all `provisional`, from 9 CCS concepts read in the pinned SKOS file (digest
matched), each path recomputed from `skos:broader`. No CCS concept was read as covering the other
12 (conjugate-partition, ferrers-diagram, integer-partition, majorization, multiset-partition,
partition-gray-code, random-set-partition, set-partition, set-partition-gray-code, shadow,
theorem-7-2-1-3w, theorem-7-2-1-4s); they get none rather than the bare 'Combinatorics' class.
OEIS, Wikidata and Wikipedia facets were left exactly as they were (no queries made).

`tools/apply.py` writes all three tables into the records by line edits and re-parses each
record; `apply.py --check` then reports 0 problems. The first run stopped on a TeX `\(q\)` in
the 05A30 label (unescaped backslash in a TOML string); the records were restored from git, the
delimiters stripped from labels, and the second run completed.

### Sample re-check before integration (10 assertions)

1-4. Printed pages marked `observed`: err4f3.textxt heads `4f3.5 ... step T4`, `4f3.13 in step
C3` / `in steps C4 and C6`, `4f3.38 replacement for step P1` / `P4`, `4f3.38 line 3 of
Algorithm H` agree with Algorithms T (p.5), C (p.13), P and H (p.38): 4/4.
5. Algorithm M: heading on pf3b p.39 in the rendered draft; +36 gives p.75, where err4f3 has
changes (line 22, eq. (57)); agrees, through the earlier investigation's anchor err4f3:97.
6-10. MSC labels re-read in the pinned file for 05A30, 11P84, 05C45, 60C05 and 68R15 match the
text quoted in the records' new evidence: 5/5.
Agreement 10/10.

## Conclusion

All 43 concept records now name their printed Fascicle 3 section (and the 20 named algorithms
and theorems their printed item ids) beside the draft unit; printed page numbers stay in
data/printed-locators.tsv (5 observed, 38 provisional). 52 of 56 provisional MSC2020 facets are
confirmed by a second reader; 4 stay provisional with reasons; 32 ACM CCS first placements are
added. Open: the 4 provisional MSC facets want a reader with zbMATH classification practice
for Wang-Wang and Gray codes; the 38 provisional printed pages would become observed only from a
printed copy, which is not freely available; Wikidata/Wikipedia `provisional` facets on these
records await a query-based second reading.
