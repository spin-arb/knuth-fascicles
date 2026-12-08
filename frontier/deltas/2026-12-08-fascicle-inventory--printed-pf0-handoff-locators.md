claim: fascicle-inventory--printed-pf0-handoff-locators
by: claude-code
outcome: done
evidence: research/inventory/printed-pf0-handoff-locators/; inventory/concepts/{two-sat,langford-pairs,implication-digraph}.toml; inventory/units/v4a/{7,7.1.1}.toml, inventory/units/v4f0/{7,7.1.1}.toml (defines only)

The handoff of fascicle-inventory--printed-pf0-pf1-concept-locators (#179): `two-sat`, `langford-pairs` and `implication-digraph` had been left out because the pf5-pf6 investigation then held their files. Under that investigation's frozen rule, unchanged and pushed before any record was edited, each now names Fascicle 0 and Volume 4A: two-sat and implication-digraph at v4f0:7.1.1 and v4a:7.1.1 (printed pp.57, 60 and 61 through the observed 7.1.1 segment offset 46), langford-pairs at v4f0:7 and v4a:7 (pp.2 and 8 observed; p.1 unknown in 4A). The three 4A locators are observed through integrated all4a-pre errata rows naming the record at that unit; the three Fascicle 0 locators are provisional (zone offsets, printed text not read). The backfill tool derived the four unit records' defines.

Checks: 5/5 errata rows naming the records agree with a located unit; no deletion-worded row falls on a carried page; the six draft pages the locators rest on were read in the pinned pf0a/pf0b (digests checked) and all carry the subject. Finding, not edited: implication-digraph's `at` p.15 has the implications and contrapositives; the digraph itself is named on p.16. frontier check 0 errors; validator 0 problems.

Handoff: second reading of all six new locators (`data/second-reader-sample.tsv`, mechanism `verify:second-reader:fascicle-inventory--printed-pf0-handoff-locators`). With this, every one of the 170 pf0-pf1 records of the premise list names Volume 4A.

Utility: 1 | closes the three-record remainder of a mechanism; two of the three are central 7.1.1 concepts.
