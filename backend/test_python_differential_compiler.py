import unittest

from backend.app.python_differential_compiler import (
    compile_folded_stacks,
    compare_folded_stacks,
    format_folded_stack_report,
)


def make_snapshot():
    strings = [
        "root",
        "main",
        "worker",
        "sleep",
        "background",
    ]

    return {
        "metadata": {"sample_count": 100},
        "flamegraph": {
            "name": 0,
            "self": 0,
            "strings": strings,
            "children": [
                {
                    "funcname": 1,
                    "self": 0,
                    "children": [
                        {
                            "funcname": 2,
                            "self": 10,
                            "children": [
                                {
                                    "funcname": 3,
                                    "self": 20,
                                    "children": [],
                                }
                            ],
                        },
                        {
                            "funcname": 2,
                            "self": 5,
                            "children": [],
                        },
                        {
                            "funcname": 4,
                            "self": 7,
                            "children": [],
                        },
                    ],
                }
            ],
        },
    }


class PythonDifferentialCompilerTests(unittest.TestCase):

    def test_compiles_folded_stack_paths(self):
        folded = compile_folded_stacks(make_snapshot())

        self.assertEqual(
            folded["root;main;worker;sleep"],
            20,
        )
        self.assertEqual(
            folded["root;main;background"],
            7,
        )

    def test_aggregates_duplicate_stack_paths(self):
        folded = compile_folded_stacks(make_snapshot())

        self.assertEqual(
            folded["root;main;worker"],
            15,
        )

    def test_resolves_string_table_names(self):
        folded = compile_folded_stacks(make_snapshot())

        self.assertIn("root;main;worker;sleep", folded)

    def test_detects_added_stack(self):
        result = compare_folded_stacks(
            {"root;main;worker": 10},
            {
                "root;main;worker": 10,
                "root;main;new_task": 5,
            },
        )

        self.assertEqual(result["added"], 1)

    def test_detects_removed_stack(self):
        result = compare_folded_stacks(
            {
                "root;main;worker": 10,
                "root;main;old_task": 5,
            },
            {"root;main;worker": 10},
        )

        self.assertEqual(result["removed"], 1)

    def test_detects_changed_sample_count(self):
        result = compare_folded_stacks(
            {"root;main;worker": 10},
            {"root;main;worker": 25},
        )

        self.assertEqual(result["changed"], 1)
        self.assertEqual(result["stacks"][0]["sample_delta"], 15)

    def test_detects_unchanged_stack(self):
        result = compare_folded_stacks(
            {"root;main;worker": 10},
            {"root;main;worker": 10},
        )

        self.assertEqual(result["unchanged"], 1)

    def test_generates_readable_report(self):
        result = compare_folded_stacks(
            {"root;main;worker": 10},
            {"root;main;worker": 20},
        )

        report = format_folded_stack_report(result)

        self.assertIn("Python Differential Compiler Report", report)
        self.assertIn("root;main;worker", report)
        self.assertIn("delta: +10", report)

    def test_rejects_negative_sample_counts(self):
        with self.assertRaises(ValueError):
            compare_folded_stacks(
                {"root;main;worker": -1},
                {},
            )


if __name__ == "__main__":
    unittest.main()