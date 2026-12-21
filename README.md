# TachyonPulse
### Python Performance Monitoring and Profiling System

**Project:** Infotact Solutions Internship Project  
**Development Start:** 10 December 2026  
**Current Progress Updated:** 22 December 2026  
**Language:** Python 3.15  
**Repository:** https://github.com/casparrrkundu-source/infotact-project

---

## 1. Project Overview

TachyonPulse is a Python performance monitoring and profiling system designed to help identify performance bottlenecks in running Python applications, particularly applications involving asynchronous tasks, multiple threads and event-loop activity.

The project aims to provide external process profiling, async-aware and multithread profiling, event-loop blocker detection, differential flamegraph analysis and a live monitoring dashboard.

It is being developed according to the TachyonPulse project brief provided by Infotact Solutions.

## 2. Project Objectives

The main objectives are:

- Attach a profiler to running Python processes using their Process IDs (PIDs).
- Collect performance samples from running applications.
- Support asynchronous and multithreaded workload profiling.
- Detect event-loop blocking activity.
- Generate flamegraph reports for performance analysis.
- Compare profiling snapshots to identify performance regressions.
- Provide live monitoring through a web dashboard.
- Capture diagnostic information from unresponsive or hung processes.
- Measure profiler overhead through controlled benchmarking.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.15 | Core development |
| Tachyon / `profiling.sampling` | Statistical sampling profiler |
| FastAPI | Backend API |
| asyncio | Asynchronous workload testing |
| threading | Multithreaded workload testing |
| psutil | CPU and memory monitoring |
| HTML, CSS, JavaScript | Existing monitoring dashboard |
| React | Planned dashboard integration |
| D3-Flamegraph | Planned interactive flamegraphs |
| WebSockets | Planned live data streaming |
| Rust | Planned differential compiler component |
| Git and GitHub | Version control and project evidence |

## 4. Implemented Features

### 4.1 FastAPI Backend

- Created the FastAPI application.
- Implemented health and monitoring endpoints.
- Integrated system metrics and workload simulation functionality.
- Added monitoring start and stop controls.

### 4.2 System Monitoring

Implemented CPU and RAM monitoring using `psutil`.

The monitoring functionality provides:
- CPU usage percentage.
- RAM usage percentage.
- Total system RAM.
- Available system RAM.

### 4.3 Workload Simulator

Created Python workloads to simulate different performance conditions, including:
- CPU-intensive operations.
- Memory allocation.
- Event-loop blocking activity.

### 4.4 Custom Tachyon Profiling CLI

Developed a custom command-line wrapper in `backend/tachyon_cli.py`.

Implemented functionality includes:
- PID validation.
- External process attachment.
- Configurable profiling duration.
- Configurable sampling rate.
- All-thread sampling option.
- Async-aware profiling option.
- HTML flamegraph output.

### 4.5 External PID Profiling

Successfully tested attaching Tachyon to a running Python workload using its PID.

A profiling test captured:
- 5,000 samples over 5 seconds.
- Approximately 1,000 samples per second.
- Zero reported sampling errors.
- Generated an HTML flamegraph.

### 4.6 Async-Aware Profiling

Created `frontend/async_profiling_test_target.py` to simulate asynchronous and mixed workloads.

Tested async-aware profiling using Tachyon's native sampling functionality.

The generated flamegraph displayed named tasks and functions, including:
- `fast_task`
- `background_task`
- `mixed_task`

### 4.7 Multithread Profiling

Created `frontend/multithread_profiling_test_target.py` with three worker threads:

- `CPU-Worker`
- `Calculation-Worker`
- `Background-Worker`

Successfully attached Tachyon using its all-thread sampling option.

**Test results:**
- Target PID: 54780
- Samples captured: 5,000
- Profiling duration: 5 seconds
- Sampling rate: approximately 1,000 samples/second
- Error rate: 0.00

The generated flamegraph was inspected and all three worker functions were visible.

### 4.8 Basic Event-Loop Blocker Detection

Implemented an initial event-loop lag detector with a configurable threshold.

The existing implementation detects event-loop delays and records blocker information.

**Note:** Exact coroutine/function attribution using the required `sys.monitoring` approach remains under development.

## 5. Current Project Structure

```text
TachyonPulse/
│
├── backend/
│   ├── app/
│   │   ├── blocker_detector.py
│   │   ├── main.py
│   │   ├── simulator.py
│   │   └── system_monitor.py
│   │
│   └── tachyon_cli.py
│
├── frontend/
│   ├── index.html
│   ├── profiling_test_target.py
│   ├── async_profiling_test_target.py
│   └── multithread_profiling_test_target.py
│
├── evidence/
│   ├── 01_external_attach/
│   ├── 02_system_monitoring/
│   ├── 03_blocker_detection/
│   ├── 04_async_profiling/
│   ├── 05_thread_profiling/
│   └── 10_final_demo/
│
├── .gitignore
├── main.py
└── README.md
```

## 6. Evidence and Testing

Implementation evidence is being maintained alongside development.

The evidence folders contain relevant screenshots, HTML flamegraphs and profiling results.

| Evidence folder | Contents |
|---|---|
| `01_external_attach` | External PID attachment and CLI evidence |
| `02_system_monitoring` | System monitoring evidence |
| `03_blocker_detection` | Event-loop blocker testing evidence |
| `04_async_profiling` | Async workload and flamegraph evidence |
| `05_thread_profiling` | Multithread workload and flamegraph evidence |
| `10_final_demo` | Reserved for final demonstration evidence |

Tests are being performed using Python 3.15 and the Tachyon sampling profiler.

## 7. Remaining Development Work

The following requirements from the Infotact project brief are still pending or require further validation.

### 7.1 Advanced Event-Loop Blocker Attribution
- Implement the required `sys.monitoring`-based blocker detection.
- Identify the exact blocking coroutine or function.
- Validate detection using controlled blocking workloads.

### 7.2 Advanced Async and Thread Profiling
- Improve async stack and await-chain reconstruction.
- Further validate thread stack attribution.
- Perform repeatable profiling tests.

### 7.3 Differential Flamegraph Compiler
- Implement before-and-after profile comparison.
- Identify performance regressions.
- Develop the required Python and Rust components.

### 7.4 React and D3-Flamegraph Dashboard
- Integrate React into the dashboard.
- Integrate D3-Flamegraph for interactive visualization.
- Support static folded profiling data.

### 7.5 WebSocket Live Streaming
- Implement WebSocket-based profiling data streaming.
- Update live flamegraphs at the required 2-second interval.

### 7.6 Hung-Process Diagnostics
- Implement health-check timeout detection.
- Capture diagnostic thread dumps.
- Capture relevant coroutine information.
- Save diagnostic snapshots for investigation.

### 7.7 Dashboard Improvements
- Blocker alerts.
- Search and filtering.
- Exportable HTML profiling reports.

### 7.8 Performance Overhead Benchmarking
- Compare workload performance with and without profiling.
- Measure throughput and latency.
- Record test conditions and benchmark results.
- Validate the project brief's under-2% throughput degradation target.

**The under-2% target has not yet been verified. No zero-overhead performance claim is being made at this stage.**

## 8. Development Progress

| Development area | Status |
|---|---|
| Python 3.15 setup | Completed |
| FastAPI backend foundation | Implemented |
| System monitoring | Implemented |
| Workload simulator | Implemented |
| Custom profiling CLI | Tested |
| External PID profiling | Demonstrated |
| Async-aware profiling | Initial test completed |
| Multithread profiling | Initial test completed |
| Basic blocker detection | Implemented |
| Exact blocker attribution | Pending |
| Differential analysis | Pending |
| React/D3 dashboard | Pending |
| WebSocket streaming | Pending |
| Hung-process diagnostics | Pending |
| Overhead benchmarking | Pending |
| Final integration and documentation | In progress |

## 9. Version Control

Project source code and evidence are maintained in GitHub.

**GitHub Repository:**  
https://github.com/casparrrkundu-source/infotact-project

**Latest verified project commit:**  
`43a3bf1` – Add multithread profiling workload and evidence

Development is continuing from the existing repository and previously completed work is being preserved.

## 10. Future Scope

The next development stages will focus on completing the remaining Infotact requirements, integrating the profiling engine with the interactive dashboard, implementing differential analysis and live streaming, and validating performance through controlled benchmarks.

The final objective is to deliver a tested and documented Python profiling and monitoring system capable of diagnosing performance issues in mixed asynchronous and multithreaded applications.

---

**Project Status:** Under Development  
**Last Updated:** 22 December 2026  
**Developed as part of:** Infotact Solutions Internship Project
