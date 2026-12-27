import json
import re
import uuid

from datetime import datetime, timezone
from pathlib import Path


class LiveSnapshotStorage:
    """Persist and retrieve live flamegraph snapshots as JSON files."""

    def __init__(self, output_dir=None):
        if output_dir is None:
            project_root = Path(__file__).resolve().parents[2]
            output_dir = project_root / "data" / "live_snapshots"

        self.output_dir = Path(output_dir)

    def save_snapshot(
        self,
        snapshot,
        pid,
        started_at=None,
        sample_count=None,
    ):
        if not isinstance(snapshot, dict):
            raise ValueError("Snapshot must be a dictionary")

        if snapshot.get("available") is not True:
            raise ValueError("No available live snapshot to save")

        flamegraph = snapshot.get("flamegraph")

        if not isinstance(flamegraph, dict):
            raise ValueError("Snapshot does not contain valid flamegraph data")

        if not isinstance(pid, int) or isinstance(pid, bool) or pid <= 0:
            raise ValueError("PID must be a positive integer")

        if sample_count is not None:
            if (
                not isinstance(sample_count, int)
                or isinstance(sample_count, bool)
                or sample_count < 0
            ):
                raise ValueError("Sample count must be a non-negative integer")

        captured_at = datetime.now(timezone.utc).isoformat()
        snapshot_id = (
            f"snapshot_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')}_"
            f"{uuid.uuid4().hex[:12]}"
        )

        metadata = {
            "snapshot_id": snapshot_id,
            "pid": pid,
            "captured_at": captured_at,
            "session_started_at": started_at,
            "sample_count": sample_count,
        }

        record = {
            "metadata": metadata,
            "flamegraph": flamegraph,
        }

        self.output_dir.mkdir(parents=True, exist_ok=True)

        destination = self.output_dir / f"{snapshot_id}.json"
        temporary = self.output_dir / f".{snapshot_id}.tmp"

        try:
            with temporary.open("w", encoding="utf-8") as file:
                json.dump(
                    record,
                    file,
                    ensure_ascii=False,
                    separators=(",", ":"),
                )
                file.flush()

            temporary.replace(destination)

        except Exception:
            temporary.unlink(missing_ok=True)
            raise

        return {
            "saved": True,
            **metadata,
            "file": destination.name,
        }

    def get_snapshot(self, snapshot_id):
        if (
            not isinstance(snapshot_id, str)
            or not re.fullmatch(
                r"snapshot_[0-9]{8}T[0-9]{6}_[0-9a-f]{12}",
                snapshot_id,
            )
        ):
            raise ValueError("Invalid snapshot ID")

        path = self.output_dir / f"{snapshot_id}.json"

        if not path.is_file():
            return None

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def list_snapshots(self):
        if not self.output_dir.is_dir():
            return []

        snapshots = []

        for path in self.output_dir.glob("snapshot_*.json"):
            try:
                with path.open("r", encoding="utf-8") as file:
                    record = json.load(file)

                metadata = record.get("metadata", {})

                snapshots.append({
                    **metadata,
                    "file": path.name,
                })

            except (OSError, json.JSONDecodeError, AttributeError):
                continue

        snapshots.sort(
            key=lambda item: item.get("captured_at", ""),
            reverse=True,
        )

        return snapshots
