use serde_json::Value;
use std::collections::BTreeMap;
use std::env;
use std::error::Error;
use std::fs;

type FoldedStacks = BTreeMap<String, u64>;

fn resolve_name(value: Option<&Value>, strings: &[Value]) -> String {
    match value {
        Some(Value::Number(number)) => {
            if let Some(index) = number.as_u64() {
                if let Some(entry) = strings.get(index as usize) {
                    return entry.as_str().unwrap_or("unknown").to_string();
                }
            }
            number.to_string()
        }
        Some(Value::String(name)) => name.clone(),
        Some(Value::Null) | None => "unknown".to_string(),
        Some(Value::Bool(value)) => {
            if *value { "True".to_string() } else { "False".to_string() }
        }
        Some(other) => other.to_string(),
    }
}

fn walk_flamegraph(
    node: &Value,
    parent: &[String],
    strings: &[Value],
    folded: &mut FoldedStacks,
) -> Result<(), String> {
    if !node.is_object() {
        return Err("Flamegraph nodes must be objects.".to_string());
    }

    let function = node.get("funcname").or_else(|| node.get("name"));
    let function_name = resolve_name(function, strings);

    let mut stack = parent.to_vec();
    stack.push(function_name);

    let self_samples = match node.get("self") {
        None => 0,
        Some(value) => value
            .as_u64()
            .ok_or_else(|| "Node self samples must be non-negative integers.".to_string())?,
    };

    if self_samples > 0 {
        let path = stack.join(";");
        let entry = folded.entry(path).or_insert(0);
        *entry = entry
            .checked_add(self_samples)
            .ok_or_else(|| "Sample count overflow.".to_string())?;
    }

    if let Some(children_value) = node.get("children") {
        let children = children_value
            .as_array()
            .ok_or_else(|| "Flamegraph children must be an array.".to_string())?;

        for child in children {
            walk_flamegraph(child, &stack, strings, folded)?;
        }
    }

    Ok(())
}

fn compile_folded_stacks(snapshot: &Value) -> Result<FoldedStacks, String> {
    let flamegraph = snapshot.get("flamegraph").unwrap_or(snapshot);

    if !flamegraph.is_object() {
        return Err("Snapshot does not contain a valid flamegraph.".to_string());
    }

    let empty_strings = Vec::new();

    let strings = match flamegraph.get("strings") {
        None => &empty_strings,
        Some(value) => value
            .as_array()
            .ok_or_else(|| "Flamegraph strings must be an array.".to_string())?,
    };

    let mut folded = BTreeMap::new();
    walk_flamegraph(flamegraph, &[], strings, &mut folded)?;

    Ok(folded)
}

fn validate_folded(stacks: &FoldedStacks) -> Result<(), String> {
    for path in stacks.keys() {
        if path.trim().is_empty() {
            return Err("Folded-stack paths must be non-empty strings.".to_string());
        }
    }
    Ok(())
}

fn load_folded(
    path: &str,
    snapshot_label: &str,
) -> Result<FoldedStacks, Box<dyn Error>> {
    let contents = fs::read_to_string(path).map_err(|error| {
        std::io::Error::other(format!(
            "Failed to read {} snapshot '{}': {}",
            snapshot_label, path, error
        ))
    })?;

    let json: Value = serde_json::from_str(&contents).map_err(|error| {
        std::io::Error::other(format!(
            "Failed to parse {} snapshot '{}': {}",
            snapshot_label, path, error
        ))
    })?;

    let folded = compile_folded_stacks(&json)
        .map_err(std::io::Error::other)?;

    validate_folded(&folded)
        .map_err(std::io::Error::other)?;

    Ok(folded)
}

fn compare_folded_stacks(
    before: &FoldedStacks,
    after: &FoldedStacks,
) -> Result<String, String> {
    validate_folded(before)?;
    validate_folded(after)?;

    let total_before = before.values().try_fold(0_u64, |total, value| {
        total.checked_add(*value)
            .ok_or_else(|| "Before snapshot sample total overflow.".to_string())
    })?;

    let total_after = after.values().try_fold(0_u64, |total, value| {
        total.checked_add(*value)
            .ok_or_else(|| "After snapshot sample total overflow.".to_string())
    })?;

    let mut output = vec![
        "TachyonPulse Rust Differential Compiler Report".to_string(),
        "=".repeat(49),
        String::new(),
        "FOLDED-STACK ACCOUNTING".to_string(),
        "-".repeat(49),
        format!("Total samples: {} -> {}", total_before, total_after),
        String::new(),
        "STACK-LEVEL DIFFERENCES".to_string(),
        "-".repeat(49),
    ];

    let mut added = 0;
    let mut removed = 0;
    let mut changed = 0;
    let mut unchanged = 0;

    let mut paths: Vec<String> =
        before.keys().chain(after.keys()).cloned().collect();
    paths.sort();
    paths.dedup();

    for path in paths {
        let old = *before.get(&path).unwrap_or(&0);
        let new = *after.get(&path).unwrap_or(&0);

        let status = if !before.contains_key(&path) {
            added += 1;
            "ADDED"
        } else if !after.contains_key(&path) {
            removed += 1;
            "REMOVED"
        } else if old == new {
            unchanged += 1;
            "UNCHANGED"
        } else {
            changed += 1;
            "CHANGED"
        };
          let delta = i128::from(new) - i128::from(old);

        let before_share_raw = if total_before == 0 {
    0.0
} else {
    old as f64 / total_before as f64 * 100.0
};

let after_share_raw = if total_after == 0 {
    0.0
} else {
    new as f64 / total_after as f64 * 100.0
};

let before_share = (before_share_raw * 10_000.0).round() / 10_000.0;
let after_share = (after_share_raw * 10_000.0).round() / 10_000.0;

let share_delta =
    ((after_share_raw - before_share_raw) * 10_000.0).round() / 10_000.0;

        output.push(format!(
            "{:<9} {} | samples: {} -> {} | delta: {:+} | share: {:.4}% -> {:.4}% | share delta: {:+.4} pp",
            status, path, old, new, delta,
            before_share, after_share, share_delta
        ));
    }

    output.push(String::new());
    output.push(format!(
        "SUMMARY: Added={} Removed={} Changed={} Unchanged={}",
        added, removed, changed, unchanged
    ));

    output.push(String::new());
    output.push(
        "NOTE: Sample deltas represent sampled stack contributions, not direct CPU time."
            .to_string(),
    );

    Ok(output.join("\n"))
}

fn run() -> Result<(), Box<dyn Error>> {
    let args: Vec<String> = env::args().collect();

    if args.len() != 3 {
    return Err(
        "Usage: tachyonpulse-rust-differential-compiler <before.json> <after.json>"
            .into(),
    );
}

    let before = load_folded(&args[1], "before")?;
let after = load_folded(&args[2], "after")?;

    let report = compare_folded_stacks(&before, &after)
        .map_err(std::io::Error::other)?;

    println!("{}", report);
    Ok(())
}

fn main() {
    if let Err(error) = run() {
        eprintln!("ERROR: {}", error);
        std::process::exit(1);
    }
}
#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    #[test]
    fn compiles_flamegraph_into_folded_stacks() {
        let snapshot = json!({
            "flamegraph": {
                "strings": ["root", "child"],
                "funcname": 0,
                "self": 2,
                "children": [
                    {
                        "funcname": 1,
                        "self": 3
                    }
                ]
            }
        });

        let folded = compile_folded_stacks(&snapshot).unwrap();

        assert_eq!(folded.get("root"), Some(&2));
        assert_eq!(folded.get("root;child"), Some(&3));
    }

    #[test]
    fn rejects_negative_self_samples() {
        let snapshot = json!({
            "flamegraph": {
                "funcname": "root",
                "self": -1
            }
        });

        let result = compile_folded_stacks(&snapshot);

        assert!(result.is_err());
    }

    #[test]
    fn rejects_non_array_children() {
        let snapshot = json!({
            "flamegraph": {
                "funcname": "root",
                "children": "invalid"
            }
        });

        let result = compile_folded_stacks(&snapshot);

        assert!(result.is_err());
    }

    #[test]
    fn compares_added_removed_changed_and_unchanged_stacks() {
        let before = BTreeMap::from([
            ("same".to_string(), 5),
            ("removed".to_string(), 2),
            ("changed".to_string(), 3),
        ]);

        let after = BTreeMap::from([
            ("same".to_string(), 5),
            ("added".to_string(), 4),
            ("changed".to_string(), 8),
        ]);

        let report = compare_folded_stacks(&before, &after).unwrap();

        assert!(report.contains(
            "SUMMARY: Added=1 Removed=1 Changed=1 Unchanged=1"
        ));
        assert!(report.contains("share delta:"));
    }

    #[test]
    fn handles_zero_sample_totals() {
        let before = BTreeMap::new();
        let after = BTreeMap::new();

        let report = compare_folded_stacks(&before, &after).unwrap();

        assert!(report.contains("Total samples: 0 -> 0"));
        assert!(report.contains(
            "SUMMARY: Added=0 Removed=0 Changed=0 Unchanged=0"
        ));
    }

    #[test]
    fn rejects_sample_total_overflow() {
        let before = BTreeMap::from([
            ("first".to_string(), u64::MAX),
            ("second".to_string(), 1),
        ]);

        let after = BTreeMap::new();

        let result = compare_folded_stacks(&before, &after);

        assert!(result.is_err());
        assert!(result.unwrap_err().contains("overflow"));
    }
}