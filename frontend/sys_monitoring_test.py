import sys
import time

monitoring = sys.monitoring
TOOL_ID = 3

sleep_calls = []
python_functions = []
pending_sleep_calls = {}


def on_call(code, instruction_offset, callable_obj, arg0):
    """Record the start of a time.sleep() call."""
    if callable_obj is time.sleep:
        key = (code, instruction_offset)
        pending_sleep_calls[key] = time.perf_counter()


def on_c_return(code, instruction_offset, callable_obj, arg0):
    """Record how long time.sleep() took."""
    if callable_obj is time.sleep:
        key = (code, instruction_offset)
        started = pending_sleep_calls.pop(key, None)

        if started is not None:
            elapsed_ms = (time.perf_counter() - started) * 1000
            sleep_calls.append((code.co_name, round(elapsed_ms, 2)))


def on_py_start(code, instruction_offset):
    """Record the Python test functions that start."""
    if code.co_name in {"safe_work", "blocking_work"}:
        python_functions.append(code.co_name)


def safe_work():
    time.sleep(0.02)


def blocking_work():
    time.sleep(0.20)


def main():
    tool_claimed = False

    try:
        monitoring.use_tool_id(TOOL_ID, "TachyonPulse Test")
        tool_claimed = True

        monitoring.register_callback(
            TOOL_ID, monitoring.events.CALL, on_call
        )
        monitoring.register_callback(
            TOOL_ID, monitoring.events.C_RETURN, on_c_return
        )
        monitoring.register_callback(
            TOOL_ID, monitoring.events.PY_START, on_py_start
        )

        event_set = (
    monitoring.events.CALL
    | monitoring.events.PY_START
)

        monitoring.set_events(TOOL_ID, event_set)

        print("Running controlled monitoring test...")
        safe_work()
        blocking_work()

    finally:
        if tool_claimed:
            monitoring.free_tool_id(TOOL_ID)

    print("\n--- MONITORING RESULTS ---")
    print("Python functions detected:", python_functions)
    print("Measured sleep calls:")

    for function_name, duration_ms in sleep_calls:
        print(f"{function_name}: {duration_ms} ms")

    print("\nMonitoring tool released successfully.")


if __name__ == "__main__":
    main()
