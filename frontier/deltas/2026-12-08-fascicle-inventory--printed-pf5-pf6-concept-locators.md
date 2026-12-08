claim: fascicle-inventory--printed-pf5-pf6-concept-locators
by: claude-code
outcome: done
evidence: research/inventory/printed-pf5-pf6-concept-locators/; inventory/concepts/ (111 records); inventory/units/{v4f5,v4f6,v4b,v4f7} (defines/uses via backfill)

Mechanism `concept-locators:pf5-pf6-printed` of the idea claim printed-concept-locators-remaining, including `dynamic-variable-ordering` left over from the pf7 mechanism (#169). The 111 concept records that named only the pf5a (MPR), pf5b (7.2.2), pf5c (7.2.2.1) and pf6a (7.2.2.2) drafts now name the printed Fascicle 5, Fascicle 6 and Volume 4B units: 70 v4f5, 42 v4f6 and 112 v4b locators, 62 of them at item level (7 observed through errata keys, e.g. Algorithms 7.2.2C, 7.2.2.1P, 7.2.2.2X/Y, Theorem 7.2.2.2F), the rest section locators carried from the records' own draft pages by the observed v4f5 zones, v4b segments and pf6a = v4f6 identity (provisional; printed text not read). dynamic-variable-ordering also gains v4f7:7.2.2.3. Every record has at least one printed locator; 16 draft occurrences stay unknown because the record locates no content item in that draft (a concept-record gap, not absence from print). The backfill tool made the nine printed units' defines/uses mutual.

Checks: 62/62 item locators agree on label and draft page; fascicle and v4b positions of the same 224 draft pages differ exactly by the input offsets; 135 errata keys on carried pages, none a deletion; the one mechanical index match (err4f6 "Extended resolution" p.60) agrees. Validator 0 problems.

Handoffs: the stop test's second reading of 20 sampled locators (`data/second-reader-sample.tsv`, mechanism `verify:second-reader:fascicle-inventory--printed-pf5-pf6-concept-locators`); the 16 unknown occurrences need a draft reading; two-sat's pf7a occurrence lacks v4f7 (not in this range); `concept-locators:pf0-pf1-printed` is the idea claim's last open mechanism.

Utility: 3 | puts 111 probability, backtracking, dancing-links and SAT concepts on the printed Fascicle 5/6 and Volume 4B pages readers hold, with standing per locator.
