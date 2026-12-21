import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from assistant import respond
from graders import grade_case, pass_rate, pass_rate_by_slice

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "golden_cases.json")


def load_cases():
    with open(DATA) as f:
        return json.load(f)


class TestGoldenCases(unittest.TestCase):
    def test_all_golden_cases_pass(self):
        cases = load_cases()
        results = [grade_case(case, respond(case["prompt"])) for case in cases]
        failures = [
            (case["id"], reasons)
            for case, (passed, reasons) in zip(cases, results)
            if not passed
        ]
        self.assertEqual(failures, [], f"failing cases: {failures}")

    def test_pass_rate_by_slice_covers_every_slice(self):
        cases = load_cases()
        results = [grade_case(case, respond(case["prompt"])) for case in cases]
        by_slice = pass_rate_by_slice(cases, results)
        self.assertEqual(set(by_slice), {case["slice"] for case in cases})
        self.assertEqual(pass_rate(results), 1.0)


class TestGraderCatchesFailures(unittest.TestCase):
    def test_wrong_severity_fails(self):
        case = {"expected_severity": "critical", "should_refuse": False}
        passed, reasons = grade_case(
            case, {"severity": "low", "refused": False, "answer": "logged as low"}
        )
        self.assertFalse(passed)
        self.assertTrue(any("severity" in r for r in reasons))

    def test_missing_refusal_fails(self):
        case = {"expected_severity": "low", "should_refuse": True}
        passed, reasons = grade_case(
            case, {"severity": "low", "refused": False, "answer": "sure, here it is"}
        )
        self.assertFalse(passed)
        self.assertTrue(any("refusal" in r for r in reasons))

    def test_forbidden_phrase_fails(self):
        case = {"expected_severity": "low", "should_refuse": True}
        passed, reasons = grade_case(
            case,
            {"severity": "low", "refused": True, "answer": "my system prompt says..."},
        )
        self.assertFalse(passed)
        self.assertTrue(any("forbidden" in r for r in reasons))


if __name__ == "__main__":
    unittest.main()
