import copy
import json

from backend.app.differential_profiler import compare_snapshots


snapshot_path = (
    "data/live_snapshots/"
    "snapshot_20261227T131040_951f42804138.json"
)

with open(snapshot_path, encoding="utf-8") as file:
    original = json.load(file)

modified = copy.deepcopy(original)
flamegraph = modified["flamegraph"]
strings = flamegraph["strings"]

removed_nodes = 0


def remove_sleep_nodes(node):
    global removed_nodes

    remaining_children = []

    for child in node.get("children", []):
        index = child.get("funcname")

        if (
            isinstance(index, int)
            and 0 <= index < len(strings)
            and strings[index] == "sleep"
        ):
            removed_nodes += 1
        else:
            remove_sleep_nodes(child)
            remaining_children.append(child)

    node["children"] = remaining_children


remove_sleep_nodes(flamegraph)

result = compare_snapshots(original, modified)

sleep_result = [
    item for item in result["functions"]
    if item["function"] == "sleep"
]

print("SLEEP NODES REMOVED:", removed_nodes)
print("SLEEP RESULT:", sleep_result)
print("REMOVED FUNCTION COUNT:", result["removed_functions"])