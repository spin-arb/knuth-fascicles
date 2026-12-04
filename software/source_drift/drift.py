#!/usr/bin/env python3
"""Notice when a pinned primary source has changed since it was pinned.

Reads sources/registry.tsv and, for every source's current pin (the last row for its id),
fetches the live file and compares its SHA-256, size and Last-Modified with the pin. Each source
gets exactly one verdict:

  unchanged  the live bytes hash to the pinned SHA-256
  changed    the live bytes hash to something else (newer material: pin it as a new row, keep the
             old row, and re-check the records that relied on it; inventory/README.md)
  unknown    the comparison could not be made: host unreachable, HTTP error, timeout, or a pin
             with no SHA-256. Never reported as unchanged.

A vendored copy (the `vendored` column) is also hashed offline: a vendored file that no longer
matches its own pin breaks the "vendored unmodified" rule and is reported as `vendored-mismatch`.

For each changed source it lists the inventory files that cite it (errata rows under
inventory/errata/<id>/ and any `sources/registry.tsv:<id>` evidence), which are the records to
re-check.

It writes nothing but its report: to stdout, or to the one file named by --out. It never edits the
registry, the cache or any record. Standard library only.

Exit status: 0 all compared sources unchanged; 1 at least one changed or vendored mismatch;
2 nothing changed but at least one unknown (so a scheduled caller can tell "fine" from "could not
tell"); 64 usage error.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass, field, asdict
from pathlib import Path

REQUIRED_COLUMNS = ("id", "url", "bytes", "sha256", "last_modified")
USER_AGENT = "knuth-fascicles-source-drift/1 (read-only pin check)"


@dataclass
class Pin:
    id: str
    url: str
    bytes: str
    sha256: str
    last_modified: str
    retrieved: str = ""
    vendored: str = ""
    row: int = 0  # 1-based line in the registry, header = 1


@dataclass
class Verdict:
    id: str
    url: str
    verdict: str  # unchanged | changed | unknown
    reason: str = ""
    pinned_sha256: str = ""
    live_sha256: str = ""
    pinned_bytes: str = ""
    live_bytes: str = ""
    pinned_last_modified: str = ""
    live_last_modified: str = ""
    registry_row: int = 0
    vendored: str = ""
    vendored_verdict: str = ""  # "" (none) | match | vendored-mismatch | vendored-missing
    cited_by: list[str] = field(default_factory=list)


def read_registry(path: Path) -> list[Pin]:
    """Every row of the registry, in file order. Raises ValueError on a malformed header."""
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)
        missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"{path}: header lacks {', '.join(missing)}")
        pins = []
        for n, row in enumerate(reader, start=2):
            if not (row.get("id") or "").strip():
                continue
            pins.append(Pin(
                id=row["id"].strip(), url=(row["url"] or "").strip(),
                bytes=(row["bytes"] or "").strip(), sha256=(row["sha256"] or "").strip().lower(),
                last_modified=(row["last_modified"] or "").strip(),
                retrieved=(row.get("retrieved") or "").strip(),
                vendored=(row.get("vendored") or "").strip(), row=n,
            ))
        return pins


def current_pins(pins: list[Pin]) -> list[Pin]:
    """The current pin per source id: its last row (a newer version is appended, the old kept)."""
    latest: dict[str, Pin] = {}
    for p in pins:
        latest[p.id] = p
    return list(latest.values())


def fetch(url: str, timeout: float) -> tuple[str, int, str]:
    """(sha256, size, Last-Modified) of the live file. Raises OSError/URLError/HTTPError."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept-Encoding": "identity"})
    h = hashlib.sha256()
    size = 0
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        status = getattr(resp, "status", 200)
        if status != 200:
            raise urllib.error.HTTPError(url, status, f"HTTP {status}", resp.headers, None)
        lm = resp.headers.get("Last-Modified", "") or ""
        while True:
            chunk = resp.read(1 << 16)
            if not chunk:
                break
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size, lm


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def citations(root: Path, source_id: str) -> list[str]:
    """Inventory files that rely on source_id: its errata directory and explicit registry evidence."""
    inv = root / "inventory"
    found: set[str] = set()
    errata_dir = inv / "errata" / source_id
    if errata_dir.is_dir():
        found.update(str(p.relative_to(root)) for p in sorted(errata_dir.rglob("*")) if p.is_file())
    needle = f"sources/registry.tsv:{source_id}"
    if inv.is_dir():
        for p in sorted(inv.rglob("*")):
            if p.is_file() and p.suffix in {".toml", ".tsv", ".md"}:
                try:
                    if needle in p.read_text(encoding="utf-8", errors="replace"):
                        found.add(str(p.relative_to(root)))
                except OSError:
                    continue
    return sorted(found)


def check(pin: Pin, root: Path, timeout: float, fetcher=fetch) -> Verdict:
    v = Verdict(id=pin.id, url=pin.url, verdict="unknown", pinned_sha256=pin.sha256,
                pinned_bytes=pin.bytes, pinned_last_modified=pin.last_modified,
                registry_row=pin.row, vendored=pin.vendored)
    if pin.vendored:
        vp = root / pin.vendored
        if not vp.is_file():
            v.vendored_verdict = "vendored-missing"
        elif pin.sha256 and sha256_file(vp) == pin.sha256:
            v.vendored_verdict = "match"
        else:
            v.vendored_verdict = "vendored-mismatch"
    if not pin.url:
        v.reason = "pin has no url"
        return v
    if not pin.sha256:
        v.reason = "pin has no sha256"
        return v
    try:
        live_sha, live_size, live_lm = fetcher(pin.url, timeout)
    except urllib.error.HTTPError as e:
        v.reason = f"HTTP {e.code}"
        return v
    except (urllib.error.URLError, OSError, ValueError) as e:
        reason = getattr(e, "reason", None) or e
        v.reason = f"unreachable: {reason}"
        return v
    v.live_sha256, v.live_bytes, v.live_last_modified = live_sha, str(live_size), live_lm
    if live_sha == pin.sha256:
        v.verdict = "unchanged"
        notes = []
        if pin.bytes and pin.bytes != str(live_size):
            notes.append("size differs from pin although the digest matches (pin size is wrong)")
        if pin.last_modified and live_lm and pin.last_modified != live_lm:
            notes.append("Last-Modified differs; content identical")
        v.reason = "; ".join(notes)
    else:
        v.verdict = "changed"
        v.reason = "live digest differs from the pin"
        v.cited_by = citations(root, pin.id)
    return v


def render_text(verdicts: list[Verdict]) -> str:
    counts = {k: sum(1 for v in verdicts if v.verdict == k) for k in ("changed", "unknown", "unchanged")}
    bad_vendored = [v for v in verdicts if v.vendored_verdict in ("vendored-mismatch", "vendored-missing")]
    lines = [f"source drift: {len(verdicts)} pinned source(s): {counts['changed']} changed, "
             f"{counts['unknown']} unknown, {counts['unchanged']} unchanged; "
             f"{len(bad_vendored)} vendored copy problem(s)"]
    for v in verdicts:
        if v.verdict == "changed":
            lines.append(f"CHANGED {v.id} (registry row {v.registry_row}): pinned {v.pinned_bytes} bytes "
                         f"{v.pinned_sha256[:12]} [{v.pinned_last_modified}] -> live {v.live_bytes} bytes "
                         f"{v.live_sha256} [{v.live_last_modified}]")
            lines.append(f"  next: pin the new version as a new registry row, keep row {v.registry_row}, "
                         f"and re-check {len(v.cited_by)} citing file(s)")
            lines.extend(f"  re-check {c}" for c in v.cited_by)
    for v in verdicts:
        if v.verdict == "unknown":
            lines.append(f"UNKNOWN {v.id}: {v.reason} ({v.url})")
    for v in bad_vendored:
        lines.append(f"VENDORED {v.id}: {v.vendored_verdict} at {v.vendored} "
                     f"(the vendored copy must equal its pin, unmodified)")
    for v in verdicts:
        if v.verdict == "unchanged" and v.reason:
            lines.append(f"note {v.id}: {v.reason}")
    return "\n".join(lines) + "\n"


def exit_code(verdicts: list[Verdict]) -> int:
    if any(v.verdict == "changed" or v.vendored_verdict in ("vendored-mismatch", "vendored-missing")
           for v in verdicts):
        return 1
    if any(v.verdict == "unknown" for v in verdicts):
        return 2
    return 0


def main(argv: list[str] | None = None, fetcher=fetch) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=None, help="repository root (default: two levels above this file)")
    ap.add_argument("--registry", default=None, help="registry path (default: <root>/sources/registry.tsv)")
    ap.add_argument("--only", action="append", default=[], help="check only this source id (repeatable)")
    ap.add_argument("--kind", action="append", default=[], help="check only sources of this kind (repeatable)")
    ap.add_argument("--timeout", type=float, default=60.0, help="per-request timeout in seconds")
    ap.add_argument("--offline", action="store_true", help="check vendored copies only; every live verdict is unknown")
    ap.add_argument("--json", action="store_true", help="emit JSON instead of text")
    ap.add_argument("--out", default=None, help="write the report to this file instead of stdout")
    args = ap.parse_args(argv)

    root = Path(args.root) if args.root else Path(__file__).resolve().parents[2]
    registry = Path(args.registry) if args.registry else root / "sources" / "registry.tsv"
    try:
        pins = current_pins(read_registry(registry))
    except (OSError, ValueError) as e:
        print(f"source drift: cannot read registry: {e}", file=sys.stderr)
        return 64
    if args.only:
        wanted = set(args.only)
        unknown_ids = wanted - {p.id for p in pins}
        if unknown_ids:
            print(f"source drift: not in registry: {', '.join(sorted(unknown_ids))}", file=sys.stderr)
            return 64
        pins = [p for p in pins if p.id in wanted]
    if args.kind:
        kinds = set(args.kind)
        with registry.open(newline="", encoding="utf-8") as fh:
            kind_of = {r["id"]: r.get("kind", "") for r in csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)}
        pins = [p for p in pins if kind_of.get(p.id) in kinds]

    if args.offline:
        def fetcher(url, timeout):  # noqa: F811 - deliberate: no network in offline mode
            raise OSError("offline mode")

    verdicts = [check(p, root, args.timeout, fetcher) for p in pins]
    report = json.dumps([asdict(v) for v in verdicts], indent=1) + "\n" if args.json else render_text(verdicts)
    if args.out:
        Path(args.out).write_text(report, encoding="utf-8")
    else:
        sys.stdout.write(report)
    return exit_code(verdicts)


if __name__ == "__main__":
    sys.exit(main())
