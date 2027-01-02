import asyncio
import threading
import time
import unittest

from backend.app.event_loop_watchdog import EventLoopWatchdog


class TestEventLoopWatchdog(unittest.IsolatedAsyncioTestCase):

    async def test_detects_real_event_loop_stall(self):
        callback_called = threading.Event()

        def on_stall():
            callback_called.set()
            return {"captured": True}

        watchdog = EventLoopWatchdog(
            interval_seconds=0.02,
            stall_threshold_seconds=0.15,
            on_stall=on_stall,
        )

        watchdog.start(asyncio.get_running_loop())

        try:
            # Allow the watchdog to schedule its first heartbeat.
            await asyncio.sleep(0.05)

            # Intentionally block the event loop synchronously.
            time.sleep(0.35)

            # Allow the watchdog to observe recovery.
            await asyncio.sleep(0.25)

            status = watchdog.get_status()

            self.assertGreaterEqual(status["total_stalls"], 1)
            self.assertGreaterEqual(status["total_recoveries"], 1)
            self.assertFalse(status["stalled"])
            self.assertTrue(callback_called.is_set())
            self.assertEqual(
                status["last_snapshot"],
                {"captured": True},
            )

        finally:
            watchdog.stop()

    async def test_callback_failure_does_not_crash_watchdog(self):
        def failing_callback():
            raise RuntimeError("Controlled snapshot failure")

        watchdog = EventLoopWatchdog(
            interval_seconds=0.02,
            stall_threshold_seconds=0.15,
            on_stall=failing_callback,
        )

        watchdog.start(asyncio.get_running_loop())

        try:
            await asyncio.sleep(0.05)
            time.sleep(0.35)
            await asyncio.sleep(0.25)

            status = watchdog.get_status()

            self.assertGreaterEqual(status["total_stalls"], 1)
            self.assertIn(
                "Controlled snapshot failure",
                status["last_snapshot_error"],
            )
            self.assertGreaterEqual(
                status["total_recoveries"],
                1,
            )

        finally:
            watchdog.stop()

    async def test_invalid_configuration_is_rejected(self):
        with self.assertRaises(ValueError):
            EventLoopWatchdog(interval_seconds=0)

        with self.assertRaises(ValueError):
            EventLoopWatchdog(stall_threshold_seconds=0)

    async def test_start_requires_running_event_loop(self):
        watchdog = EventLoopWatchdog()

        with self.assertRaises(RuntimeError):
            watchdog.start(None)

    async def test_stop_is_safe_when_not_running(self):
        watchdog = EventLoopWatchdog()

        self.assertFalse(watchdog.stop())

    async def test_status_initial_values(self):
        watchdog = EventLoopWatchdog(
            interval_seconds=0.1,
            stall_threshold_seconds=0.5,
        )

        status = watchdog.get_status()

        self.assertFalse(status["running"])
        self.assertFalse(status["stalled"])
        self.assertEqual(status["total_stalls"], 0)
        self.assertEqual(status["total_recoveries"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
