import argparse
import ctypes
import math
import os
import subprocess
import sys
from pathlib import Path


def process_exists(pid):
    """Check whether the target process exists."""

    if pid <= 0:
        return False

    if os.name == "nt":
        PROCESS_QUERY_LIMITED_INFORMATION = 0x1000

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

        kernel32.OpenProcess.restype = ctypes.c_void_p
        kernel32.OpenProcess.argtypes = [
            ctypes.c_ulong,
            ctypes.c_int,
            ctypes.c_ulong
        ]

        kernel32.CloseHandle.argtypes = [ctypes.c_void_p]

        handle = kernel32.OpenProcess(
            PROCESS_QUERY_LIMITED_INFORMATION,
            False,
            pid
        )

        if not handle:
            return False

        kernel32.CloseHandle(handle)
        return True

    try:
        os.kill(pid, 0)
        return True

    except ProcessLookupError:
        return False

    except PermissionError:
        return True


def profile_process(args):
    """Attach Tachyon profiler to a running process."""

    # Validate target process
    if not process_exists(args.pid):
        print(f"ERROR: Process with PID {args.pid} does not exist.")
        return 1

    # Validate profiling duration
    if not math.isfinite(args.duration) or args.duration <= 0:
        print("ERROR: Duration must be a positive number.")
        return 1

    # Validate sampling rate
    if args.rate <= 0:
        print("ERROR: Sampling rate must be greater than zero.")
        return 1

    # Define evidence output directory
    project_root = Path(__file__).resolve().parent.parent

    output_dir = (
        project_root
        / "evidence"
        / "01_external_attach"
    )

    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / f"cli_flamegraph_{args.pid}.html"

    # Build the actual Tachyon sampling command
    command = [
        sys.executable,
        "-m",
        "profiling.sampling",
        "attach",
        str(args.pid),
        "-d",
        str(args.duration),
        "-r",
        str(args.rate),
        "--flamegraph",
        "-o",
        str(output_file)
    ]

    # Optional profiling features
    if args.all_threads:
        command.append("-a")

    if args.async_aware:
        command.append("--async-aware")

    print("\n===================================")
    print("   TACHYONPULSE CUSTOM PROFILER")
    print("===================================")

    print(f"Target PID       : {args.pid}")
    print(f"Duration         : {args.duration} seconds")
    print(f"Sampling rate    : {args.rate} Hz")
    print(f"All threads      : {args.all_threads}")
    print(f"Async-aware      : {args.async_aware}")
    print(f"Output file      : {output_file}")

    print("\nStarting Tachyon profiling...\n")

    try:
        result = subprocess.run(command, check=False)

        if result.returncode == 0:
            if output_file.exists():
                print("\nSUCCESS: Profiling completed.")
                print(f"Flamegraph saved at: {output_file}")
                return 0

            print("\nWARNING: Profiler exited successfully,")
            print("but the expected flamegraph was not found.")
            return 1

        print(
            f"\nERROR: Profiling failed. "
            f"Exit code: {result.returncode}"
        )

        return result.returncode

    except KeyboardInterrupt:
        print("\nProfiling interrupted by user.")
        return 130

    except OSError as error:
        print(f"\nUnable to start profiler: {error}")
        return 1


def main():
    parser = argparse.ArgumentParser(
        description="TachyonPulse Custom Python Profiler CLI"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Attach command
    attach_parser = subparsers.add_parser(
        "attach",
        help="Attach profiler to a running process"
    )

    attach_parser.add_argument(
        "pid",
        type=int,
        help="PID of the target Python process"
    )

    attach_parser.add_argument(
    "--duration",
    type=int,
    default=5,
    help="Profiling duration in seconds (default: 5)"
)

    attach_parser.add_argument(
        "--rate",
        type=int,
        default=1000,
        help="Sampling rate in Hz (default: 1000)"
    )

    attach_parser.add_argument(
        "--all-threads",
        action="store_true",
        help="Profile all threads in the target process"
    )

    attach_parser.add_argument(
        "--async-aware",
        action="store_true",
        help="Enable async-aware profiling"
    )

    attach_parser.set_defaults(function=profile_process)

    args = parser.parse_args()

    return args.function(args)


if __name__ == "__main__":
    sys.exit(main())
