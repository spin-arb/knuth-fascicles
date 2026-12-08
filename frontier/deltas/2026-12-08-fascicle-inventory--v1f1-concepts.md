claim: fascicle-inventory--v1f1-concepts
by: claude-code
outcome: done
evidence: research/inventory/v1f1-concepts/; inventory/concepts/; inventory/units/v1f1/

Volume 1 Fascicle 1, the MMIX fascicle, now has its concept layer; it was the only work with complete unit records and no concept record. Eleven records, each with located content from the free 2004 draft: the MMIX machine (data units, memory and register model, instruction formats and families, MMIX versus reality), its mems-and-oops timing model, trips and traps (rA's event and enable bits, the trip and trap registers, RESUME and its ropcodes), the register stack (local, marginal and global registers, PUSHJ/POP result conventions, SAVE's layout, the local register ring with offsets alpha, beta, gamma), the assembly language MMIXAL (pseudo-ops, local symbols, expressions, segments, PREFIX, the ten I/O traps), Algorithm 1.3.2´P (500 primes), Algorithm 1.3.2´E (Gregorian Easter), subroutines (linkage costs, the space formula (m-1)(k-1)-2, memory-stack frames, Knuth's step 0-4 programming method), coroutines (GO linkage, the code-translation example, the multipass correspondence), interpretive routines (the two uses, trace routines) and the MMIX-in-MMIX simulator (MemFind's self-organising chunk list, the Info table, the instruction cycle). All eight v1f1 units now list what they define and use.

Checks: every printed number tested was recomputed: Algorithm P's 9538 divisions; Program P's 641543 and 124559 oops from line counts and Table 1; the simulated rC 12840 mems + 766097 oops (the two oops figures less the final halting TRAP); the coroutine example's translation; and all of answer 33 on the Easter rule (first failure in 10317, near misses 10108 + 19k, period 5,700,000 years, April 19 220,400 times, March 22 27,550, April 25 42,000, all counts multiples of 25). 12 assertions re-read on page renders: 11 agree, 1 corrected before commit (SAVE's final octabyte is 2^56 rG + rA; the text layer had flattened the superscript).

Finding: the per-part mems printed for Program P (10036 and 2804, p.37) are each one off from Table 1's one-mem-per-load-or-store rule (10037 and 2803), while their sum and both oops figures agree exactly; err1f1 has no erratum for them, and later printings are not freely available.

Handoffs: Wikidata and Wikipedia facets for the eleven records (the APIs returned nothing here); inventory/vocabularies/msc2020/codes.tsv needs regenerating for codes first used here (68N15, 68N19, 68N20, 68N01, 68N25, 68M01, 68M20, 11Y11, 11A41, 01A40); a second reader for the facets.

Utility: 2 | gives the MMIX machine, its cost model, register stack and the subroutine/coroutine/interpreter techniques records that every later MMIX program in the fascicles can point to.
