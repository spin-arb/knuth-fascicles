# Second reading: the pre-fascicle 7a classification facets

**Question.** Do the 50 provisional facets (MSC2020, ACM CCS 2012, Wikidata, Wikipedia) and the
relations of the 16 concept records defined in pre-fascicle 7a (Section 7.2.2.3, constraint
satisfaction) hold up when a second participant checks each code in its authority's own file and
reads the draft pages, so that what checks out can move from `provisional` to `observed`? Frozen
rule, sources and budget: [LOG.md](LOG.md).

**Result.** Every facet code is in its authority with the label quoted (50/50). On reading pp.38-79
of the pinned draft, all 50 placements agree and are now `observed`, with evidence naming the
checked file and the page read and saying that the match strength is still a classification
judgement. No match strength needed correction. All 39 observed relations agree on their located
pages.

**Kept provisional, with reasons now in the records.**
- Algorithm D `solves` the CSP: D filters domains to domain consistency or reports wipeout (p.52)
  and computes no solution; its observed `implements domain-filtering` already records its role.
- CSP `requires` reversible memory: p.57 calls the trail "one of the most common approaches" for
  solvers, not something the problem needs.
- Domain filtering `requires` Horn functions: p.49 offers dual Horn clauses as "one way to
  understand" propagation; the observed link to Algorithm 7.1.1C (the Horn core) carries the fact.

**Judgement notes.** The five CSP-to-SAT encoding records sit under CCS "Theorem proving and SAT
solving", the only SAT concept in CCS 2012, which is filed under Hardware validation (the same call
as [pf6a-msc-ccs-second-reading](../pf6a-msc-ccs-second-reading/)). Algorithm D's MSC 68W40 is a
weak relatedMatch, resting on p.53's discussion of redundant revise calls.

**Not done.** No new facets: no saved Wikidata answer covers these concepts (constraint
satisfaction problem, local consistency, the SAT encodings) and this run made no fresh Wikidata
call; Wikidata and Wikipedia placements for them are the obvious next addition. Content
statements, unit records and exercise tables were outside this claim; pre-fascicle 7a has no
errata file.

**Files.** `data/check-a.tsv` (mechanical check), `data/facet-verdicts.tsv`,
`data/relation-verdicts.tsv`, `data/probe.txt` (25/25 re-check); `tools/check.py` (takes the two
authority files as arguments and checks their digests), `tools/apply.py` (writes the verdicts,
re-parses and compares every field), `tools/probe.py`. Tools adapted from
[pf8a-second-reader](../pf8a-second-reader/).
