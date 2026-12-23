# TachyonPulse – Python Performance Monitoring and Profiling System

**TachyonPulse** is a Python performance monitoring and profiling project developed as part of the Infotact Solutions internship project.

The project aims to help developers identify performance bottlenecks in live Python applications, particularly applications that use asynchronous programming (`asyncio`) and multiple threads.

The long-term objective is to build a production-oriented profiling and monitoring system that can attach to running Python processes, identify event-loop blockers, compare profiling snapshots, and display live performance information through a web dashboard.

**Current development status:** Core backend and initial profiling experiments completed. Advanced integration and dashboard features are in progress.

**Target submission date:** 7 January 2027.

---

## 1. Project Objectives

The main objectives of TachyonPulse are:

- Attach a profiler to an already-running Python process using its Process ID (PID).
- Collect performance samples from running Python applications.
- Support asynchronous and multithreaded workload profiling.
- Detect operations that block the asyncio event loop.
- Identify and report performance bottlenecks.
- Compare profiling snapshots to highlight performance regressions.
- Provide live monitoring through a web-based dashboard.
- Capture diagnostic information when a process becomes unresponsive.

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.15 | Core development and profiling |
| FastAPI | Backend API |
| Tachyon / Python profiling tools | Statistical sampling and process profiling |
| `sys.monitoring` | Runtime event monitoring and blocker attribution experiments |
| `asyncio` | Asynchronous workload testing |
| `threading` | Multithreaded workload testing |
| psutil | CPU and RAM monitoring |
| HTML, CSS and JavaScript | Initial monitoring dashboard |
| React | Planned dashboard development |
| D3-Flamegraph | Planned profiling visualisation |
| WebSockets | Planned real-time data streaming |
| Rust | Planned differential analysis component |
| Git and GitHub | Version control and project management |

---

## 3. Work Completed

### 3.1 Backend Development

- Created the initial FastAPI application.
- Implemented basic API endpoints for application health and status.
- Added CPU and memory workload simulation endpoints.
- Implemented system CPU and RAM monitoring using `psutil`.
- Added API endpoints for starting, stopping and checking blocker monitoring.

### 3.2 External Process Profiling

- Developed a custom TachyonPulse command-line interface.
- Implemented PID validation before profiling.
- Added configurable profiling duration and sampling rate.
- Added options for all-thread and asynchronous-aware profiling.
- Successfully tested profiling against a separately running Python process.
- Generated HTML flamegraph reports from profiling sessions.

### 3.3 Asynchronous Profiling

- Created an asynchronous test workload containing multiple asyncio tasks.
- Tested asynchronous-aware profiling against a running process.
- Generated and inspected an asynchronous flamegraph.
- Captured evidence of the profiling options, target process and generated report.

### 3.4 Multithreaded Profiling

- Created a test workload with multiple worker threads.
- Tested profiling with all-thread sampling enabled.
- Successfully generated a multithreaded flamegraph.
- Verified that the report contained the CPU, calculation and background worker functions.

### 3.5 Event-Loop Blocker Detection

- Developed an initial event-loop delay detector with a configurable threshold.
- Added a controlled blocking workload for testing.
- Verified that a blocking operation could cause an event-loop delay.
- Tested Python 3.15 `sys.monitoring` availability.
- Created an isolated blocker-attribution experiment using monitoring callbacks.
- Successfully identified a controlled `time.sleep()` operation inside an asynchronous function and measured its execution duration.

### 3.6 Evidence and Version Control

- Created organised evidence folders for the completed development and testing stages.
- Saved profiling reports, screenshots and test logs.
- Committed and pushed the completed work to the GitHub repository.

---

## 4. Current Project Structure

```text
TachyonPulse/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── blocker_detector.py
│   │   ├── simulator.py
│   │   └── system_monitor.py
│   │
│   └── tachyon_cli.py
│
├── frontend/
│   ├── index.html
│   ├── profiling_test_target.py
│   ├── async_profiling_test_target.py
│   ├── multithread_profiling_test_target.py
│   ├── sys_monitoring_test.py
│   └── blocker_attribution_test.py
│
├── evidence/
│   ├── 01_external_attach/
│   ├── 02_system_monitoring/
│   ├── 03_blocker_detection/
│   ├── 04_async_profiling/
│   ├── 05_thread_profiling/
│   ├── 06_sys_monitoring/
│   └── 10_final_demo/
│
├── README.md
└── .gitignore
```

*The structure above reflects the main files and evidence areas currently developed. Additional folders and modules will be added as the remaining features are implemented.*

---

## 5. Features Still to Be Completed

The following work remains to meet the full Infotact project requirements.

### 5.1 Complete Event-Loop Blocker Attribution

- Integrate the `sys.monitoring` attribution experiment into the actual backend blocker detector.
- Improve identification of the coroutine or function responsible for blocking.
- Validate detection using a controlled 50 ms blocking workload.
- Test detection against a hidden blocking operation without modifying the target application code.

### 5.2 Complete Async and Thread Diagnostics

- Improve asynchronous task-tree and await-chain reconstruction.
- Validate thread-stack collection and diagnostic output.
- Test the profiling results against known asynchronous and multithreaded workloads.

### 5.3 Differential Flamegraph Analysis

- Implement profiling snapshot storage and metadata.
- Develop the differential analysis engine.
- Compare before-and-after profiling snapshots.
- Highlight functions responsible for performance regressions.
- Assess and implement the planned Rust component where appropriate.

### 5.4 React and D3-Flamegraph Dashboard

- Develop the React-based dashboard.
- Integrate D3-Flamegraph for profiling visualisation.
- Display profiling information and performance metrics.
- Add dashboard search, blocker alerts and HTML export.

### 5.5 WebSocket Live Streaming

- Implement backend WebSocket communication.
- Connect the dashboard to live profiling updates.
- Validate the required flamegraph refresh interval of approximately two seconds.

### 5.6 Hung-Process Detection and Diagnostic Snapshots

- Implement health-check timeout detection.
- Identify processes that become unresponsive.
- Automatically capture diagnostic snapshots.
- Save relevant thread and coroutine diagnostic information.
- Verify that the collected dumps can be inspected and used for troubleshooting.

### 5.7 Performance Benchmarking

- Benchmark a representative workload without TachyonPulse profiling.
- Repeat the workload with profiling enabled.
- Compare throughput and latency under documented test conditions.
- Evaluate whether the target of less than 2% throughput degradation is achieved.

*No overhead target is claimed as achieved until the benchmark has been performed and its results documented.*

### 5.8 Final Integration and Documentation

- Integrate and test all backend and frontend components.
- Perform regression and acceptance testing.
- Organise the final screenshots, logs, profiling reports and benchmark results.
- Complete architecture and installation documentation.
- Prepare the final demonstration and submission package.

---

## 6. Evidence Collection

Evidence is being maintained inside the `evidence/` directory.

| Evidence folder | Purpose |
|---|---|
| `01_external_attach` | External PID attachment and CLI profiling |
| `02_system_monitoring` | CPU and RAM monitoring |
| `03_blocker_detection` | Event-loop blocker detection |
| `04_async_profiling` | Asynchronous profiling |
| `05_thread_profiling` | Multithreaded profiling |
| `06_sys_monitoring` | Python `sys.monitoring` experiments |
| `07_differential_analysis` | Planned differential profiling evidence |
| `08_live_streaming` | Planned WebSocket evidence |
| `09_hung_process` | Planned hung-process diagnostics |
| `10_final_demo` | Final demonstration evidence |

Screenshots, raw logs, HTML flamegraphs and benchmark results will be added as the corresponding features are implemented and validated.

---

## 7. Development Status

| Component | Current status |
|---|---|
| FastAPI backend foundation | Implemented |
| CPU and RAM monitoring | Implemented |
| Initial monitoring dashboard | Implemented |
| Custom profiling CLI | Implemented and tested |
| External PID profiling | Tested |
| Async-aware profiling | Initial test completed |
| Multithread profiling | Initial test completed |
| Basic event-loop delay detector | Implemented |
| `sys.monitoring` attribution | Isolated experiment tested; backend integration pending |
| Full coroutine and thread diagnostics | Further validation pending |
| Differential analysis | Pending |
| React and D3-Flamegraph | Pending |
| WebSocket live streaming | Pending |
| Hung-process snapshots | Pending |
| Overhead benchmark | Pending |
| Final integration and demonstration | Pending |

---

## 8. Running the Project

### Requirements

- Python 3.15
- Windows or another supported Python environment
- Project virtual environment
- Required Python dependencies installed

### Start the FastAPI backend

From the project root, activate or use the existing virtual environment and run:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --reload --port 8003
```

Open the following address in a browser:

```text
http://127.0.0.1:8003
```

FastAPI interactive API documentation:

```text
http://127.0.0.1:8003/docs
```

### Run the custom profiling CLI

Display available commands and options:

```powershell
.\.venv\Scripts\python.exe backend\tachyon_cli.py --help
```

Attach the profiler to a running Python process:

```powershell
.\.venv\Scripts\python.exe backend\tachyon_cli.py attach <PID> --duration 5 --rate 1000 --all-threads
```

Replace `<PID>` with the Process ID of the running target application.

*Profiling and dashboard capabilities are still under development; not all planned features are available through the current application.*

---

## 9. Repository

GitHub repository:

https://github.com/casparrrkundu-source/infotact-project

---

## 10. Final Goal

The final goal of TachyonPulse is to provide a Python performance profiling and monitoring system capable of analysing live applications, detecting event-loop blockers, profiling asynchronous tasks and multiple threads, identifying performance regressions, and presenting useful diagnostic information through a real-time dashboard.

Development, testing and evidence collection are continuing in accordance with the Infotact Solutions project requirements, with final submission targeted for **7 January 2027**.

---

**Project:** TachyonPulse  
**Project domain:** Python Performance Monitoring and Profiling  
**Organisation:** Infotact Solutions  
**Status:** In Development
