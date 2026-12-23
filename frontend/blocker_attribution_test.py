import sys
import time
import asyncio

monitoring = sys.monitoring
TOOL_ID = 3

blocker_records = []
pending_calls = {}


def on_call(code, instruction_offset, callable_obj, arg0):
    """Record the start of a blocking time.sleep call."""

    if callable_obj is time.sleep:
        key = (code, instruction_offset)

        pending_calls[key] = {
            "function": code.co_name,
            "started": time.perf_counter()
        }


def on_c_return(code, instruction_offset, callable_obj, arg0):
    """Measure the completed time.sleep call."""

    if callable_obj is time.sleep:
        key = (code, instruction_offset)
        record = pending_calls.pop(key, None)

        if record is not None:
            elapsed_ms = (
                time.perf_counter() - record["started"]
            ) * 1000

            blocker_records.append({
                "function": record["function"],
                "operation": "time.sleep",
                "duration_ms": round(elapsed_ms, 2),
                "exceeded_threshold": elapsed_ms > 50
            })


async def safe_async_work():
    await asyncio.sleep(0.02)


async def blocking_async_work():
    time.sleep(0.20)


async def main():
    monitoring.use_tool_id(TOOL_ID, "TachyonPulse Attribution")

    try:
        monitoring.register_callback(
            TOOL_ID, monitoring.events.CALL, on_call
        )

        monitoring.register_callback(
            TOOL_ID, monitoring.events.C_RETURN, on_c_return
        )

        monitoring.set_events(
            TOOL_ID,
            monitoring.events.CALL
        )

        print("Running asyncio attribution test...")

        await safe_async_work()
        await blocking_async_work()

    finally:
        monitoring.free_tool_id(TOOL_ID)

    print("\n--- BLOCKER ATTRIBUTION RESULTS ---")

    for record in blocker_records:
        print(record)

    print("\nAttribution test finished.")


if __name__ == "__main__":
    asyncio.run(main())