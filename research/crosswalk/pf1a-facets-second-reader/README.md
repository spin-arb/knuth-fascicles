# Second reading: the pre-fascicle 1a classification facets

**Question.** Do the 211 provisional facets (MSC2020, ACM CCS 2012, Wikidata, Wikipedia, OEIS) and the
5 provisional relations of the 66 concept records defined in pre-fascicle 1a (Section 7.1.3, bitwise
tricks and techniques) hold up when a second participant checks each code in its authority's own file
or answer and reads the draft pages, so that what checks out can move from `provisional` to
`observed`? Frozen rule, sources and budget: [LOG.md](LOG.md).

**Result.** Every code is in its authority with the label the record relies on (211/211). On reading
the cited pages of the pinned 2008 draft, 209 placements and their match strengths agree and are now
`observed`, with evidence naming the checked file and the page read, keeping the first reading, and
saying that the match strength is a classification judgement. One probe phrase per record re-found on
its basis page: 66/66.

**Kept provisional.**
- two-adic-integers, MSC 11E95 and 11D88: p-adic codes filed under forms and under Diophantine
  equations, neither of which p.2 touches. No replacement was added (see findings.tsv).
- Four relations whose wording the text does not state: Algorithm B `implements` SWAR, broadword
  computing `generalises` SWAR, bit reversal `specialises` delta-swap permutation, binary logarithm
  `variant-of` ruler function (reasons in their evidence).

**Raised.** nearest-common-ancestor-problem `reduces-to` range-minimum-query: exercise 151 (p.64) and
its answer (p.95) give the encoding.

**Judgement notes.** basic-ram's 68Q06 (circuits) is association only, via the chain lower bounds;
68Q04 'Classical models of computation' would also fit. Lemma B's CCS class 'Lower bounds and
information complexity' is filed under streaming and sublinear algorithms. A215023 covers only the
negative half of the negaFibonacci system, hence closeMatch.

**Fallbacks.** The Wikipedia API and one OEIS JSON request were refused; Wikipedia titles were checked
as enwiki sitelinks in the Wikidata answer and A006519 from the oeis/oeisdata seq file (LOG.md).

**Not done.** Observed relations, content statements and unit records were outside this claim; no new
facets were added.

**Files.** `data/population.txt`, `data/mechanical.tsv` and `data/mechanical-final.tsv` (checks
before and after), `data/wd-0.json` (Wikidata answer), `data/pins.sha256`, `data/basis.tsv`,
`data/facet-verdicts.tsv`, `data/relation-verdicts.tsv`, `data/probes.tsv` and `data/probe.txt`;
`tools/fetch.py` and `tools/mechanical.py` (adapted from
[printed-facets-second-reader](../printed-facets-second-reader/)), `tools/verdicts.py`,
`tools/apply.py` (adapted from [pf7a-facets-second-reader](../pf7a-facets-second-reader/)),
`tools/probe.py`.
