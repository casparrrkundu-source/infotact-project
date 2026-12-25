import io
import psutil
from datetime import datetime
from pathlib import Path

from profiling.sampling.sample import dump_stack
from profiling.sampling.dump import print_stack_dump
from profiling.sampling.constants import (
    PROFILING_MODE_ALL,
    PROFILING_MODE_WALL,
)


class DiagnosticSnapshotManager:
    """Capture and save thread and asyncio stack snapshots."""

    def __init__(self, output_dir="evidence/diagnostic_snapshots"):
        self.output_dir = Path(output_dir)

    def capture(self, pid):
        """Capture thread and async snapshots from a running process."""

        if not isinstance(pid, int) or pid <= 0:
            raise ValueError("PID must be a positive integer.")

        if not self._is_process_running(pid):
            raise ProcessLookupError(
                f"Process {pid} is not running."
            )

        self.output_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().astimezone().strftime(
            "%Y%m%d_%H%M%S"
        )

        results = {
            "pid": pid,
            "timestamp": timestamp,
            "thread_snapshot": None,
            "async_snapshot": None,
            "errors": [],
        }

        captures = (
            (
                "thread_snapshot",
                "threads",
                {
                    "all_threads": True,
                    "mode": PROFILING_MODE_ALL,
                },
            ),
            (
                "async_snapshot",
                "async_tasks",
                {
                    "mode": PROFILING_MODE_WALL,
                    "async_aware": "all",
                },
            ),
        )

        for result_key, filename_prefix, options in captures:
            try:
                stack_frames = dump_stack(pid, **options)

                output = io.StringIO()

                print_stack_dump(
                    stack_frames,
                    pid=pid,
                    file=output,
                    colorize=False,
                )

                filename = (
                    f"{filename_prefix}_{pid}_{timestamp}.txt"
                )

                output_path = self.output_dir / filename

                output_path.write_text(
                    output.getvalue(),
                    encoding="utf-8",
                )

                results[result_key] = str(output_path)

            except (
                ProcessLookupError,
                OSError,
                RuntimeError,
            ) as exc:
                results["errors"].append(
                    f"{filename_prefix}: {exc}"
                )

        metadata_path = (
            self.output_dir
            / f"snapshot_metadata_{pid}_{timestamp}.txt"
        )

        metadata_lines = [
            f"PID: {pid}",
            f"Timestamp: {timestamp}",
            f"Thread snapshot: {results['thread_snapshot']}",
            f"Async snapshot: {results['async_snapshot']}",
            f"Errors: {results['errors']}",
        ]

        metadata_path.write_text(
            "\n".join(metadata_lines) + "\n",
            encoding="utf-8",
        )

        results["metadata"] = str(metadata_path)

        return results

    @staticmethod
    def _is_process_running(pid):
        """Check whether a process exists using psutil."""

        try:
            process = psutil.Process(pid)
            return process.is_running()

        except psutil.NoSuchProcess:
            return False

        except psutil.AccessDenied:
            return True