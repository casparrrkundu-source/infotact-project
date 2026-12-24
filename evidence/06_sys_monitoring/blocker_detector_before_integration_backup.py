import asyncio
import time
from datetime import datetime


class EventLoopBlockerDetector:
    def __init__(self, threshold_ms=50):
        self.threshold_ms = threshold_ms
        self.blockers = []
        self.running = False
        self.monitor_task = None

    async def monitor(self, interval=0.01):
        while self.running:
            start_time = time.perf_counter()

            await asyncio.sleep(interval)

            elapsed = time.perf_counter() - start_time
            delay_ms = (elapsed - interval) * 1000

            if delay_ms > self.threshold_ms:
                self.blockers.append({
                    "timestamp": datetime.now().isoformat(),
                    "delay_ms": round(delay_ms, 2),
                    "threshold_ms": self.threshold_ms
                })

    def start(self):
        if self.monitor_task is not None and not self.monitor_task.done():
            return False

        self.running = True
        self.monitor_task = asyncio.create_task(self.monitor())
        return True

    async def stop(self):
        if not self.running:
            return False

        self.running = False

        if self.monitor_task is not None:
            await self.monitor_task
            self.monitor_task = None

        return True

    def get_blockers(self):
        return self.blockers

    def get_status(self):
        return {
            "running": self.running,
            "threshold_ms": self.threshold_ms,
            "total_blockers": len(self.blockers)
        }
