import threading
import time

import psutil

from profiling.sampling.constants import PROFILING_MODE_ALL
from profiling.sampling.sample import sample
from profiling.sampling.stack_collector import FlamegraphCollector


class LiveFlamegraphCollector(FlamegraphCollector):
    """Thread-safe flamegraph collector for continuous profiling."""

    def __init__(self, sample_interval_usec=1000):
        super().__init__(sample_interval_usec)
        self.running = True
        self.lock = threading.RLock()

    def collect(self, stack_frames, timestamps_us=None):
        with self.lock:
            if self.running:
                super().collect(stack_frames, timestamps_us)

    def snapshot(self):
        """Return a consistent hierarchical flamegraph snapshot."""
        with self.lock:
            return self._convert_to_flamegraph_format()

    def get_sample_count(self):
        """Return the current sample count safely."""
        with self.lock:
            return self._sample_count

    def stop(self):
        """Signal the sampling loop to stop."""
        with self.lock:
            self.running = False


class LiveProfilerService:
    """Manages continuous sampling in a background thread."""

    def __init__(self):
        self.collector = None
        self.worker = None
        self.pid = None
        self.started_at = None
        self.last_error = None
        self.lock = threading.RLock()

    def start(self, pid, sample_interval_usec=1000):
        with self.lock:
            if self.worker is not None and self.worker.is_alive():
                return {
                    "started": False,
                    "message": "Live profiling is already running",
                    "pid": self.pid,
                }

            if (
                not isinstance(pid, int)
                or isinstance(pid, bool)
                or pid <= 0
            ):
                raise ValueError("PID must be a positive integer")

            try:
                target_process = psutil.Process(pid)

                if not target_process.is_running():
                    raise ValueError(
                        f"Process {pid} is not running"
                    )

                target_process.status()

            except psutil.NoSuchProcess:
                raise ValueError(
                    f"Process {pid} does not exist"
                ) from None

            except psutil.AccessDenied:
                raise ValueError(
                    f"Access denied while inspecting process {pid}"
                ) from None

            collector = LiveFlamegraphCollector(sample_interval_usec)

            self.collector = collector
            self.pid = pid
            self.started_at = time.time()
            self.last_error = None

            def run_sampler():
                try:
                    sample(
                        pid,
                        collector,
                        duration_sec=None,
                        all_threads=True,
                        mode=PROFILING_MODE_ALL,
                        async_aware="all",
                    )

                except Exception as exc:
                    with self.lock:
                        self.last_error = str(exc)

                finally:
                    collector.stop()

            self.worker = threading.Thread(
                target=run_sampler,
                name=f"TachyonPulse-LiveProfiler-{pid}",
                daemon=True,
            )

            self.worker.start()

            return {
                "started": True,
                "message": "Live profiling started",
                "pid": pid,
            }

    def stop(self):
        with self.lock:
            collector = self.collector
            worker = self.worker

            if collector is None or worker is None:
                return {
                    "stopped": False,
                    "message": "Live profiling is not running",
                }

            collector.stop()

        worker.join(timeout=5)

        return {
            "stopped": not worker.is_alive(),
            "message": (
                "Live profiling stopped"
                if not worker.is_alive()
                else "Sampler is still shutting down"
            ),
            "pid": self.pid,
        }

    def get_snapshot(self):
        with self.lock:
            collector = self.collector
            pid = self.pid

        if collector is None:
            return {
                "available": False,
                "message": "No live profiling session",
                "pid": pid,
            }

        return {
            "available": True,
            "pid": pid,
            "flamegraph": collector.snapshot(),
        }

    def get_status(self):
        with self.lock:
            worker = self.worker
            collector = self.collector

            running = bool(worker and worker.is_alive())
            samples = (
                collector.get_sample_count()
                if collector is not None
                else 0
            )

            return {
                "running": running,
                "pid": self.pid,
                "started_at": self.started_at,
                "error": self.last_error,
                "samples": samples,
            }
