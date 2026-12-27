import json
import tempfile
import unittest

from pathlib import Path

from backend.app.live_snapshot_storage import LiveSnapshotStorage


class TestLiveSnapshotStorage(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.storage = LiveSnapshotStorage(self.temp_dir.name)

        self.flamegraph = {
            "strings": ["main", "worker"],
            "threads": [],
            "root": {"name": 0, "value": 10},
        }

        self.snapshot = {
            "available": True,
            "pid": 12345,
            "flamegraph": self.flamegraph,
        }

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_save_snapshot(self):
        result = self.storage.save_snapshot(
            self.snapshot,
            pid=12345,
            started_at=1798308050.5,
            sample_count=100,
        )

        self.assertTrue(result["saved"])
        self.assertEqual(result["pid"], 12345)
        self.assertEqual(result["sample_count"], 100)

        saved_file = Path(self.temp_dir.name) / result["file"]
        self.assertTrue(saved_file.is_file())

    def test_retrieve_saved_snapshot(self):
        result = self.storage.save_snapshot(
            self.snapshot,
            pid=12345,
            sample_count=100,
        )

        retrieved = self.storage.get_snapshot(result["snapshot_id"])

        self.assertEqual(retrieved["metadata"]["pid"], 12345)
        self.assertEqual(retrieved["flamegraph"], self.flamegraph)

    def test_list_snapshots(self):
        self.storage.save_snapshot(
            self.snapshot,
            pid=12345,
            sample_count=100,
        )

        snapshots = self.storage.list_snapshots()

        self.assertEqual(len(snapshots), 1)
        self.assertEqual(snapshots[0]["pid"], 12345)

    def test_missing_snapshot(self):
        result = self.storage.get_snapshot(
            "snapshot_20261227T120000_000000000000"
        )

        self.assertIsNone(result)

    def test_invalid_snapshot_id(self):
        with self.assertRaises(ValueError):
            self.storage.get_snapshot("../outside")

    def test_reject_unavailable_snapshot(self):
        with self.assertRaises(ValueError):
            self.storage.save_snapshot(
                {"available": False},
                pid=12345,
            )

    def test_reject_invalid_pid(self):
        with self.assertRaises(ValueError):
            self.storage.save_snapshot(
                self.snapshot,
                pid=-1,
            )

    def test_saved_json_is_valid(self):
        result = self.storage.save_snapshot(
            self.snapshot,
            pid=12345,
            sample_count=100,
        )

        saved_file = Path(self.temp_dir.name) / result["file"]

        with saved_file.open("r", encoding="utf-8") as file:
            record = json.load(file)

        self.assertIn("metadata", record)
        self.assertIn("flamegraph", record)


if __name__ == "__main__":
    unittest.main(verbosity=2)
