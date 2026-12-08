claim: classification-crosswalk--pf1a-facets-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/pf1a-facets-second-reader/{README.md,LOG.md,findings.tsv,data/,tools/}; inventory/concepts/ (the 66 records defined in pf1a, listed in data/population.txt)

**What was asked:** take one, preferring to second-read provisional classification facets in pre-fascicles not yet second-read; pf5c, pf9b and pf9c were held, so I took pre-fascicle 1a (Section 7.1.3), whose 66 concept records carried 211 facets, all provisional.
**What I found:** all 211 codes are in the pinned MSC2020 and CCS files, a fresh Wikidata answer or OEIS; on reading the cited pages of the 2008 draft, 209 placements and match strengths agree. The two MSC codes on two-adic-integers (11E95, 11D88) are p-adic codes filed under forms and Diophantine equations, which p.2 does not touch. NCA reduces to RMQ is stated (exercise 151 p.64, answer p.95); four other provisional relations are not stated.
**What changed:** 209 facets raised to observed, evidence naming the checked file and page and keeping the first reading; 2 facets and 4 relations kept provisional with reasons; 1 relation raised to observed.
**What's next:** a home for 2-adic integers in MSC2020 (12J25 or 11Sxx are candidates, see findings.tsv); the same tools on pf5c, pf9b, pf9c once the 7.2.2 Wikidata/OEIS hold is released, and on pf0b, pf4a.
**Caveats:** the Wikipedia API and one OEIS JSON request were refused; Wikipedia titles were checked as enwiki sitelinks in the Wikidata answer and A006519 from the oeis/oeisdata seq file. The draft rendering drops the letter c, so probes compare without it.
**Incidents:** none
**Utility:** 2 | a whole pre-fascicle's classification layer confirmed against its draft, with two weak MSC placements identified.
Accuracy: 211/211 codes mechanically verified before and after writing; 66/66 page probes. Inventory: 0 problems, 12 baseline accepted. Frontier: 0 errors/warnings.
