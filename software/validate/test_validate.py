#!/usr/bin/env python3
"""Tests for validate.py: the frozen stop test of the inventory-validator claim.

PASS iff it accepts every schema example and the integrated records, and rejects one fixture per
rule with a message naming the file and rule.

    python3 software/validate/test_validate.py
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE))
import validate  # noqa: E402

README = (REPO / "inventory" / "README.md").read_text(encoding="utf-8")
TOML_BLOCKS = re.findall(r"```toml\n(.*?)```", README, re.S)
UNIT_EXAMPLE = next(b for b in TOML_BLOCKS if b.startswith('id = "v4f5:7.2.2.1"'))
CONCEPT_EXAMPLE = next(b for b in TOML_BLOCKS if b.startswith('id = "dancing-links"'))
CONTENT_EXAMPLE = next(b for b in TOML_BLOCKS if b.startswith("content = ["))
ERRATA_HEADER = re.search(r"```\n(id\tprinted_key\t[^\n]*)\n```", README).group(1)
PEOPLE_EXAMPLE = re.search(r"```\n(id\tlabel\twikidata\t.*?)```", README, re.S).group(1)
# the concept example attributes dancing links to a person the README's registry example omits
PEOPLE_EXTRA = "person:h-hitotumatu\tH. Hitotumatu\tunknown\tunknown\tno item found\n"

ERRATUM = "\t".join([
    "err4f7.textxt:57", r"\bugonpage 4f7.23 line $-11$ (26.01.31)", "bug", "2026-01-31", "v4f7",
    "23", "line -11", "v4f7:7.2.2.3", "v4f7:p23:l-11", "math", "dancing-links", "pending",
    "observed", "Corrects an index in a formula.",
])
EXERCISES = (
    "item\tn\tpage\tstanding\tevidence\n"
    "v4f5:7.2.2.1:ex-1\t1\t70\tobserved\tsources/registry.tsv:x p.70\n"
)


def stub_concept(cid: str) -> str:
    return (
        f'id = "{cid}"\nlabel = "{cid}"\naliases = []\ntype = "technique"\nsummary = "stub"\n'
        'defined_in = []\noccurs_in = []\nrelations = []\nfacets = []\nmerged_into = ""\n'
    )


class Fixture:
    """A minimal inventory built from the README's own examples."""

    def __init__(self):
        self.root = Path(tempfile.mkdtemp(prefix="inv-validate-"))
        inv = self.root / "inventory"
        self.unit = inv / "units" / "v4f5" / "7.2.2.1.toml"
        self.concept = inv / "concepts" / "dancing-links.toml"
        self.errata = inv / "errata" / "err4f7.textxt" / "p1-40.tsv"
        self.exercises = inv / "units" / "v4f5" / "7.2.2.1.exercises.tsv"
        self.people = inv / "vocabularies" / "people" / "people.tsv"
        for p in (self.unit, self.concept, self.errata, self.people):
            p.parent.mkdir(parents=True, exist_ok=True)
        self.unit.write_text(UNIT_EXAMPLE, encoding="utf-8")
        self.concept.write_text(CONCEPT_EXAMPLE + "\n" + CONTENT_EXAMPLE, encoding="utf-8")
        self.errata.write_text(ERRATA_HEADER + "\n" + ERRATUM + "\n", encoding="utf-8")
        self.exercises.write_text(EXERCISES, encoding="utf-8")
        self.people.write_text(PEOPLE_EXAMPLE + PEOPLE_EXTRA, encoding="utf-8")
        # the examples refer to concepts the README does not spell out; give them records
        for cid in ("reversible-deletion", "exact-cover-problem", "doubly-linked-list",
                    "backtracking", "algorithm-7-2-2-1x"):
            (inv / "concepts" / f"{cid}.toml").write_text(stub_concept(cid), encoding="utf-8")
        # the unit's lists and the concepts' locators must agree (rule inverse)
        self.edit(inv / "concepts" / "algorithm-7-2-2-1x.toml", "defined_in = []", 'defined_in = ["v4f5:7.2.2.1"]')
        for cid in ("doubly-linked-list", "backtracking"):
            self.edit(inv / "concepts" / f"{cid}.toml", "occurs_in = []", 'occurs_in = ["v4f5:7.2.2.1"]')

    def edit(self, path: Path, old: str, new: str) -> None:
        text = path.read_text(encoding="utf-8")
        assert old in text, (old, path)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def problems(self):
        return validate.Inventory(self.root).run()

    def close(self):
        shutil.rmtree(self.root, ignore_errors=True)


class SchemaExamples(unittest.TestCase):
    def test_readme_examples_are_found(self):
        self.assertIn("standing", UNIT_EXAMPLE)
        self.assertIn("facets", CONCEPT_EXAMPLE)
        self.assertTrue(ERRATA_HEADER.split("\t") == validate.ERRATA_COLUMNS)
        self.assertEqual(PEOPLE_EXAMPLE.splitlines()[0].split("\t"), validate.PEOPLE_COLUMNS)

    def test_accepts_every_schema_example(self):
        fx = Fixture()
        try:
            self.assertEqual(fx.problems(), [])
        finally:
            fx.close()


class IntegratedRecords(unittest.TestCase):
    def test_accepts_integrated_records_with_baseline(self):
        out = subprocess.run([sys.executable, str(HERE / "validate.py")], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        self.assertNotIn("stale baseline row", out.stdout)

    def test_baseline_holds_only_reference_debt(self):
        rules = {r for _, r, _ in validate.read_baseline(HERE / "baseline.tsv")}
        self.assertLessEqual(rules, {"concept-ref", "unit-ref"})


# One fixture per rule: (rule, file attribute, old text, new text).
BREAKS = [
    ("parse", "concept", 'label = "Dancing links"', 'label = "Dancing links'),
    ("parse", "errata", "\tpending\t", "\t"),
    ("required", "concept", 'label = "Dancing links"\n', ""),
    ("field-type", "unit", 'defines = ["dancing-links"', 'defines = "dancing-links"  #'),
    ("id", "concept", 'id = "dancing-links"', 'id = "dancing-linkz"'),
    ("vocabulary", "concept", 'type = "technique"', 'type = "gadget"'),
    ("vocabulary", "concept", 'rel = "implements"', 'rel = "likes"'),
    ("vocabulary", "concept", 'match = "broadMatch"', 'match = "sortaMatch"'),
    ("vocabulary", "concept", 'kind = "theorem"', 'kind = "anecdote"'),
    ("vocabulary", "unit", 'standing = "observed"', 'standing = "certain"'),
    ("vocabulary", "errata", "\tbug\t", "\terror\t"),
    ("vocabulary", "errata", "\tmath\t", "\tmaths\t"),
    ("date", "errata", "2026-01-31", "26.01.31"),
    ("locator", "concept", 'defined_in = ["v4f5:7.2.2.1"]', 'defined_in = ["Section 7.2.2.1"]'),
    ("locator", "errata", "\tv4f7\t23\t", "\tv4f6\t23\t"),
    ("unit-ref", "concept", 'defined_in = ["v4f5:7.2.2.1"]', 'defined_in = ["v4f5:7.2.2.9"]'),
    ("concept-ref", "concept", 'to = "exact-cover-problem"', 'to = "exact-covering"'),
    ("concept-ref", "errata", "\tdancing-links\t", "\tdancing-linkage\t"),
    ("inverse", "unit", 'uses = ["doubly-linked-list", "backtracking"]', 'uses = ["doubly-linked-list"]'),
    ("inverse", "unit", 'defines = ["dancing-links", "algorithm-7-2-2-1x"]', 'defines = ["dancing-links", "algorithm-7-2-2-1x", "backtracking"]'),
    ("person", "concept", 'rel = "attributed-to"', 'rel = "applied-to"'),
    ("person", "concept", 'rel = "applied-to", to = "exact-cover-problem"', 'rel = "attributed-to", to = "exact-cover-problem"'),
    ("person", "people", "\tQ92638\tobserved", "\tunknown\tobserved"),
    ("person", "people", "\tQ92638\t", "\t92638\t"),
    ("person", "people", "", "person:r-tarjan\tRobert Tarjan\tQ92638\tobserved\tsame item twice\n"),
    ("person-ref", "concept", '"person:h-hitotumatu"', '"person:h-hitotsumatsu"'),
    ("concept-ref", "concept", 'to = "exact-cover-problem"', 'to = "mathworld:ExactCoverProblem"'),
    ("lineage", "unit", 'incorporated_into = "v4b:7.2.2.1"', 'incorporated_into = "none"'),
    ("lineage", "unit", 'incorporated_into = "v4b:7.2.2.1"', 'incorporated_into = ""'),
    ("lineage", "unit", 'incorporated_into = "v4b:7.2.2.1"', 'incorporated_into = "v4b:7.2.2.1"\ndraft_predecessor = "pf5c:7.2.2.1"'),
    ("duplicate-id", "exercises", "", "v4f5:7.2.2.1:ex-1\t1\t70\tobserved\tsources/registry.tsv:x p.70\n"),
]


class OneFixturePerRule(unittest.TestCase):
    def test_every_rule_has_a_fixture(self):
        documented = set(re.findall(r"^([a-z-]+) {2,}", validate.__doc__, re.M))
        self.assertEqual(documented, {b[0] for b in BREAKS})

    def test_each_break_is_rejected_naming_file_and_rule(self):
        for rule, attr, old, new in BREAKS:
            with self.subTest(rule=rule, new=new):
                fx = Fixture()
                try:
                    path = getattr(fx, attr)
                    if old:
                        fx.edit(path, old, new)
                    else:
                        with path.open("a", encoding="utf-8") as fh:
                            fh.write(new)
                    problems = fx.problems()
                    rel = path.relative_to(fx.root).as_posix()
                    self.assertIn((rel, rule), {(p, r) for p, r, _ in problems}, problems)
                    out = subprocess.run(
                        [sys.executable, str(HERE / "validate.py"), "--root", str(fx.root), "--no-baseline"],
                        capture_output=True, text=True,
                    )
                    self.assertEqual(out.returncode, 1)
                    self.assertIn(f"{rel}: {rule}: ", out.stdout)
                finally:
                    fx.close()

    def test_duplicate_concept_id_across_files(self):
        fx = Fixture()
        try:
            dup = fx.concept.parent / "dancing-links-copy.toml"
            dup.write_text(fx.concept.read_text(encoding="utf-8"), encoding="utf-8")
            dups = [(p, d) for p, r, d in fx.problems() if r == "duplicate-id"]
            self.assertEqual(len(dups), 1, dups)
            self.assertIn("'dancing-links'", dups[0][1])
        finally:
            fx.close()


class Ratchet(unittest.TestCase):
    def test_baseline_accepts_known_and_reports_stale(self):
        fx = Fixture()
        try:
            fx.edit(fx.concept, 'to = "exact-cover-problem"', 'to = "exact-covering"')
            base = fx.root / "baseline.tsv"
            validate.write_baseline(base, fx.problems())
            run = lambda: subprocess.run(  # noqa: E731
                [sys.executable, str(HERE / "validate.py"), "--root", str(fx.root), "--baseline", str(base)],
                capture_output=True, text=True,
            )
            self.assertEqual(run().returncode, 0)
            fx.edit(fx.concept, 'to = "exact-covering"', 'to = "exact-cover-problem"')
            out = run()
            self.assertEqual(out.returncode, 0)
            self.assertIn("stale baseline row", out.stdout)
            fx.edit(fx.concept, 'type = "technique"', 'type = "gadget"')
            self.assertEqual(run().returncode, 1)
        finally:
            fx.close()


if __name__ == "__main__":
    unittest.main(verbosity=1)
