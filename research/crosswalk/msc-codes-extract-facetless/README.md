# Regenerated MSC2020 codes extract

`inventory/vocabularies/msc2020/codes.tsv` regenerated with
`research/inventory/pf1a-bitwise/tools/msc_codes.py` against the pinned MSC_2020.csv
(sha256 f7c88935…d3c78c) after classification-crosswalk--facetless-first-placements.

The extract on master `f900b2a85` was already stale: it listed 82 codes while the concept records
used 112 (regenerating master alone gives 112). With the 22 first placements the records use 119
codes, all present in the pinned file; the seven codes new with them are 11A05, 11K45, 20B30, 62-08,
65C10, 65G50 and 65Y04 (set difference of the two regenerations). Against the committed extract,
37 rows are new in all. The site reads its MSC labels from this file, so the stale extract had
left 30 codes without a label.
