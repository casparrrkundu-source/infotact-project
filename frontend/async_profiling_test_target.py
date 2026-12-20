import asyncio
import time


def cpu_workload():
    """Simulate CPU-intensive synchronous work."""
    total = 0
    for number in range(500_000):
        total += number * number
    return total


async def fast_task():
    """Simulate a task that frequently waits."""
    while True:
        await asyncio.sleep(0.2)


async def background_task():
    """Simulate a background task with periodic CPU work."""
    while True:
        cpu_workload()
        await asyncio.sleep(0.5)


async def mixed_task():
    """Simulate mixed asynchronous and synchronous activity."""
    while True:
        await asyncio.sleep(0.1)
        time.sleep(0.02)


async def main():
    print("TachyonPulse async profiling workload is running...")
    print("Tasks: fast_task, background_task, mixed_task")

    await asyncio.gather(
        fast_task(),
        background_task(),
        mixed_task()
    )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nAsync profiling workload stopped.")
