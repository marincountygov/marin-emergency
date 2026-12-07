#!/usr/bin/env python3
"""The vendor data check passes the shipped file and names what is wrong in a bad one."""
from __future__ import annotations

from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("check_data", ROOT / "scripts/check-data.py")
assert SPEC and SPEC.loader
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)
DATA = json.loads((ROOT / "data/vendors.json").read_text(encoding="utf-8"))


class VendorDataTests(unittest.TestCase):
    def problems(self, change) -> str:
        data = deepcopy(DATA)
        change(data["@graph"][0])
        return "\n".join(CHECK.check(data))

    def test_shipped_data_passes(self):
        self.assertEqual(CHECK.check(DATA), [])

    def test_shipped_data_covers_the_cases_to_show(self):
        vendors = DATA["@graph"]
        contacts = [c for v in vendors for c in v["contactPoint"]]
        self.assertEqual({k for v in vendors for k in v["keywords"]}, set(CHECK.CATEGORIES))
        self.assertTrue(any(len(v["contactPoint"]) > 1 for v in vendors))
        self.assertTrue(any(len(v["keywords"]) > 1 for v in vendors))
        self.assertTrue(any("telephone" not in c for c in contacts))
        self.assertTrue(any("email" not in c for c in contacts))

    def test_missing_field_is_named(self):
        self.assertIn("missing name", self.problems(lambda v: v.pop("name")))

    def test_real_looking_values_fail(self):
        self.assertIn("email must be at example.com",
                      self.problems(lambda v: v["contactPoint"][0].update(email="person@vendor.com")))
        self.assertIn("email must be at example.com",
                      self.problems(lambda v: v["contactPoint"][0].update(email="person@notexample.com")))
        self.assertIn("telephone must be",
                      self.problems(lambda v: v["contactPoint"][0].update(telephone="+1-415-473-0000")))
        self.assertIn("name must be made up", self.problems(lambda v: v.update(name="Acme Rentals")))

    def test_money_and_unknown_values_fail(self):
        self.assertIn("field not allowed: contractValue", self.problems(lambda v: v.update(contractValue=1)))
        self.assertIn("unknown category", self.problems(lambda v: v.update(keywords=["Other"])))
        self.assertIn("needs a telephone or an email",
                      self.problems(lambda v: v.update(contactPoint=[{"@type": "ContactPoint", "name": "Example Contact"}])))


if __name__ == "__main__":
    unittest.main()
