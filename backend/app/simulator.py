import time

from fastapi import APIRouter, Query

router = APIRouter()

# Store memory blocks to simulate memory growth.
memory_blocks = []


@router.get("/simulate/cpu")
def simulate_cpu(
    seconds: float = Query(default=1.0, ge=0.1, le=3.0)
):
    """Simulate CPU-intensive work."""

    start = time.perf_counter()
    iterations = 0

    while time.perf_counter() - start < seconds:
        iterations += 1
        _ = iterations * iterations

    elapsed = time.perf_counter() - start

    return {
        "workload": "CPU spike",
        "iterations": iterations,
        "elapsed_seconds": round(elapsed, 3)
    }


@router.get("/simulate/memory")
def simulate_memory(
    megabytes: int = Query(default=5, ge=1, le=32)
):
    """Retain memory to simulate memory growth."""

    memory_blocks.append(
        bytearray(megabytes * 1024 * 1024)
    )

    retained_mb = sum(
        len(block) for block in memory_blocks
    ) / (1024 * 1024)

    return {
        "workload": "Memory growth",
        "added_mb": megabytes,
        "retained_mb": retained_mb
    }


@router.post("/simulate/memory/clear")
def clear_memory():
    """Release memory retained by the simulator."""

    memory_blocks.clear()

    return {
        "message": "Simulated memory cleared",
        "retained_mb": 0
    }


@router.get("/simulate/block")
async def simulate_event_loop_blocker(
    milliseconds: int = Query(default=50, ge=10, le=500)
):
    """Intentionally block the event loop for testing."""

    start = time.perf_counter()

    # Deliberately blocking operation for local testing.
    time.sleep(milliseconds / 1000)

    elapsed = time.perf_counter() - start

    return {
        "workload": "Event-loop blocker",
        "requested_ms": milliseconds,
        "actual_ms": round(elapsed * 1000, 2)
    }