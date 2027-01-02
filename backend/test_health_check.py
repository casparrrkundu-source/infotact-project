import asyncio
import unittest
from unittest.mock import patch

from backend.app.health_check import HealthCheckMonitor
from backend.app import main


class TestHealthCheckMonitor(unittest.IsolatedAsyncioTestCase):

    async def test_normal_responsive_probe(self):
        monitor = HealthCheckMonitor(timeout_seconds=1)

        results = []
        for _ in range(5):
            results.append(await monitor.check())

        for result in results:
            self.assertEqual(result["status"], "healthy")
            self.assertTrue(result["healthy"])
            self.assertFalse(result["recovered"])

        self.assertEqual(monitor.total_checks, 5)
        self.assertEqual(monitor.total_timeouts, 0)

    async def test_slow_probe_times_out(self):
        monitor = HealthCheckMonitor(timeout_seconds=0.1)

        async def slow_probe():
            await asyncio.sleep(0.3)
            return {"application_responsive": True}

        monitor.probe = slow_probe
        result = await monitor.check()

        self.assertEqual(result["status"], "timed_out")
        self.assertFalse(result["healthy"])
        self.assertEqual(monitor.total_timeouts, 1)
        self.assertLessEqual(result["duration_seconds"], 0.2)

    async def test_recovery_after_timeout(self):
        monitor = HealthCheckMonitor(timeout_seconds=0.1)

        async def slow_probe():
            await asyncio.sleep(0.3)
            return {"application_responsive": True}

        async def fast_probe():
            await asyncio.sleep(0)
            return {"application_responsive": True}

        monitor.probe = slow_probe
        timeout_result = await monitor.check()

        self.assertEqual(timeout_result["status"], "timed_out")

        monitor.probe = fast_probe
        recovery_result = await monitor.check()

        self.assertEqual(recovery_result["status"], "healthy")
        self.assertTrue(recovery_result["recovered"])
        self.assertEqual(recovery_result["previous_status"], "timed_out")
        self.assertEqual(monitor.total_recoveries, 1)

    async def test_fastapi_endpoint_timeout_and_recovery(self):
        monitor = HealthCheckMonitor(timeout_seconds=0.1)

        async def slow_probe():
            await asyncio.sleep(0.3)
            return {"application_responsive": True}

        async def fast_probe():
            await asyncio.sleep(0)
            return {"application_responsive": True}

        with patch.object(main, "health_monitor", monitor):
            monitor.probe = slow_probe
            timeout_response = await main.health_check()

            self.assertEqual(timeout_response.status_code, 503)

            monitor.probe = fast_probe
            recovery_response = await main.health_check()

            self.assertIsInstance(recovery_response, dict)
            self.assertEqual(recovery_response["status"], "healthy")
            self.assertTrue(recovery_response["recovered"])

    def test_rejects_zero_timeout(self):
        with self.assertRaises(ValueError):
            HealthCheckMonitor(timeout_seconds=0)

    def test_rejects_negative_timeout(self):
        with self.assertRaises(ValueError):
            HealthCheckMonitor(timeout_seconds=-1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
