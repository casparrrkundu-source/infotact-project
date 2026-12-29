"""Compare two TachyonPulse flamegraph snapshots.

Metadata sampling events and expanded flamegraph stack samples are
reported separately because asynchronous stack expansion can produce
multiple logical stacks from one sampling event.

Regression classification uses relative self-sample share changes.
It is a profiling signal, not a direct measurement of CPU execution time.
"""

from collections import defaultdict


# Regression detection configuration.
REGRESSION_THRESHOLD_PERCENTAGE_POINTS = 5.0
MINIMUM_TOTAL_SELF_SAMPLES = 100


def _resolve_string(value, strings):
    """Resolve a flamegraph string-table index safely."""
    if isinstance(value, int) and not isinstance(value, bool):
        if 0 <= value < len(strings):
            return str(strings[value])
        return f"<unknown:{value}>"

    if isinstance(value, str):
        return value

    return "<unknown>"


def _get_flamegraph(snapshot):
    """Accept either a saved snapshot record or a flamegraph dictionary."""
    if not isinstance(snapshot, dict):
        raise ValueError("Snapshot must be a dictionary")

    flamegraph = snapshot.get("flamegraph", snapshot)

    if not isinstance(flamegraph, dict):
        raise ValueError("Snapshot must contain a valid flamegraph")

    return flamegraph


def _get_metadata_sample_count(snapshot):
    """Return metadata sampling events when available."""
    if not isinstance(snapshot, dict):
        return None

    metadata = snapshot.get("metadata", {})

    if not isinstance(metadata, dict):
        return None

    count = metadata.get("sample_count")

    if count is None:
        return None

    if (
        not isinstance(count, int)
        or isinstance(count, bool)
        or count < 0
    ):
        raise ValueError(
            "Metadata sample_count must be a non-negative integer"
        )

    return count


def _collect_functions(snapshot):
    """Aggregate function samples across the flamegraph hierarchy."""
    flamegraph = _get_flamegraph(snapshot)
    strings = flamegraph.get("strings", [])

    if not isinstance(strings, list):
        raise ValueError("Flamegraph strings must be a list")

    functions = defaultdict(
        lambda: {
            "function": "",
            "filename": "",
            "module": "",
            "lineno": 0,
            "inclusive_samples": 0,
            "self_samples": 0,
        }
    )

    visited = set()

    def walk(node):
        if not isinstance(node, dict):
            raise ValueError("Flamegraph nodes must be dictionaries")

        node_id = id(node)

        if node_id in visited:
            raise ValueError("Circular flamegraph structure detected")

        visited.add(node_id)

        func_value = node.get("funcname", node.get("name"))
        function = _resolve_string(func_value, strings)

        filename = _resolve_string(node.get("filename"), strings)
        module = _resolve_string(node.get("module"), strings)

        lineno = node.get("lineno", 0)

        if not isinstance(lineno, int) or isinstance(lineno, bool):
            lineno = 0

        if (
            function != "<unknown>"
            and not function.startswith("<unknown:")
        ):
            key = (filename, lineno, module, function)

            record = functions[key]
            record["function"] = function
            record["filename"] = filename
            record["module"] = module
            record["lineno"] = lineno

            inclusive = node.get("value", 0)
            self_samples = node.get("self", 0)

            if (
                not isinstance(inclusive, int)
                or isinstance(inclusive, bool)
                or inclusive < 0
                or not isinstance(self_samples, int)
                or isinstance(self_samples, bool)
                or self_samples < 0
            ):
                raise ValueError(
                    "Sample counts must be non-negative integers"
                )

            record["inclusive_samples"] += inclusive
            record["self_samples"] += self_samples

        children = node.get("children", [])

        if not isinstance(children, list):
            raise ValueError("Flamegraph children must be a list")

        for child in children:
            walk(child)

        visited.remove(node_id)

    root = flamegraph.get("root", flamegraph)
    walk(root)

    return dict(functions)


def _classify_regression(
    before_share,
    after_share,
    before_total,
    after_total,
    status,
):
    """Classify changes using conservative sample-share thresholds.

    Added and removed functions are inconclusive because they do not
    have matching measurements in both snapshots.

    Insufficient total self-sample volume is also inconclusive.

    The classification measures relative sample-share movement,
    not independently measured CPU execution time.
    """

    if status in ("added", "removed"):
        return "inconclusive"

    if (
        before_total < MINIMUM_TOTAL_SELF_SAMPLES
        or after_total < MINIMUM_TOTAL_SELF_SAMPLES
    ):
        return "inconclusive"

    delta = after_share - before_share

    if delta >= REGRESSION_THRESHOLD_PERCENTAGE_POINTS:
        return "regressed"

    if delta <= -REGRESSION_THRESHOLD_PERCENTAGE_POINTS:
        return "improved"

    return "no_significant_change"


def compare_snapshots(before_snapshot, after_snapshot):
    """Compare function samples and classify regression signals."""
    before = _collect_functions(before_snapshot)
    after = _collect_functions(after_snapshot)

    before_total = sum(
        item["self_samples"] for item in before.values()
    )

    after_total = sum(
        item["self_samples"] for item in after.values()
    )

    before_flamegraph = _get_flamegraph(before_snapshot)
    after_flamegraph = _get_flamegraph(after_snapshot)

    before_root = before_flamegraph.get("root", before_flamegraph)
    after_root = after_flamegraph.get("root", after_flamegraph)

    before_metadata_count = _get_metadata_sample_count(before_snapshot)
    after_metadata_count = _get_metadata_sample_count(after_snapshot)

    before_expanded_count = before_root.get("value", 0)
    after_expanded_count = after_root.get("value", 0)

    results = []

    for key in sorted(set(before) | set(after)):
        old = before.get(key)
        new = after.get(key)

        old_inclusive = old["inclusive_samples"] if old else 0
        new_inclusive = new["inclusive_samples"] if new else 0

        old_self = old["self_samples"] if old else 0
        new_self = new["self_samples"] if new else 0

        old_share = (
            old_self / before_total * 100
            if before_total
            else 0.0
        )

        new_share = (
            new_self / after_total * 100
            if after_total
            else 0.0
        )

        if old is None:
            status = "added"
        elif new is None:
            status = "removed"
        elif (
            old_inclusive != new_inclusive
            or old_self != new_self
        ):
            status = "changed"
        else:
            status = "unchanged"

        regression_status = _classify_regression(
            before_share=old_share,
            after_share=new_share,
            before_total=before_total,
            after_total=after_total,
            status=status,
        )

        details = new or old

        results.append({
            "function": details["function"],
            "filename": details["filename"],
            "module": details["module"],
            "lineno": details["lineno"],
            "status": status,
            "regression_status": regression_status,
            "before_inclusive_samples": old_inclusive,
            "after_inclusive_samples": new_inclusive,
            "inclusive_sample_delta": (
                new_inclusive - old_inclusive
            ),
            "before_self_samples": old_self,
            "after_self_samples": new_self,
            "self_sample_delta": new_self - old_self,
            "before_sample_share_percent": round(old_share, 4),
            "after_sample_share_percent": round(new_share, 4),
            "sample_share_delta_percentage_points": round(
                new_share - old_share,
                4,
            ),
        })

    results.sort(
        key=lambda item: abs(item["self_sample_delta"]),
        reverse=True,
    )

    regression_counts = {
        "regressed_functions": sum(
            item["regression_status"] == "regressed"
            for item in results
        ),
        "improved_functions": sum(
            item["regression_status"] == "improved"
            for item in results
        ),
        "no_significant_change_functions": sum(
            item["regression_status"] == "no_significant_change"
            for item in results
        ),
        "inconclusive_functions": sum(
            item["regression_status"] == "inconclusive"
            for item in results
        ),
    }

    return {
        "before_metadata_sample_count": before_metadata_count,
        "after_metadata_sample_count": after_metadata_count,
        "metadata_sample_count_delta": (
            after_metadata_count - before_metadata_count
            if before_metadata_count is not None
            and after_metadata_count is not None
            else None
        ),
        "before_expanded_stack_samples": before_expanded_count,
        "after_expanded_stack_samples": after_expanded_count,
        "expanded_stack_sample_delta": (
            after_expanded_count - before_expanded_count
        ),
        "total_functions_before": len(before),
        "total_functions_after": len(after),
        "before_total_self_samples": before_total,
        "after_total_self_samples": after_total,
        "added_functions": sum(
            item["status"] == "added" for item in results
        ),
        "removed_functions": sum(
            item["status"] == "removed" for item in results
        ),
        "changed_functions": sum(
            item["status"] == "changed" for item in results
        ),
        "unchanged_functions": sum(
            item["status"] == "unchanged" for item in results
        ),
        **regression_counts,
        "functions": results,
    }


def format_report(comparison):
    """Return a readable differential profiling report."""
    lines = [
        "TachyonPulse Differential Profiling Report",
        "=" * 46,
        "",
        "SAMPLING ACCOUNTING",
        "-" * 46,
        (
            f"Metadata sampling events: "
            f"{comparison['before_metadata_sample_count']} -> "
            f"{comparison['after_metadata_sample_count']}"
        ),
        (
            f"Expanded stack samples:   "
            f"{comparison['before_expanded_stack_samples']} -> "
            f"{comparison['after_expanded_stack_samples']}"
        ),
        (
            f"Metadata event delta: "
            f"{comparison['metadata_sample_count_delta']}"
        ),
        (
            f"Expanded stack delta: "
            f"{comparison['expanded_stack_sample_delta']}"
        ),
        "",
        "FUNCTION SUMMARY",
        "-" * 46,
        f"Functions before: {comparison['total_functions_before']}",
        f"Functions after:  {comparison['total_functions_after']}",
        f"Added:            {comparison['added_functions']}",
        f"Removed:          {comparison['removed_functions']}",
        f"Changed:          {comparison['changed_functions']}",
        f"Unchanged:        {comparison['unchanged_functions']}",
        "",
        "FUNCTION-LEVEL CHANGES",
        "-" * 46,
    ]

    for item in comparison["functions"]:
        lines.append(
            f"{item['status'].upper():9} "
            f"{item['function']} | "
            f"self samples: {item['before_self_samples']} -> "
            f"{item['after_self_samples']} | "
            f"sample-share change: "
            f"{item['sample_share_delta_percentage_points']:+.4f} pp"
        )

    lines.extend([
        "",
        "REGRESSION ANALYSIS",
        "-" * 46,
        f"Regressed: {comparison['regressed_functions']}",
        f"Improved: {comparison['improved_functions']}",
        (
            "No significant change: "
            f"{comparison['no_significant_change_functions']}"
        ),
        f"Inconclusive: {comparison['inconclusive_functions']}",
        "",
        "REGRESSION DETAILS",
        "-" * 46,
    ])

    for item in comparison["functions"]:
        lines.append(
            f"REGRESSION {item['regression_status'].upper():22} "
            f"{item['function']} | "
            f"sample-share change: "
            f"{item['sample_share_delta_percentage_points']:+.4f} pp"
        )

    lines.extend([
        "",
        "NOTE: Metadata sampling events and expanded stack samples",
        "are different measurements. Async task expansion may produce",
        "multiple logical stack contributions from one sampling event.",
        "Sample-share changes are percentage-point differences, not",
        "direct measurements of CPU time.",
        (
            f"Regression threshold: "
            f"{REGRESSION_THRESHOLD_PERCENTAGE_POINTS:.1f} percentage points."
        ),
        (
            f"Minimum total self samples per snapshot: "
            f"{MINIMUM_TOTAL_SELF_SAMPLES}."
        ),
    ])

    return "\n".join(lines)
