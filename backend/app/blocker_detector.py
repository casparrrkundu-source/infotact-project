import asyncio
import time
from datetime import datetime


class EventLoopBlockerDetector:
    def __init__(self, threshold_ms=50):
        self.threshold_ms = threshold_ms
        self.blockers = []
        self.running = False

    async def monitor(self, interval=0.01):
        self.running = True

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

    def stop(self):
        self.running = False

    def get_blockers(self):
        return self.blockers