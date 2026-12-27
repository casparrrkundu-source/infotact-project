import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

from fastapi import HTTPException

from backend.app import main
from backend.app.live_snapshot_storage import LiveSnapshotStorage


class TestLiveSnapshotAPI(unittest.TestCase):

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

        self.status = {
            "running": True,
            "pid": 12345,
            "started_at": 1798308050.5,
            "samples": 100,
            "error": None,
        }

        self.storage_patch = patch.object(
            main, "snapshot_storage", self.storage
        )
        self.storage_patch.start()

        self.profiler_snapshot_patch = patch.object(
            main.live_profiler,
            "get_snapshot",
            return_value=self.snapshot,
        )
        self.profiler_snapshot_patch.start()

        self.profiler_status_patch = patch.object(
            main.live_profiler,
            "get_status",
            return_value=self.status,
        )
        self.profiler_status_patch.start()

    def tearDown(self):
        self.profiler_status_patch.stop()
        self.profiler_snapshot_patch.stop()
        self.storage_patch.stop()
        self.temp_dir.cleanup()

    def test_save_snapshot_endpoint(self):
        result = main.save_live_snapshot()

        self.assertTrue(result["saved"])
        self.assertEqual(result["pid"], 12345)
        self.assertEqual(result["sample_count"], 100)
        self.assertTrue(
            (Path(self.temp_dir.name) / result["file"]).is_file()
        )

    def test_list_snapshots_endpoint(self):
        saved = main.save_live_snapshot()

        result = main.list_live_snapshots()

        self.assertEqual(result["total"], 1)
        self.assertEqual(
            result["snapshots"][0]["snapshot_id"],
            saved["snapshot_id"],
        )

    def test_retrieve_snapshot_endpoint(self):
        saved = main.save_live_snapshot()

        result = main.retrieve_live_snapshot(saved["snapshot_id"])

        self.assertEqual(result["metadata"]["pid"], 12345)
        self.assertEqual(result["flamegraph"], self.flamegraph)

    def test_save_without_active_snapshot_returns_409(self):
        with patch.object(
            main.live_profiler,
            "get_snapshot",
            return_value={"available": False},
        ):
            with self.assertRaises(HTTPException) as context:
                main.save_live_snapshot()

        self.assertEqual(context.exception.status_code, 409)

    def test_invalid_snapshot_id_returns_400(self):
        with self.assertRaises(HTTPException) as context:
            main.retrieve_live_snapshot("../outside")

        self.assertEqual(context.exception.status_code, 400)

    def test_missing_snapshot_returns_404(self):
        missing_id = "snapshot_20261227T120000_000000000000"

        with self.assertRaises(HTTPException) as context:
            main.retrieve_live_snapshot(missing_id)

        self.assertEqual(context.exception.status_code, 404)


if __name__ == "__main__":
    unittest.main(verbosity=2)
