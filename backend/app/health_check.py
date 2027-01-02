import asyncio
import os
import time
from datetime import datetime


def _get_timeout_seconds():
    """Read and validate the configured health-check timeout."""
    raw_value = os.getenv(
        "TACHYONPULSE_HEALTH_TIMEOUT_SECONDS",
        "2.0"
    )

    try:
        timeout = float(raw_value)
    except ValueError as exc:
        raise ValueError(
            "TACHYONPULSE_HEALTH_TIMEOUT_SECONDS must be a number."
        ) from exc

    if timeout <= 0:
        raise ValueError(
            "Health-check timeout must be greater than zero."
        )

    return timeout


class HealthCheckMonitor:
    """Asynchronous application responsiveness and timeout monitor."""

    def __init__(self, timeout_seconds=None):
        self.timeout_seconds = (
            timeout_seconds
            if timeout_seconds is not None
            else _get_timeout_seconds()
        )

        if self.timeout_seconds <= 0:
            raise ValueError("timeout_seconds must be greater than zero.")

        self.status = "unknown"
        self.last_check_at = None
        self.last_duration_seconds = None
        self.total_checks = 0
        self.total_timeouts = 0
        self.total_recoveries = 0

    async def probe(self):
        """
        Check that the application's asynchronous execution can respond.

        Controlled slow-probe behaviour will be injected during testing,
        rather than exposed as a public API parameter.
        """
        await asyncio.sleep(0)
        return {"application_responsive": True}

    async def check(self):
        """Run a probe with a timeout and track recovery."""
        previous_status = self.status
        started_at = time.perf_counter()
        self.total_checks += 1

        try:
            probe_result = await asyncio.wait_for(
                self.probe(),
                timeout=self.timeout_seconds
            )

        except asyncio.TimeoutError:
            duration = time.perf_counter() - started_at

            self.status = "timed_out"
            self.last_check_at = datetime.now().isoformat()
            self.last_duration_seconds = round(duration, 4)
            self.total_timeouts += 1

            return {
                "status": "timed_out",
                "healthy": False,
                "timeout_seconds": self.timeout_seconds,
                "duration_seconds": self.last_duration_seconds,
                "timestamp": self.last_check_at,
                "recovered": False,
                "total_checks": self.total_checks,
                "total_timeouts": self.total_timeouts,
                "total_recoveries": self.total_recoveries
            }

        duration = time.perf_counter() - started_at
        recovered = previous_status == "timed_out"

        self.status = "healthy"
        self.last_check_at = datetime.now().isoformat()
        self.last_duration_seconds = round(duration, 4)

        if recovered:
            self.total_recoveries += 1

        return {
            "status": "healthy",
            "healthy": True,
            "timeout_seconds": self.timeout_seconds,
            "duration_seconds": self.last_duration_seconds,
            "timestamp": self.last_check_at,
            "recovered": recovered,
            "previous_status": (
                previous_status if recovered else None
            ),
            "probe": probe_result,
            "total_checks": self.total_checks,
            "total_timeouts": self.total_timeouts,
            "total_recoveries": self.total_recoveries
        }
