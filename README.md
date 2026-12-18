# TachyonPulse
### Zero-Overhead Production Async & Thread Profiler

**Infotact Solutions – Internship Project**

| Project Information | Details |
|---|---|
| Project Name | TachyonPulse |
| Domain | Observability, APM & Interpreter Internals |
| Project Start Date | 10 December 2026 |
| Progress Updated Through | 19 December 2026 |
| Development Language | Python 3.15 |
| Backend Framework | FastAPI |
| Frontend | HTML, CSS, JavaScript (current prototype) |
| Profiling Engine | Python 3.15 Tachyon Sampling Profiler |
| Repository | https://github.com/casparrrkundu-source/infotact-project |

---

## 1. Project Overview

TachyonPulse is an experimental Python performance monitoring and profiling system being developed as part of the Infotact Solutions internship project.

The objective is to build a lightweight diagnostic tool capable of attaching to running Python processes, collecting performance information, detecting event-loop delays, analysing thread and asynchronous execution, and presenting profiling information through an interactive dashboard.

Traditional profiling approaches can introduce performance overhead and may require modifications to the target application. TachyonPulse aims to investigate external profiling using Python 3.15's Tachyon sampling profiler, enabling diagnostics without modifying the target application's source code.

The final system is intended to provide functionality similar to a lightweight self-hosted APM and profiling platform.

**Important:** Zero-overhead operation and production-level performance have not yet been demonstrated. These remain performance goals that must be verified through benchmarking.

---

## 2. Main Project Objectives

The project follows the official Infotact TachyonPulse project brief.

The primary objectives are:

1. External attachment to running Python processes using their Process IDs (PIDs).
2. High-frequency statistical profiling using Python 3.15 Tachyon.
3. Collection of asynchronous task and coroutine execution information.
4. Operating-system thread stack inspection.
5. Event-loop blocker detection using Python monitoring capabilities.
6. Flamegraph generation and performance analysis.
7. Before-and-after profiling comparison.
8. Real-time performance visualization through a web dashboard.
9. WebSocket-based live profiling updates.
10. Automatic diagnostic snapshots for hung processes.

---

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.15 | Core development language |
| FastAPI | Backend API framework |
| Uvicorn | Backend application server |
| Tachyon Sampling Profiler | External Python process profiling |
| asyncio | Asynchronous execution and monitoring |
| sys.monitoring | Planned precise blocker instrumentation |
| psutil | System CPU and RAM monitoring |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Dashboard functionality and API integration |
| React | Planned frontend modernization |
| D3-Flamegraph | Planned interactive flamegraph visualization |
| WebSockets | Planned real-time profiling updates |
| Git & GitHub | Version control and project management |
| VS Code | Development environment |

---

## 4. Development Progress: 10–19 December 2026

### Phase 1 – Project Setup and Backend Development

**Status: Basic implementation completed**

Work completed:

- Created the TachyonPulse project repository.
- Configured the Python development environment.
- Set up a Python virtual environment.
- Installed FastAPI and Uvicorn.
- Created the backend application structure.
- Implemented the initial FastAPI application.
- Configured API routes and backend connectivity.
- Tested the application using the FastAPI Swagger interface.

### Phase 2 – Target Workload Simulation

**Status: Basic simulator implemented**

Implemented API endpoints:

| Endpoint | Function |
|---|---|
| `/simulate/cpu` | Generates controlled CPU workload |
| `/simulate/memory` | Simulates memory allocation |
| `/simulate/memory/clear` | Clears simulated memory allocations |
| `/simulate/block` | Introduces a controlled blocking delay |

These endpoints provide basic workloads for monitoring and blocker detection tests.

Further expansion into concurrent asynchronous tasks, multiple threads, background workers and longer-running workloads remains necessary.

### Phase 3 – Event-Loop Blocker Monitoring

**Status: Basic detection implemented and tested**

Implemented:

- Event-loop lag monitoring using asyncio.
- Configurable detection threshold of 50 milliseconds.
- Blocker recording and timestamp generation.
- API endpoint for retrieving blocker information.
- Monitoring start and stop controls.
- Dashboard display of blocker count and latest delay.

Important implementation details:

- Current implementation uses an asyncio monitoring loop.
- It detects event-loop delays.
- It has successfully detected a controlled blocking workload of approximately 200 milliseconds.
- Exact coroutine/function attribution is not implemented yet.
- The required `sys.monitoring`-based implementation remains pending.

### Phase 4 – System Resource Monitoring

**Status: Implemented and tested**

Implemented using the `psutil` Python library.

The system monitoring API provides:

- CPU utilization percentage.
- RAM utilization percentage.
- Total system RAM.
- Available system RAM.

API endpoint:

`GET /system/metrics`

The dashboard retrieves and displays system metrics through the backend API.

### Phase 5 – Tachyon External PID Profiling

**Status: Manual external attachment successfully tested**

Python environment verified:

`Python 3.15.3`

The installed profiling module was inspected using:

`python -m profiling.sampling --help`

The available profiling commands included:

- `run`
- `attach`
- `dump`
- `replay`

A separate Python workload process was created to test external attachment.

The test workload performs repeated CPU calculations through a function named `calculate_workload()`.

Successful profiling command:

`python -m profiling.sampling attach PID -d 5 --all-threads --flamegraph -o tachyon_test_profile.html`

The actual child interpreter PID was identified before attaching.

**Recorded test results:**

| Measurement | Result |
|---|---|
| Target Process | Separate Python interpreter |
| Profiling Duration | 5 seconds |
| Samples Captured | 5,000 |
| Sampling Rate | 999.99 samples/second |
| Error Rate | 0.00 |
| Root Functions | 2 |
| Total Samples | 5,000 |
| Unique Strings | 24 |
| Output | HTML Flamegraph |

The generated HTML flamegraph was opened and inspected successfully.

Function-level information, including `calculate_workload`, total time, self-time percentage and source-code information, was visible.

This demonstrates a successful manual external attachment test. Integration into a custom TachyonPulse CLI wrapper is the next development task.

### Phase 6 – Frontend Monitoring Dashboard

**Status: Basic dashboard implemented and tested**

A dark-themed TachyonPulse dashboard was created using HTML, CSS and JavaScript.

Current dashboard functionality:

**System Monitoring Cards**

- CPU Usage
- RAM Usage
- Total RAM
- Available RAM

**Event-Loop Monitoring Cards**

- Total Blockers
- Latest Blocker Delay
- Detection Threshold
- Monitoring Status

**Monitoring Controls**

- Start Monitoring
- Stop Monitoring

The dashboard communicates with the FastAPI backend using HTTP requests.

System metrics and blocker information are refreshed at a two-second interval.

The monitoring start/stop functionality has been tested successfully.

The dashboard currently uses a basic HTML/CSS/JavaScript implementation. The official React and D3-Flamegraph requirements are still pending.

---

## 5. Evidence Collected

The following evidence has been saved and committed to the GitHub repository.

Location:

`evidence/01_external_attach/`

| Evidence File | Description |
|---|---|
| `calculate_workload_flamegraph.html` | Generated interactive HTML flamegraph |
| `calculate_workload_flamegraph.png` | Flamegraph screenshot |
| `sampling_results.png` | Sampling statistics |
| `tachyon_attach_success.png` | Successful external attachment command and output |

These files document the successful manual Tachyon external profiling test.

Additional screenshots, raw profiling outputs, benchmark reports and demonstration recordings will be added as the remaining modules are implemented and tested.

---

## 6. Current Project Structure

```text
infotact-project/
│
├── backend/
│   └── app/
│       ├── main.py
│       ├── simulator.py
│       ├── blocker_detector.py
│       └── system_monitor.py
│
├── frontend/
│   ├── index.html
│   └── profiling_test_target.py
│
├── evidence/
│   ├── 01_external_attach/
│   │   ├── calculate_workload_flamegraph.html
│   │   ├── calculate_workload_flamegraph.png
│   │   ├── sampling_results.png
│   │   └── tachyon_attach_success.png
│   │
│   ├── 02_system_monitoring/
│   ├── 03_blocker_detection/
│   └── 10_final_demo/
│
├── .gitignore
├── README.md
└── tachyonpulse_profile.html
```

The root-level profiling report is a local generated file and is not currently part of the committed evidence package.

---

## 7. Backend API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Backend health check |
| GET | `/system/metrics` | System CPU and RAM metrics |
| GET | `/blockers` | Event-loop blocker information |
| GET | `/monitor/status` | Monitoring status |
| POST | `/monitor/start` | Start blocker monitoring |
| POST | `/monitor/stop` | Stop blocker monitoring |
| GET | `/simulate/cpu` | CPU workload simulation |
| GET | `/simulate/memory` | Memory workload simulation |
| POST | `/simulate/memory/clear` | Clear simulated memory |
| GET | `/simulate/block` | Controlled event-loop blocking |

Interactive API documentation:

`http://127.0.0.1:8003/docs`

---

## 8. How to Run the Current Project

### Requirements

- Windows
- Python 3.15
- VS Code
- Git
- Project dependencies installed in `.venv`

### Step 1 – Clone the Repository

```bash
git clone https://github.com/casparrrkundu-source/infotact-project.git
cd infotact-project
```

### Step 2 – Start the Backend

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --port 8003
```

Backend address:

`http://127.0.0.1:8003`

API documentation:

`http://127.0.0.1:8003/docs`

### Step 3 – Start the Frontend

Open another terminal and run:

```powershell
.\.venv\Scripts\python.exe -m http.server 5500 --directory frontend
```

Frontend dashboard:

`http://127.0.0.1:5500`

Keep both terminals running while using the dashboard.

Note: A fresh clone requires the Python dependencies to be installed in a virtual environment before running these commands. A dependency installation file and complete setup instructions will be added during final packaging.

---

## 9. Remaining Development Work

The following requirements must be implemented and tested before final submission.

### A. Custom Tachyon Profiler CLI

**Status: Pending – Next development task**

- Build a project-owned command-line profiler wrapper.
- Accept a target PID.
- Accept profiling duration.
- Validate whether the process exists.
- Support profiling options.
- Handle invalid PIDs and attachment failures.
- Generate and save profiling output.
- Provide understandable error messages.

### B. Async-Aware Profiling

**Status: Pending**

- Create a known asynchronous workload.
- Capture async-aware profiling samples.
- Investigate coroutine await-chain reconstruction.
- Verify whether async task trees are represented correctly.
- Save and inspect profiling reports.
- Collect repeatable evidence.

### C. Multithread Profiling

**Status: Pending**

- Create a multithreaded target workload.
- Capture OS thread stack information.
- Investigate all-thread profiling and thread dumps.
- Verify thread-level output.
- Save diagnostic reports and screenshots.

### D. Improved Event-Loop Blocker Detection

**Status: Partially completed**

- Investigate and implement the required `sys.monitoring` approach.
- Identify the responsible coroutine or function.
- Test blocking operations around the 50 ms threshold.
- Test against an unmodified target application.
- Validate false positives and repeatability.
- Save blocker detection evidence.

### E. React and D3-Flamegraph Dashboard

**Status: Pending**

- Create the React frontend structure.
- Integrate D3-Flamegraph.
- Load static folded stack profiles.
- Display interactive flamegraphs.
- Add function-level inspection and navigation.

### F. Performance Differential Analysis

**Status: Pending**

- Implement profiling snapshot storage.
- Capture before-and-after profiling data.
- Compare function-level performance.
- Identify CPU-time regressions.
- Generate differential flamegraph output.
- Investigate the Python and Rust compiler component specified in the brief.

### G. WebSocket Live Profiling

**Status: Pending**

- Implement backend WebSocket endpoints.
- Stream profiling information.
- Connect the React dashboard.
- Refresh live flamegraph data every two seconds.
- Verify update timing and stability.

### H. Hung-Process Detection and Diagnostic Snapshots

**Status: Pending**

- Implement target health-check timeout detection.
- Trigger automatic diagnostic snapshots.
- Capture thread and coroutine tracebacks.
- Save diagnostic output to files.
- Test controlled hung-process scenarios.

### I. Dashboard Improvements

**Status: Partially completed**

- Add search filtering.
- Add event-loop blocker alerts.
- Add diagnostic information panels.
- Implement exportable HTML performance reports.
- Improve dashboard integration and usability.

### J. Performance Benchmarking

**Status: Pending**

- Run the same target workload without TachyonPulse.
- Run the same workload with TachyonPulse attached.
- Measure throughput and latency.
- Record testing conditions.
- Calculate performance degradation.
- Verify the official target of less than 2% throughput degradation.

No claim of meeting this performance target will be made until the benchmark has been completed.

### K. Final Documentation and Packaging

**Status: Pending**

- Update project architecture documentation.
- Finalize installation and execution instructions.
- Organize screenshots and profiling reports.
- Add benchmark results.
- Prepare a complete demonstration script.
- Prepare the final internship project presentation and demonstration.

---

## 10. Proposed Remaining Development Schedule

**Project start: 10 December 2026**

The schedule below continues from the work already completed. It does not restart the project from Day 1.

| Date | Planned Development |
|---|---|
| 20 Dec | Build custom Tachyon profiler CLI wrapper |
| 21 Dec | PID validation, options, error handling and CLI tests |
| 22 Dec | Async-aware profiling and coroutine stack investigation |
| 23 Dec | OS thread profiling and stack dump implementation |
| 24 Dec | React dashboard scaffold and D3-Flamegraph integration |
| 25 Dec | Static folded profile visualization |
| 26 Dec | Profiling snapshot storage and metadata |
| 27 Dec | Differential profile comparison engine |
| 28 Dec | Regression highlighting and differential flamegraph |
| 29 Dec | Backend WebSocket profiling stream |
| 30 Dec | Live dashboard updates at two-second intervals |
| 31 Dec | Target health-check timeout detection |
| 1 Jan | Automatic hung-process diagnostic snapshots |
| 2 Jan | Thread and coroutine traceback saving |
| 3 Jan | Dashboard search and blocker alerts |
| 4 Jan | Exportable HTML performance reports |
| 5 Jan | Integration testing, blocker testing and overhead benchmarking |
| 6 Jan | Final documentation, evidence, GitHub cleanup and demonstration |
| 7 Jan | Provisional buffer for final review and submission, if permitted |

**Deadline note:** 6 January 2027 is a proposed planning target, not a confirmed Infotact submission deadline. The exact designated submission date must be confirmed with Infotact Solutions.

---

## 11. Acceptance Checklist

A feature is considered fully complete only after implementation, repeatable testing and evidence collection.

| Official Acceptance Requirement | Current Status |
|---|---|
| External PID attachment | Basic manual test completed |
| Custom Tachyon CLI wrapper | Pending |
| Raw stack/profile capture integration | Partial |
| Async-aware coroutine profiling | Pending |
| OS thread stack capture | Pending |
| Event-loop blocker detection | Basic lag detection completed |
| Exact blocker attribution | Pending |
| React dashboard | Pending |
| D3-Flamegraph integration | Pending |
| Static folded profile visualization | Pending |
| Under-2% overhead benchmark | Pending |
| Hidden 50 ms blocker test without target-code changes | Pending |
| Differential profiling | Pending |
| WebSocket live streaming | Pending |
| Two-second live flamegraph refresh | Pending |
| Hung-process automatic snapshots | Pending |
| Full diagnostic traceback saving | Pending |
| Dashboard search and alerts | Partial |
| Exportable HTML performance reports | Pending |
| Final documentation and demonstration | Pending |

---

## 12. GitHub Repository

**Repository:**  
https://github.com/casparrrkundu-source/infotact-project

The repository contains the backend implementation, frontend dashboard, workload simulator and collected external profiling evidence.

Latest development commit as of 19 December 2026:

`a0a3b90 – Add Tachyon external profiling evidence and dashboard updates`

GitHub will be updated regularly as new features are implemented and tested.

---

## 13. Final Project Goal

The final objective is to develop TachyonPulse into a lightweight Python production diagnostics platform that can:

- Attach externally to running Python processes.
- Profile asynchronous and multithreaded applications.
- Detect and attribute event-loop blocking.
- Generate interactive flamegraphs.
- Compare profiling snapshots and identify regressions.
- Stream live performance data.
- Capture diagnostic information from hung processes.
- Present performance information through a modern web dashboard.

The project will be evaluated against the official Infotact acceptance requirements, with implementation, testing and evidence collected for each major feature.

**Current development phase:** External profiling integration and expansion of the profiling engine.

**Next development session:** 20 December 2026 – Custom Tachyon Profiler CLI Wrapper.

---

*Project developed as part of the Infotact Solutions internship program.*
