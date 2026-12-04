# Source drift check

Knuth amends his live errata files and pre-fascicles in place. `drift.py` compares each source's
current pin in `sources/registry.tsv` (its last row) with the live file and gives one verdict per
source: `unchanged` (live SHA-256 equals the pin), `changed` (newer material), or `unknown` (host
unreachable, HTTP error, timeout, or a pin without a digest; never counted as unchanged). It also
hashes each vendored copy offline, since a vendored file that differs from its pin breaks the
"vendored unmodified" rule.

```
python3 software/source_drift/drift.py                      # every source, text report (~36 MB, under a minute)
python3 software/source_drift/drift.py --only err4f7.textxt # one source
python3 software/source_drift/drift.py --kind errata-tex    # the vendored TeX errata only
python3 software/source_drift/drift.py --offline            # vendored copies only, no network
python3 software/source_drift/drift.py --json --out r.json  # machine-readable, to one file
python3 software/source_drift/test_drift.py                 # fixture tests (local server, no network)
```

It is read-only: it writes its report to stdout or to the one `--out` file, and never edits the
registry, `sources/cache/` or any record. Exit status 0 all unchanged, 1 a change or vendored
mismatch, 2 no change but something unknown, 64 usage error.

A `changed` source is ordinary errata-resolution or inventory work, following
`inventory/README.md` ("Copyright and sources"): pin the new version as a new registry row, keep
the old row, re-vendor if the source is vendored, and re-check the records the report lists under
`re-check` (the source's `inventory/errata/<id>/` rows and any `sources/registry.tsv:<id>`
evidence).
