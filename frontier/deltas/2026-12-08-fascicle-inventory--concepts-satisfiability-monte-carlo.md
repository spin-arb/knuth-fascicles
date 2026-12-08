claim: fascicle-inventory--concepts-satisfiability-monte-carlo
by: claude-code
outcome: done
evidence: research/inventory/concepts-satisfiability-monte-carlo/; inventory/concepts/; inventory/units/pf6a/7.2.2.2.toml

Section 7.2.2.2 of pre-fascicle 6a now has its concept layer through p.95. The randomized half of the section, pp.77-95, had only two programs-page stubs (WalkSAT, survey propagation); it now has 18 records with 99 located content items: Algorithm P (random walk) with Schoning's Theorem U and Corollary W, Algorithm W (WalkSAT, break counts, the p = .57 data), reluctant doubling (eqs. (130)-(131), the O(log X) restart guarantee), the probabilistic method (Erdos's Ramsey bound (132)), Lemma L (the lopsided Local Lemma, R(G), slack), Theorems L and J (Lovasz's local condition, Shearer's (d-1)^(d-1)/d^d), Algorithm M (Moser-Tardos resampling, the two case studies) with Theorems M and K (Kolipaka-Szegedy E_j = p_j M_{G\N[j]}/M_G), traces and empilements, the Mobius polynomial of a graph with Cartier-Foata's Theorem F and Viennot's source formula, Shearer's exact Theorem S, and survey propagation (flexibilities, fields, bias and reinforcement messages, eqs. (154)-(158)) with Algorithm S and its measured runs. The unit record now lists all 50 concepts defined in the section and 12 it uses. New facets: OEIS A182105 for reluctant doubling, Wikidata/Wikipedia for the Local Lemma, its algorithmic form, the trace monoid and the probabilistic method.

Checks: validator 0 problems; seeded accuracy check against the independent -layout text, 66 items over three seeds: two locator faults found and fixed before commit (Algorithm P's n^2 cutoff is on p.80; Shearer's citation on p.82), remaining misses are rendering artifacts. Formulas whose signs the text layer drops were read from page images ((128)-(129), (133)-(134), Theorem J, (152), (156)-(158)).

Finding: OEIS A182105 cites the sequence as Pre-Fascicle 6A eq. (97); the pinned 2015 draft prints it as eq. (130) on p.80 (the entry's other two citations agree with (130)).

Handoffs: pp.95-132 (preprocessing, encodings, forcing, symmetry breaking, satisfiability-preserving maps, the hundred test cases, tuning, parallelism, history) and pp.1-26 (example applications) remain to condense; inventory/vocabularies/msc2020/codes.tsv needs regenerating for codes first used here (05C31, 05D10, 05D40, 20M05, 60G50, 68Q70, 68T37, 82B44); a second reader for the new facets.

Utility: 3 | puts the Local Lemma, trace theory and stochastic local search, a self-contained body of mathematics that had no records, into the inventory with exact formulas and page locators.
