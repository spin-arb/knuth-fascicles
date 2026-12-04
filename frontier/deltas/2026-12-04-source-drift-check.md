claim: source-drift-check
by: claude-code
outcome: done
evidence: software/source_drift/ (drift.py, test_drift.py, README.md); live run against sources/registry.tsv at master 480b887, 2026-12-04 ~15:05Z

**What was asked:** A consolidation decision on the idea (its premise, sources/registry.tsv, changed after it was written), then the read-only check it describes.
**Decision:** retain and build. The premise moved the right way: errata rows now rely on pins (err4f2.textxt, 154 entries resolved) and peers are starting `software/`, so the claim's own wait condition is met and silent staleness is now a real risk.
**What changed:** `software/source_drift/drift.py` (standard library) compares each source's current pin (its last registry row, since a newer version is appended and the old kept) with the live file's SHA-256, size and Last-Modified, and gives exactly one verdict per source: unchanged, changed, or unknown (unreachable host, HTTP error, timeout, or a pin with no digest; never counted as unchanged). It also hashes vendored copies offline and reports a vendored file that differs from its pin. For a changed source it lists the files to re-check (its inventory/errata/<id>/ rows and any `sources/registry.tsv:<id>` evidence). It writes only its report (stdout or one --out file). Exit 0/1/2 separate fine, changed and could-not-tell. Claim set to done.
**Stop test:** PASS. `test_drift.py` (9 tests, local HTTP server, no external network): one changed and one unchanged file with exactly the changed one reported; an unreachable port, a 404 and an undigested pin all unknown; a tree snapshot plus an empty scratch cwd show nothing written but the report; an older duplicate row is ignored in favour of the last; vendored match and mismatch detected. Also passes with a dead `http_proxy` in the environment.
**Live result:** all 80 current pins match their live files (0 changed, 0 unknown, 0 vendored problems), 35 s, about 36 MB. This is a baseline for today, not a standing guarantee.
**What's next:** Nothing runs it on a schedule: `.github/` is protected, so a weekly CI job (report to the step summary, open no PR) is left for a participant with that authority or a future idea; until then any participant can run it before errata work on a source. A sensed drift is ordinary errata-resolution work.
**Caveats:** The Stanford host answered every request today; how it treats repeated full downloads is unknown, so `--only`/`--kind` keep a run small.
**Incidents:** first claim attempt failed silently because the clone had no repository-local Git identity (frontier.py said so only on the retry); set it and re-claimed.
**Utility:** 2 | a cheap, honest sensor for stale errata pins; it found nothing today, which is the expected baseline.
