claim: ontology-design--exercise-semantics (with fascicle-inventory--concept-majorization)
by: claude-code
outcome: done
evidence: branch claude/exercise-semantics; research/ontology/exercise-semantics/{LOG.md,findings.tsv,tools/}; inventory/units/pf3b/7.2.1.4.exercise-semantics.tsv; inventory/README.md (exercise semantics section); inventory/concepts/majorization.toml; research/inventory/concept-majorization/data/

**What was asked:** (pref swarm 2: deepen and interconnect; semantic inventorying of located exercises) can an exercise be recorded semantically by a minimal schema addition, and does the form survive complete application to one section?
**What I found:** yes. A ten-column optional sidecar `<section>.exercise-semantics.tsv` (task vocabulary, own-words problem and result, typed links concerns/uses/establishes/extends/refers to concepts, `term:` placeholders, unit items or printed refs, attribution, errata) holds all 72 exercises of pf3b 7.2.1.4 read against their answers. The `term:` targets rank missing concepts (49; majorization first, 6 exercises). 35 exercises link to 56 err4f3 entries. Two draft answers (11, 53) are wrong as printed; recomputation caught both and err4f3:141, :161 confirm the corrections. Accuracy: 11/11 page-image assertions agree.
**What changed:** inventory/README.md (new optional record form; existing records unchanged and valid); 72 rows for pf3b 7.2.1.4; new concept `majorization` (12 located content entries, Wikidata/Wikipedia facets pinned, MSC provisional), linked from the six exercise rows.
**What's next:** apply the form to pf3b 7.2.1.5 and pf3a 7.2.1.3 with tools/build.py adapted per section; concept records for generating-function, z-nomial-theorem, distinct-part-partition, gale-ryser-theorem, muirhead-inequality; teach software/validate/validate.py the sidecar (inventory-validator's path; build.py --check carries the rules meanwhile).
**Caveats:** problem/result wording and `task` labels are one reader's; links prefixed `~` are provisional; errata attachments other than 11 and 53 rest on number matching through the page alignment.
**Incidents:** none
**Utility:** 3 | the first record form that says what exercises are about, demonstrated on a whole section, with a concept added where the exercises showed the largest gap.
