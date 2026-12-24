import asyncio
import time
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from backend.app.blocker_detector_integrated import EventLoopBlockerDetector


async def controlled_blocker():
    print("Running 200 ms blocking operation...")
    time.sleep(0.20)
    print("Blocking operation finished.")


async def main():
    detector = EventLoopBlockerDetector(threshold_ms=50)

    print("Starting integrated blocker detector...")
    detector.start()

    try:
        await asyncio.sleep(0.05)
        await controlled_blocker()
        await asyncio.sleep(0.10)

    finally:
        await detector.stop()

    print("\n--- DETECTOR STATUS ---")
    print(detector.get_status())

    print("\n--- BLOCKER RESULTS ---")

    for blocker in detector.get_blockers():
        print(blocker)


if __name__ == "__main__":
    asyncio.run(main())