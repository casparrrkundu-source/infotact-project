import threading
import time

stop_event = threading.Event()


def cpu_worker():
    """Perform continuous CPU-intensive work."""
    while not stop_event.is_set():
        total = 0
        for number in range(150_000):
            total += number * number


def calculation_worker():
    """Perform a different calculation workload."""
    while not stop_event.is_set():
        result = 1
        for number in range(1, 10_000):
            result = (result + number) % 1_000_003


def background_worker():
    """Simulate a background thread with periodic work."""
    while not stop_event.is_set():
        time.sleep(0.05)
        sum(range(20_000))


def main():
    workers = [
        threading.Thread(target=cpu_worker, name="CPU-Worker"),
        threading.Thread(
            target=calculation_worker,
            name="Calculation-Worker"
        ),
        threading.Thread(
            target=background_worker,
            name="Background-Worker"
        ),
    ]

    print("TachyonPulse multithread profiling workload is running...")

    for worker in workers:
        worker.start()
        print(f"Started thread: {worker.name}")

    print("Total worker threads: 3")
    print("Press Ctrl+C to stop the workload.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping worker threads...")
        stop_event.set()

        for worker in workers:
            worker.join()

        print("Multithread profiling workload stopped.")


if __name__ == "__main__":
    main()
