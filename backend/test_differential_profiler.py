import unittest

from backend.app.differential_profiler import (
    compare_snapshots,
    format_report,
)


def make_snapshot(functions):
    """Build a small flamegraph snapshot for testing."""
    children = []

    for function, self_samples in functions:
        children.append({
            "name": function,
            "funcname": function,
            "filename": "app.py",
            "module": "app",
            "lineno": 10,
            "value": self_samples,
            "self": self_samples,
            "children": [],
        })

    root = {
        "name": "main",
        "funcname": "main",
        "filename": "app.py",
        "module": "app",
        "lineno": 1,
        "value": sum(item[1] for item in functions),
        "self": 0,
        "children": children,
    }

    return {"flamegraph": {"strings": [], "root": root}}


class TestDifferentialProfiler(unittest.TestCase):

    def test_matching_functions(self):
        before = make_snapshot([("worker", 10)])
        after = make_snapshot([("worker", 10)])

        result = compare_snapshots(before, after)

        worker = next(
            item for item in result["functions"]
            if item["function"] == "worker"
        )

        self.assertEqual(worker["status"], "unchanged")
        self.assertEqual(worker["self_sample_delta"], 0)

    def test_added_function(self):
        before = make_snapshot([("worker", 10)])
        after = make_snapshot([("worker", 10), ("helper", 5)])

        result = compare_snapshots(before, after)

        helper = next(
            item for item in result["functions"]
            if item["function"] == "helper"
        )

        self.assertEqual(helper["status"], "added")
        self.assertEqual(result["added_functions"], 1)

    def test_removed_function(self):
        before = make_snapshot([("worker", 10), ("helper", 5)])
        after = make_snapshot([("worker", 10)])

        result = compare_snapshots(before, after)

        helper = next(
            item for item in result["functions"]
            if item["function"] == "helper"
        )

        self.assertEqual(helper["status"], "removed")
        self.assertEqual(result["removed_functions"], 1)

    def test_changed_function_cost(self):
        before = make_snapshot([("worker", 10), ("helper", 10)])
        after = make_snapshot([("worker", 20), ("helper", 10)])

        result = compare_snapshots(before, after)

        worker = next(
            item for item in result["functions"]
            if item["function"] == "worker"
        )

        self.assertEqual(worker["status"], "changed")
        self.assertEqual(worker["self_sample_delta"], 10)
        self.assertAlmostEqual(
            worker["sample_share_delta_percentage_points"],
            16.6667,
            places=3,
        )

    def test_metadata_sampling_counts(self):
        before = make_snapshot([("worker", 10)])
        after = make_snapshot([("worker", 20)])

        before["metadata"] = {"sample_count": 100}
        after["metadata"] = {"sample_count": 150}

        result = compare_snapshots(before, after)

        self.assertEqual(result["before_metadata_sample_count"], 100)
        self.assertEqual(result["after_metadata_sample_count"], 150)
        self.assertEqual(result["metadata_sample_count_delta"], 50)

    def test_expanded_stack_sample_counts(self):
        before = make_snapshot([("worker", 30)])
        after = make_snapshot([("worker", 90)])

        result = compare_snapshots(before, after)

        self.assertEqual(result["before_expanded_stack_samples"], 30)
        self.assertEqual(result["after_expanded_stack_samples"], 90)
        self.assertEqual(result["expanded_stack_sample_delta"], 60)

    def test_snapshots_without_metadata(self):
        before = make_snapshot([("worker", 10)])
        after = make_snapshot([("worker", 20)])

        result = compare_snapshots(before, after)

        self.assertIsNone(result["before_metadata_sample_count"])
        self.assertIsNone(result["after_metadata_sample_count"])
        self.assertIsNone(result["metadata_sample_count_delta"])

    def test_readable_report(self):
        before = make_snapshot([("worker", 10)])
        after = make_snapshot([("worker", 20)])

        report = format_report(compare_snapshots(before, after))

        self.assertIn("TachyonPulse Differential Profiling Report", report)
        self.assertIn("worker", report)
        self.assertIn("CHANGED", report)
        self.assertIn("REGRESSION ANALYSIS", report)
        self.assertIn("REGRESSION DETAILS", report)

    # Regression classification acceptance tests.

    def test_regression_detection(self):
        before = make_snapshot([
            ("worker", 150),
            ("helper", 150),
        ])
        after = make_snapshot([
            ("worker", 210),
            ("helper", 90),
        ])

        result = compare_snapshots(before, after)

        worker = next(
            item for item in result["functions"]
            if item["function"] == "worker"
        )

        self.assertEqual(worker["regression_status"], "regressed")
        self.assertEqual(result["regressed_functions"], 1)

    def test_improvement_detection(self):
        before = make_snapshot([
            ("worker", 210),
            ("helper", 90),
        ])
        after = make_snapshot([
            ("worker", 150),
            ("helper", 150),
        ])

        result = compare_snapshots(before, after)

        worker = next(
            item for item in result["functions"]
            if item["function"] == "worker"
        )

        self.assertEqual(worker["regression_status"], "improved")
        self.assertEqual(result["improved_functions"], 1)

    def test_no_significant_change_detection(self):
        before = make_snapshot([
            ("worker", 150),
            ("helper", 150),
        ])
        after = make_snapshot([
            ("worker", 150),
            ("helper", 150),
        ])

        result = compare_snapshots(before, after)

        worker = next(
            item for item in result["functions"]
            if item["function"] == "worker"
        )

        self.assertEqual(
            worker["regression_status"],
            "no_significant_change",
        )
        self.assertEqual(
            result["no_significant_change_functions"],
            3,
        )

    def test_low_sample_volume_is_inconclusive(self):
        before = make_snapshot([
            ("worker", 40),
            ("helper", 40),
        ])
        after = make_snapshot([
            ("worker", 70),
            ("helper", 10),
        ])

        result = compare_snapshots(before, after)

        worker = next(
            item for item in result["functions"]
            if item["function"] == "worker"
        )

        self.assertEqual(worker["regression_status"], "inconclusive")
        self.assertEqual(result["inconclusive_functions"], 3)

    def test_added_and_removed_functions_are_inconclusive(self):
        before = make_snapshot([
            ("worker", 150),
            ("helper", 150),
        ])
        after = make_snapshot([
            ("worker", 150),
            ("new_function", 150),
        ])

        result = compare_snapshots(before, after)

        new_function = next(
            item for item in result["functions"]
            if item["function"] == "new_function"
        )

        removed_function = next(
            item for item in result["functions"]
            if item["function"] == "helper"
        )

        self.assertEqual(
            new_function["regression_status"],
            "inconclusive",
        )
        self.assertEqual(
            removed_function["regression_status"],
            "inconclusive",
        )
        self.assertEqual(result["added_functions"], 1)
        self.assertEqual(result["removed_functions"], 1)


if __name__ == "__main__":
    unittest.main()
