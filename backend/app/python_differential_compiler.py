"""Compile and compare Python profiling flamegraphs as folded stacks."""

from collections import defaultdict


def _resolve(value, strings):
    """Resolve a flamegraph string-table index."""
    if isinstance(value, int) and not isinstance(value, bool):
        if 0 <= value < len(strings):
            return str(strings[value])
    return str(value) if value is not None else "unknown"


def _get_flamegraph(snapshot):
    """Accept either a saved snapshot or a direct flamegraph."""
    if not isinstance(snapshot, dict):
        raise TypeError("Snapshot must be a dictionary.")

    flamegraph = snapshot.get("flamegraph", snapshot)

    if not isinstance(flamegraph, dict):
        raise ValueError("Snapshot does not contain a valid flamegraph.")

    return flamegraph


def compile_folded_stacks(snapshot):
    """
    Convert a flamegraph into aggregated folded-stack sample counts.

    Each key is a semicolon-separated stack path. Its value is the
    sum of self samples for that exact path.
    """
    flamegraph = _get_flamegraph(snapshot)
    strings = flamegraph.get("strings", [])

    if not isinstance(strings, list):
        raise ValueError("Flamegraph strings must be a list.")

    folded = defaultdict(int)

    def walk(node, parent_stack):
        if not isinstance(node, dict):
            raise ValueError("Flamegraph nodes must be dictionaries.")

        function = node.get("funcname")
        if function is None:
            function = node.get("name", "unknown")

        function_name = _resolve(function, strings)
        stack = parent_stack + [function_name]

        self_samples = node.get("self", 0)

        if (
            isinstance(self_samples, bool)
            or not isinstance(self_samples, int)
            or self_samples < 0
        ):
            raise ValueError("Node self samples must be non-negative integers.")

        if self_samples > 0:
            folded[";".join(stack)] += self_samples

        children = node.get("children", [])

        if not isinstance(children, list):
            raise ValueError("Flamegraph children must be a list.")

        for child in children:
            walk(child, stack)

    walk(flamegraph, [])

    return dict(sorted(folded.items()))


def compare_folded_stacks(before, after):
    """Compare two folded-stack dictionaries."""
    if not isinstance(before, dict) or not isinstance(after, dict):
        raise TypeError("Both folded-stack inputs must be dictionaries.")

    for stacks in (before, after):
        for path, samples in stacks.items():
            if not isinstance(path, str) or not path:
                raise ValueError("Folded-stack paths must be non-empty strings.")
            if (
                isinstance(samples, bool)
                or not isinstance(samples, int)
                or samples < 0
            ):
                raise ValueError("Folded-stack counts must be non-negative integers.")

    total_before = sum(before.values())
    total_after = sum(after.values())

    results = []

    for path in sorted(set(before) | set(after)):
        before_samples = before.get(path, 0)
        after_samples = after.get(path, 0)

        if path not in before:
            status = "added"
        elif path not in after:
            status = "removed"
        elif before_samples == after_samples:
            status = "unchanged"
        else:
            status = "changed"

        before_share = (
            before_samples / total_before * 100 if total_before else 0.0
        )
        after_share = (
            after_samples / total_after * 100 if total_after else 0.0
        )

        results.append({
            "stack": path,
            "status": status,
            "before_samples": before_samples,
            "after_samples": after_samples,
            "sample_delta": after_samples - before_samples,
            "before_sample_share_percent": round(before_share, 4),
            "after_sample_share_percent": round(after_share, 4),
            "sample_share_delta_percentage_points": round(
                after_share - before_share, 4
            ),
        })

    return {
        "before_total_samples": total_before,
        "after_total_samples": total_after,
        "added": sum(item["status"] == "added" for item in results),
        "removed": sum(item["status"] == "removed" for item in results),
        "changed": sum(item["status"] == "changed" for item in results),
        "unchanged": sum(item["status"] == "unchanged" for item in results),
        "stacks": results,
    }


def format_folded_stack_report(comparison):
    """Produce a readable differential folded-stack report."""
    lines = [
        "TachyonPulse Python Differential Compiler Report",
        "=" * 49,
        "",
        "FOLDED-STACK ACCOUNTING",
        "-" * 49,
        (
            f"Total samples: "
            f"{comparison['before_total_samples']} -> "
            f"{comparison['after_total_samples']}"
        ),
        "",
        "STACK SUMMARY",
        "-" * 49,
        f"Added:     {comparison['added']}",
        f"Removed:   {comparison['removed']}",
        f"Changed:   {comparison['changed']}",
        f"Unchanged: {comparison['unchanged']}",
        "",
        "STACK-LEVEL DIFFERENCES",
        "-" * 49,
    ]

    for item in comparison["stacks"]:
        lines.append(
            f"{item['status'].upper():9} "
            f"{item['stack']} | "
            f"samples: {item['before_samples']} -> "
            f"{item['after_samples']} | "
            f"delta: {item['sample_delta']:+}"
        )

    lines.extend([
        "",
        "NOTE: Positive sample deltas indicate increased sampled stack",
        "contributions. They are not direct measurements of CPU time.",
    ])

    return "\n".join(lines)