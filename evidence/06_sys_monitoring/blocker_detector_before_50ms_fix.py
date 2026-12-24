import asyncio
import sys
import time
import threading
from datetime import datetime


class EventLoopBlockerDetector:

    def __init__(self, threshold_ms=50, interval=0.01):
        self.threshold_ms = threshold_ms
        self.interval = interval

        self.blockers = []
        self.attributed_calls = []
        self.pending_calls = {}

        self.running = False
        self.monitor_task = None

        self.monitoring = getattr(sys, "monitoring", None)
        self.tool_id = None
        self.loop_thread_id = None

        self.lock = threading.Lock()

    def _on_call(self, code, instruction_offset, callable_obj, arg0):
        if threading.get_ident() != self.loop_thread_id:
            return

        if callable_obj is time.sleep:
            key = (
                threading.get_ident(),
                code,
                instruction_offset
            )

            self.pending_calls[key] = {
                "function": code.co_name,
                "started": time.perf_counter()
            }

    def _on_c_return(self, code, instruction_offset, callable_obj, arg0):
        if threading.get_ident() != self.loop_thread_id:
            return

        if callable_obj is time.sleep:
            key = (
                threading.get_ident(),
                code,
                instruction_offset
            )

            record = self.pending_calls.pop(key, None)

            if record is not None:
                elapsed_ms = (
                    time.perf_counter() - record["started"]
                ) * 1000

                with self.lock:
                    self.attributed_calls.append({
                        "function": record["function"],
                        "operation": "time.sleep",
                        "duration_ms": round(elapsed_ms, 2),
                        "timestamp": datetime.now().isoformat()
                    })

    def _register_monitoring(self):
        if self.monitoring is None:
            raise RuntimeError("sys.monitoring is not available.")

        for candidate in range(6):
            if self.monitoring.get_tool(candidate) is None:
                self.tool_id = candidate
                break

        if self.tool_id is None:
            raise RuntimeError("No free sys.monitoring tool ID is available.")

        try:
            self.monitoring.use_tool_id(
                self.tool_id,
                "TachyonPulse Blocker Detector"
            )

            self.monitoring.register_callback(
                self.tool_id,
                self.monitoring.events.CALL,
                self._on_call
            )

            self.monitoring.register_callback(
                self.tool_id,
                self.monitoring.events.C_RETURN,
                self._on_c_return
            )

            self.monitoring.set_events(
                self.tool_id,
                self.monitoring.events.CALL
            )

        except Exception:
            self._release_monitoring()
            raise

    def _release_monitoring(self):
        if self.monitoring is not None and self.tool_id is not None:
            try:
                self.monitoring.free_tool_id(self.tool_id)
            except Exception:
                pass
            finally:
                self.tool_id = None
                self.pending_calls.clear()

    async def monitor(self):

        while self.running:
            start_time = time.perf_counter()

            await asyncio.sleep(self.interval)

            elapsed = time.perf_counter() - start_time
            delay_ms = max(0, (elapsed - self.interval) * 1000)

            if delay_ms > self.threshold_ms:
                with self.lock:
                    attributed = None

                    if self.attributed_calls:
                        attributed = self.attributed_calls.pop(0)

                    record = {
                        "timestamp": datetime.now().isoformat(),
                        "delay_ms": round(delay_ms, 2),
                        "threshold_ms": self.threshold_ms,
                        "attribution": attributed
                    }

                    self.blockers.append(record)

    def start(self):
        if self.monitor_task is not None and not self.monitor_task.done():
            return False

        if self.monitoring is None:
            raise RuntimeError("sys.monitoring is not available.")

        self.loop_thread_id = threading.get_ident()

        self._register_monitoring()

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

        self._release_monitoring()
        return True

    def get_blockers(self):
        with self.lock:
            return list(self.blockers)

    def get_status(self):
        with self.lock:
            total = len(self.blockers)

        return {
            "running": self.running,
            "threshold_ms": self.threshold_ms,
            "total_blockers": total,
            "monitoring_available": self.monitoring is not None,
            "monitoring_active": self.tool_id is not None
        }
