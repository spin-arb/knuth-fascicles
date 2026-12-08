#!/usr/bin/env python3
"""Run the #178 checks (a)-(d) (research/inventory/printed-pf5-pf6-concept-locators/tools/checks.py,
imported unchanged) over this investigation's data/locators.tsv. Usage (repository root): checks.py OUT_TSV"""
import importlib.util, sys
spec = importlib.util.spec_from_file_location("checks", "research/inventory/printed-pf5-pf6-concept-locators/tools/checks.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.HERE = "research/inventory/printed-pf5-pf6-draft-unknowns"
m.main()
