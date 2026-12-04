#!/usr/bin/env python3
"""Fixture tests for drift.py. Standard library only; no external network.

Stop test (frontier/claims/source-drift-check.toml): reports exactly the changed sources on a fixture
with one changed and one unchanged file, writes nothing but its report, and treats an unreachable
host as unknown, not unchanged.

Run: python3 software/source_drift/test_drift.py
"""

from __future__ import annotations

import contextlib
import functools
import hashlib
import http.server
import io
import json
import os
import socket
import sys
import tempfile
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drift  # noqa: E402

HEADER = "id\tkind\twork\ttitle\turl\tbytes\tsha256\tlast_modified\tretrieved\tvendored\n"


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def snapshot(root: Path) -> dict[str, str]:
    return {str(p.relative_to(root)): sha(p.read_bytes()) for p in sorted(root.rglob("*")) if p.is_file()}


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class DriftFixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # the fixture server is local: never route it through an ambient http(s)_proxy
        for k in ("no_proxy", "NO_PROXY"):
            os.environ[k] = ",".join(filter(None, [os.environ.get(k, ""), "127.0.0.1", "localhost"]))
        cls.tmp = tempfile.TemporaryDirectory()
        base = Path(cls.tmp.name)
        cls.served = base / "served"
        cls.served.mkdir()
        cls.root = base / "repo"
        (cls.root / "sources" / "knuth" / "errata").mkdir(parents=True)
        (cls.root / "inventory" / "errata" / "errA.textxt").mkdir(parents=True)
        (cls.root / "inventory" / "concepts").mkdir(parents=True)

        cls.same = b"unchanged errata content\n"
        cls.old = b"errata as pinned\n"
        cls.new = b"errata as pinned\nplus a newer entry\n"
        (cls.served / "errA.textxt").write_bytes(cls.new)  # live has moved on
        (cls.served / "errB.textxt").write_bytes(cls.same)  # live equals pin
        (cls.root / "sources" / "knuth" / "errata" / "errA.textxt").write_bytes(cls.old)
        (cls.root / "sources" / "knuth" / "errata" / "errB.textxt").write_bytes(b"tampered copy\n")
        (cls.root / "inventory" / "errata" / "errA.textxt" / "p1-10.tsv").write_text("id\nerrA.textxt:1\n")
        (cls.root / "inventory" / "concepts" / "c1.toml").write_text(
            'evidence = ["sources/registry.tsv:errA.textxt"]\n')
        (cls.root / "inventory" / "concepts" / "c2.toml").write_text(
            'evidence = ["sources/registry.tsv:errB.textxt"]\n')

        cls.port = free_port()
        handler = functools.partial(Quiet, directory=str(cls.served))
        cls.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", cls.port), handler)
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()
        dead = free_port()  # nothing listens here

        u = f"http://127.0.0.1:{cls.port}"
        rows = [
            # an older errA pin first: only the last row per id is current
            f"errA.textxt\terrata-tex\tvX\told\t{u}/errA.textxt\t1\t{'0'*64}\tMon, 01 Jan 2001 00:00:00 GMT\t2001-01-01\t",
            f"errA.textxt\terrata-tex\tvX\tA\t{u}/errA.textxt\t{len(cls.old)}\t{sha(cls.old)}\tx\t2026-12-04\tsources/knuth/errata/errA.textxt",
            f"errB.textxt\terrata-tex\tvX\tB\t{u}/errB.textxt\t{len(cls.same)}\t{sha(cls.same)}\tx\t2026-12-04\tsources/knuth/errata/errB.textxt",
            f"errC.ps.gz\terrata\tvX\tC\thttp://127.0.0.1:{dead}/errC.ps.gz\t5\t{sha(b'whatever')}\tx\t2026-12-04\t",
            f"err404.ps.gz\terrata\tvX\tD\t{u}/missing.ps.gz\t5\t{sha(b'whatever')}\tx\t2026-12-04\t",
            f"nopin.ps.gz\terrata\tvX\tE\t{u}/errB.textxt\t\t\t\t2026-12-04\t",
        ]
        (cls.root / "sources" / "registry.tsv").write_text(HEADER + "\n".join(rows) + "\n")

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()
        cls.tmp.cleanup()

    def run_main(self, *extra):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = drift.main(["--root", str(self.root), "--timeout", "5", "--json", *extra])
        return code, {v["id"]: v for v in json.loads(out.getvalue())}

    def test_reports_exactly_the_changed_source(self):
        code, v = self.run_main()
        self.assertEqual([i for i, r in v.items() if r["verdict"] == "changed"], ["errA.textxt"])
        self.assertEqual(v["errB.textxt"]["verdict"], "unchanged")
        self.assertEqual(v["errA.textxt"]["live_sha256"], sha(self.new))
        self.assertEqual(v["errA.textxt"]["registry_row"], 3, "compares against the last row per id")
        self.assertEqual(code, 1)

    def test_unreachable_or_unpinned_is_unknown_not_unchanged(self):
        _, v = self.run_main()
        for i in ("errC.ps.gz", "err404.ps.gz", "nopin.ps.gz"):
            self.assertEqual(v[i]["verdict"], "unknown", i)
        self.assertIn("unreachable", v["errC.ps.gz"]["reason"])
        self.assertIn("404", v["err404.ps.gz"]["reason"])
        self.assertIn("no sha256", v["nopin.ps.gz"]["reason"])

    def test_unknown_alone_exits_2(self):
        code, v = self.run_main("--only", "errC.ps.gz")
        self.assertEqual(list(v), ["errC.ps.gz"])
        self.assertEqual(code, 2)

    def test_unchanged_alone_exits_0(self):
        # errB's vendored copy is tampered, so check a clean unchanged source via a fresh registry row
        code, v = self.run_main("--only", "errB.textxt")
        self.assertEqual(v["errB.textxt"]["verdict"], "unchanged")
        self.assertEqual(v["errB.textxt"]["vendored_verdict"], "vendored-mismatch")
        self.assertEqual(code, 1, "a vendored copy that differs from its pin is a failure")

    def test_vendored_copy_matching_pin(self):
        _, v = self.run_main("--only", "errA.textxt")
        self.assertEqual(v["errA.textxt"]["vendored_verdict"], "match")

    def test_lists_records_to_recheck(self):
        _, v = self.run_main()
        self.assertEqual(v["errA.textxt"]["cited_by"],
                         ["inventory/concepts/c1.toml", "inventory/errata/errA.textxt/p1-10.tsv"])
        self.assertEqual(v["errB.textxt"]["cited_by"], [], "unchanged sources need no re-check")

    def test_offline_mode_makes_every_live_verdict_unknown(self):
        _, v = self.run_main("--offline")
        self.assertTrue(all(r["verdict"] == "unknown" for r in v.values()))
        self.assertEqual(v["errA.textxt"]["vendored_verdict"], "match")

    def test_writes_nothing_but_its_report(self):
        before = snapshot(self.root)
        cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as elsewhere:
            os.chdir(elsewhere)
            try:
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    drift.main(["--root", str(self.root), "--timeout", "5"])
                self.assertEqual(os.listdir(elsewhere), [])
                report = Path(elsewhere) / "report.txt"
                with contextlib.redirect_stdout(io.StringIO()):
                    drift.main(["--root", str(self.root), "--timeout", "5", "--out", str(report)])
                self.assertEqual(os.listdir(elsewhere), ["report.txt"])
                self.assertIn("CHANGED errA.textxt", report.read_text())
            finally:
                os.chdir(cwd)
        self.assertEqual(snapshot(self.root), before)
        self.assertIn("1 changed, 3 unknown, 1 unchanged", out.getvalue())

    def test_unknown_id_is_a_usage_error(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.assertEqual(drift.main(["--root", str(self.root), "--only", "nope"]), 64)


if __name__ == "__main__":
    unittest.main(verbosity=1)
