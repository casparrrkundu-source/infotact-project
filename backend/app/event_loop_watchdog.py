import threading
import time
from datetime import datetime


class EventLoopWatchdog:
    """Monitor event-loop responsiveness from an independent thread."""

    def __init__(
        self,
        interval_seconds=0.1,
        stall_threshold_seconds=0.5,
        on_stall=None,
    ):
        if interval_seconds <= 0:
            raise ValueError("interval_seconds must be greater than zero.")

        if stall_threshold_seconds <= 0:
            raise ValueError(
                "stall_threshold_seconds must be greater than zero."
            )

        self.interval_seconds = interval_seconds
        self.stall_threshold_seconds = stall_threshold_seconds
        self.on_stall = on_stall

        self._loop = None
        self._thread = None
        self._stop_event = threading.Event()
        self._heartbeat_event = threading.Event()
        self._lock = threading.Lock()

        self._running = False
        self._stalled = False
        self._last_heartbeat_at = None
        self._last_stall_at = None
        self._last_recovery_at = None
        self._last_snapshot = None
        self._last_snapshot_error = None

        self._total_stalls = 0
        self._total_recoveries = 0

    def start(self, loop):
        """Start monitoring a running asyncio event loop."""
        if loop is None or not loop.is_running():
            raise RuntimeError("A running asyncio event loop is required.")

        with self._lock:
            if self._running:
                return False

            self._loop = loop
            self._stop_event.clear()
            self._heartbeat_event.clear()
            self._running = True

            self._thread = threading.Thread(
                target=self._monitor_loop,
                name="TachyonPulse-EventLoopWatchdog",
                daemon=True,
            )

            self._thread.start()

        return True

    def stop(self):
        """Stop the watchdog thread safely."""
        with self._lock:
            if not self._running:
                return False

            self._stop_event.set()
            self._heartbeat_event.set()
            thread = self._thread

        if thread is not None:
            thread.join(timeout=2)

        return True

    def _schedule_heartbeat(self):
        """Schedule a heartbeat callback on the monitored event loop."""
        try:
            self._loop.call_soon_threadsafe(
                self._heartbeat_event.set
            )
            return True

        except RuntimeError:
            return False

    def _monitor_loop(self):
        """Monitor heartbeat delays independently of the event loop."""
        try:
            while not self._stop_event.is_set():

                self._heartbeat_event.clear()

                if not self._schedule_heartbeat():
                    break

                responsive = self._heartbeat_event.wait(
                    timeout=self.stall_threshold_seconds
                )

                if self._stop_event.is_set():
                    break

                if responsive:
                    with self._lock:
                        self._last_heartbeat_at = (
                            datetime.now().astimezone().isoformat()
                        )

                    self._stop_event.wait(self.interval_seconds)
                    continue

                self._record_stall()

                self._capture_snapshot()

                # Wait for the event loop to respond before starting
                # another monitoring cycle.
                while not self._stop_event.is_set():

                    if self._heartbeat_event.wait(timeout=0.1):
                        break

                if self._stop_event.is_set():
                    break

                self._record_recovery()

                self._stop_event.wait(self.interval_seconds)

        finally:
            with self._lock:
                self._running = False

    def _record_stall(self):
        """Record a newly detected event-loop stall."""
        with self._lock:
            self._stalled = True
            self._last_stall_at = (
                datetime.now().astimezone().isoformat()
            )
            self._total_stalls += 1
            self._last_snapshot = None
            self._last_snapshot_error = None

    def _capture_snapshot(self):
        """Invoke the diagnostic snapshot callback safely."""
        if self.on_stall is None:
            return

        try:
            result = self.on_stall()

            with self._lock:
                self._last_snapshot = result

        except Exception as exc:
            with self._lock:
                self._last_snapshot_error = (
                    f"{type(exc).__name__}: {exc}"
                )

    def _record_recovery(self):
        """Record that the event loop has resumed responding."""
        with self._lock:
            self._stalled = False
            self._last_recovery_at = (
                datetime.now().astimezone().isoformat()
            )
            self._total_recoveries += 1
            self._last_heartbeat_at = self._last_recovery_at

    def get_status(self):
        """Return a thread-safe watchdog status snapshot."""
        with self._lock:
            return {
                "running": self._running,
                "stalled": self._stalled,
                "interval_seconds": self.interval_seconds,
                "stall_threshold_seconds": (
                    self.stall_threshold_seconds
                ),
                "last_heartbeat_at": self._last_heartbeat_at,
                "last_stall_at": self._last_stall_at,
                "last_recovery_at": self._last_recovery_at,
                "total_stalls": self._total_stalls,
                "total_recoveries": self._total_recoveries,
                "last_snapshot": self._last_snapshot,
                "last_snapshot_error": self._last_snapshot_error,
            }
