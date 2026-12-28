# TachyonPulse

**Zero-Overhead Production Async & Thread Profiler**  
**Infotact Solutions — Frontier Python Engineering Project 2**

TachyonPulse is a Python profiling and diagnostics system designed to investigate performance bottlenecks in running Python applications, particularly services combining asynchronous workloads (`asyncio`) and multiple operating-system threads.

The project uses Python 3.15 profiling capabilities and `sys.monitoring` to support external process profiling, event-loop blocker detection, live flamegraph visualization, diagnostic snapshots, and differential profiling.

> **Project status: 28 December 2026**
>
> This README records implemented and validated functionality separately from partial and pending requirements. The formal under-2% throughput benchmark and hidden-blocker acceptance test remain outstanding. TachyonPulse must not yet be described as having proven zero-overhead performance.

**Infotact submission date:** 7 January 2027  
**Development and finalization deadline:** 6 January 2027  
**GitHub:** https://github.com/casparrrkundu-source/infotact-project

---

## 1. Project Objectives

The official Infotact project brief defines the following main objectives:

1. Attach to running Python processes using their Process ID (PID), without modifying target application code.
2. Capture Python execution stacks, including asynchronous task information and OS-thread stacks.
3. Detect event-loop blocking operations using `sys.monitoring`.
4. Attribute blocking operations to responsible functions and coroutines.
5. Compare profiling snapshots using Python and Rust differential components.
6. Generate folded-stack data and identify performance changes.
7. Display profiling information through a React dashboard with D3 flamegraph visualization.
8. Stream live profiling information using WebSockets.
9. Capture diagnostic snapshots when a target application becomes unresponsive.
10. Provide dashboard search, blocker alerts, HTML export, and performance reports.
11. Validate profiler overhead, targeting less than 2% throughput degradation.

---

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.15 |
| External profiling | Python profiling/Tachyon sampling interface |
| Event-loop monitoring | `sys.monitoring` |
| Backend | FastAPI |
| Server | Uvicorn |
| System metrics | psutil |
| Frontend | React |
| Frontend tooling | Vite |
| Flamegraph visualization | D3-Flamegraph |
| Live communication | WebSockets |
| Snapshot storage | JSON |
| Differential profiler | Python |
| Folded-stack compiler | Python |
| Planned differential component | Rust |
| Development environment | Windows, PowerShell, VS Code |

The development environment has been tested with Python 3.15.3.

---

## 3. Requirement Completion Status

The following table tracks all 25 Infotact requirements.

| No. | Infotact requirement | Status | Implementation and remaining work |
|---:|---|---|---|
| 1 | External PID attachment | **Complete** | External process attachment and invalid PID handling tested. |
| 2 | External sampling engine | **Complete** | Representative five-second run captured 5,000 samples at approximately 1,000 samples/second with zero reported errors. |
| 3 | Async task-tree diagnostics | **Complete** | Async profiling workload with multiple tasks captured and inspected. |
| 4 | Coroutine await-chain diagnostics | **Complete** | Async-aware profiling and task/await-chain information validated. |
| 5 | OS thread-stack diagnostics | **Partial** | Multi-thread profiling works; comprehensive OS thread-stack acceptance validation remains. |
| 6 | Detect event-loop blockers exceeding 50 ms | **Complete** | Integrated `sys.monitoring` detector passed controlled 50 ms and 200 ms blocker tests. |
| 7 | Exact blocker attribution | **Partial** | Function-level attribution and `time.sleep` identification work; exact coroutine/task attribution remains. |
| 8 | Hidden blocker detection without changing target code | **Pending** | Hidden-blocker acceptance test against an unmodified target application remains. |
| 9 | Throughput degradation below 2% | **Pending** | Formal overhead benchmark remains. |
| 10 | Differential profiling | **Complete** | Before/after snapshot comparison, function-level changes, sampling accounting and readable reports implemented and validated. |
| 11 | Python differential compiler | **Partial** | Folded-stack compilation and comparison implemented and tested. Full-scale raw-stack aggregation and remaining acceptance validation remain. |
| 12 | Rust differential compiler | **Pending** | Rust implementation and parity validation remain. |
| 13 | React monitoring dashboard | **Partial** | React/Vite dashboard displays system metrics, blocker information, monitoring controls and flamegraph data. Remaining acceptance features need completion. |
| 14 | D3-Flamegraph integration | **Complete** | Flamegraph display, sizing, hover information, zoom and navigation tested. |
| 15 | WebSocket live streaming | **Complete** | Backend WebSocket streaming and frontend live updates implemented and validated. |
| 16 | Two-second live flamegraph refresh | **Complete** | Repeated flamegraph updates at the two-second interval validated. |
| 17 | Health-check timeout detection | **Pending** | Automatic health-check timeout detection remains. |
| 18 | Automatic hung-process snapshots | **Pending** | Automatic timeout-triggered diagnostic snapshots remain. |
| 19 | Thread and coroutine diagnostic dumps | **Partial** | Manual thread and asyncio snapshots captured and saved; automatic integration and comprehensive validation remain. |
| 20 | Dashboard search | **Pending** | Search and filtering remain. |
| 21 | Blocker alerts | **Pending** | Dashboard blocker alerts remain. |
| 22 | HTML export | **Pending** | Exportable HTML performance reports remain. |
| 23 | README and architecture documentation | **Partial** | README updated; separate complete architecture and final documentation remain. |
| 24 | Benchmark results and demo materials | **Partial** | Profiling screenshots and logs collected; formal benchmark and final demo materials remain. |
| 25 | Live-profiler snapshot storage and retrieval | **Complete** | JSON snapshot storage, metadata, listing and retrieval implemented and validated. |

### Current requirement summary

- **Complete:** 10
- **Partial:** 7
- **Pending:** 8
- **Total:** 25

A requirement is marked complete only when implementation, repeatable validation and supporting evidence are available.

---

## 4. Project Architecture

```text
TachyonPulse
│
├── External Python Target Process
│       │
│       └── External Sampling Engine
│
├── FastAPI Backend
│       │
│       ├── External Profiling CLI
│       ├── Live Profiler
│       ├── Event-Loop Blocker Detector
│       ├── Diagnostic Snapshot Manager
│       ├── Live Snapshot Storage
│       ├── Differential Profiler
│       └── Python Differential Compiler
│
├── WebSocket Communication
│       │
│       └── Live Flamegraph Updates
│
└── React Dashboard
        │
        ├── System Metrics
        ├── Monitoring Controls
        ├── Blocker Information
        ├── D3 Flamegraph
        └── Live Profiling Display
```

### Main backend modules

| File | Responsibility |
|---|---|
| `backend/app/main.py` | FastAPI application and API routes |
| `backend/app/blocker_detector.py` | Blocker detection functionality |
| `backend/app/blocker_detector_integrated.py` | Integrated `sys.monitoring` blocker detector |
| `backend/app/live_profiler.py` | Continuous external profiling service |
| `backend/app/live_snapshot_storage.py` | Snapshot persistence and retrieval |
| `backend/app/diagnostic_snapshots.py` | Thread and asyncio diagnostic snapshots |
| `backend/app/differential_profiler.py` | Before/after profiling comparison |
| `backend/app/python_differential_compiler.py` | Folded-stack compilation and comparison |
| `backend/tachyon_cli.py` | External PID profiling CLI |

---

## 5. Implemented Features and Validation

### 5.1 External PID Profiling

Implemented:
- Project-owned profiling CLI.
- External Python process attachment using PID.
- PID validation and invalid PID error handling.
- Configurable profiling duration and sampling options.
- Flamegraph output generation.

Representative validation:

```text
Samples: 5000
Duration: 5 seconds
Sampling rate: approximately 1000 samples/second
Errors: 0
```

Evidence: `evidence/01_external_attach/`

### 5.2 Async Profiling

Implemented and tested:
- Async profiling target workload.
- Concurrent asyncio tasks.
- Async-aware profiling.
- Task and coroutine stack inspection.

Test workload:

- `fast_task`
- `background_task`
- `mixed_task`

Evidence: `evidence/04_async_profiling/`

### 5.3 Multi-thread Profiling

Implemented:
- Multi-thread profiling test workload.
- External sampling of a running Python process.
- Worker function visibility in profiling output.

Evidence: `evidence/05_thread_profiling/`

### 5.4 Event-Loop Blocker Detection

Implemented:
- `sys.monitoring` integration.
- Configurable blocker threshold.
- Function-level blocker attribution.
- Identification of blocking operations such as `time.sleep`.
- FastAPI blocker monitoring endpoints.

Configured threshold:

```text
50 milliseconds
```

Controlled tests:
- 200 ms blocker detected.
- 50 ms blocker detected.

Evidence: `evidence/06_sys_monitoring/`

**Remaining:** Hidden-blocker acceptance testing without modifying target code and exact coroutine/task attribution.

### 5.5 React Dashboard and Flamegraph

Implemented:
- React and Vite dashboard.
- CPU and RAM metrics.
- Blocker information.
- Monitoring controls.
- Profiler status.
- D3 flamegraph integration.
- Flamegraph hover information.
- Zoom and navigation.
- Production frontend build.

Evidence: `evidence/07_react_dashboard/`

### 5.6 WebSocket Live Streaming

Implemented:
- Backend WebSocket endpoint.
- Live flamegraph snapshot streaming.
- Frontend WebSocket integration.
- Repeated flamegraph updates.
- Two-second refresh interval.

The live flamegraph is updated using successive profiling snapshots rather than remaining a single static display.

Evidence: `evidence/07_react_dashboard/`

### 5.7 Diagnostic Snapshots

Implemented:
- Manual thread diagnostic capture.
- Manual asyncio diagnostic capture.
- Saved diagnostic output.

Evidence: `evidence/diagnostic_snapshots/`

**Remaining:** Automatic diagnostic capture triggered by a health-check timeout.

### 5.8 Live Snapshot Storage and Retrieval

Implemented in:

`backend/app/live_snapshot_storage.py`

Capabilities:
- Save flamegraph snapshots as JSON.
- Record target PID and capture timestamp.
- Store session metadata and sample count.
- List stored snapshots.
- Retrieve individual snapshots.
- Expose snapshot operations through FastAPI.

Evidence: `evidence/08_snapshot_storage/`

### 5.9 Differential Profiling Engine

Implemented in:

`backend/app/differential_profiler.py`

Capabilities:
- Load before/after profiling snapshots.
- Resolve flamegraph string-table indexes.
- Traverse flamegraph trees.
- Aggregate function-level self and inclusive sample counts.
- Identify added functions.
- Identify removed functions.
- Identify changed functions.
- Identify unchanged functions.
- Calculate sample-share changes.
- Report metadata sampling events separately from expanded stack samples.
- Generate readable differential reports.

Validation:
- Eight focused unit tests passed.
- Matching-function comparison tested.
- Added and removed function detection tested.
- Changed sample counts tested.
- Real saved snapshots compared successfully.

Evidence: `evidence/10_differential_profiling/`

**Important:** Sample-count changes are profiling signals, not direct CPU-time measurements. Comparable capture conditions are necessary before interpreting a change as a performance regression.

### 5.10 Python Differential Compiler

Implemented in:

`backend/app/python_differential_compiler.py`

Capabilities:
- Convert flamegraph hierarchies into folded-stack paths.
- Resolve function names using string tables.
- Aggregate duplicate stack paths.
- Sum self-sample counts.
- Compare before and after folded-stack results.
- Identify added, removed, changed and unchanged paths.
- Calculate sample deltas.
- Generate readable reports.

Validation:
- Nine focused unit tests passed.
- String-table resolution tested.
- Duplicate-path aggregation tested.
- Added/removed/changed/unchanged paths tested.
- Real saved snapshots compiled and compared.
- Controlled sample increase correctly identified.
- Combined differential test suite: 17 tests passed.

Evidence: `evidence/11_python_differential_compiler/`

**Remaining:** Full-scale raw-stack aggregation and stress validation. Rust differential compiler remains pending.

---

## 6. Differential Sampling Interpretation

TachyonPulse distinguishes between:

- Metadata sampling events.
- Expanded stack samples.
- Function-level self-sample counts.
- Folded-stack path sample counts.

Async task expansion may produce multiple logical stack contributions from one sampling event. Therefore, metadata sample counts and expanded flamegraph stack counts must not be treated as interchangeable.

An increased sample count does not automatically establish a CPU performance regression. Capture duration, workload, sampling volume and sample share must be considered.

---

## 7. Repository Structure

```text
TachyonPulse/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── blocker_detector.py
│   │   ├── blocker_detector_integrated.py
│   │   ├── diagnostic_snapshots.py
│   │   ├── differential_profiler.py
│   │   ├── python_differential_compiler.py
│   │   ├── live_profiler.py
│   │   └── live_snapshot_storage.py
│   │
│   ├── tachyon_cli.py
│   ├── test_differential_profiler.py
│   ├── test_python_differential_compiler.py
│   └── test_real_snapshot_removal.py
│
├── data/
│   └── live_snapshots/
│
├── evidence/
│   ├── 01_external_attach/
│   ├── 04_async_profiling/
│   ├── 05_thread_profiling/
│   ├── 06_sys_monitoring/
│   ├── 07_react_dashboard/
│   ├── 08_snapshot_storage/
│   ├── 10_differential_profiling/
│   ├── 11_python_differential_compiler/
│   └── diagnostic_snapshots/
│
├── frontend/
│   ├── async_profiling_test_target.py
│   ├── multithread_profiling_test_target.py
│   └── dashboard/
│
├── backups/
├── README.md
└── .gitignore
```

This is a high-level structure; additional files and evidence may exist in individual directories.

---

## 8. Installation and Execution

### Prerequisites

- Windows with PowerShell.
- Python 3.15.
- Git.
- Node.js and npm.
- Required Python profiling/Tachyon sampling interface.

### Backend setup

```powershell
cd C:\TachyonPulse

py -3.15 -m venv .venv

.\.venv\Scripts\python.exe -m pip install fastapi uvicorn psutil
```

Ensure the profiling/Tachyon sampling interface is installed and available in the same Python environment.

Start the backend:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8003
```

API documentation:

```text
http://127.0.0.1:8003/docs
```

Health check:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8003/health"
```

### Frontend setup

Open another PowerShell terminal:

```powershell
cd C:\TachyonPulse\frontend\dashboard

npm install

npm run dev
```

For production build:

```powershell
npm run build
```

Open the local URL displayed by Vite.

### External profiling CLI

Inspect the CLI:

```powershell
cd C:\TachyonPulse

.\.venv\Scripts\python.exe .\backend\tachyon_cli.py --help

.\.venv\Scripts\python.exe .\backend\tachyon_cli.py attach --help
```

Use a valid PID belonging to a running Python process.

---

## 9. Backend API Overview

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Backend health |
| GET | `/system/metrics` | System metrics |
| GET | `/blockers` | Blocker information |
| POST | `/monitor/start` | Start blocker monitoring |
| POST | `/monitor/stop` | Stop blocker monitoring |
| GET | `/monitor/status` | Blocker-monitor status |
| POST | `/live-profiler/start?pid=<PID>` | Start live profiling |
| POST | `/live-profiler/stop` | Stop live profiling |
| GET | `/live-profiler/status` | Live-profiler status |
| POST | `/live-profiler/snapshot` | Save a snapshot |
| GET | `/live-profiler/snapshots` | List saved snapshots |
| GET | `/live-profiler/snapshots/{snapshot_id}` | Retrieve a snapshot |
| WebSocket | `/ws/flamegraph` | Stream live flamegraph snapshots |

Additional simulator routes are available for controlled CPU, memory and blocker workloads. Check `/docs` for current request parameters.

---

## 10. Testing Commands

Differential profiler tests:

```powershell
.\.venv\Scripts\python.exe -m unittest backend.test_differential_profiler -v
```

Python differential compiler tests:

```powershell
.\.venv\Scripts\python.exe -m unittest backend.test_python_differential_compiler -v
```

Combined differential tests:

```powershell
.\.venv\Scripts\python.exe -m unittest backend.test_differential_profiler backend.test_python_differential_compiler -v
```

Recorded combined result on 28 December 2026:

```text
17 tests passed
```

This result refers to the two differential test modules, not the entire project test suite.

Before committing:

```powershell
git status --short
git diff --check
```

---

## 11. Evidence Directory

| Directory | Evidence |
|---|---|
| `evidence/01_external_attach/` | External PID attachment and CLI |
| `evidence/04_async_profiling/` | Async profiling |
| `evidence/05_thread_profiling/` | Multi-thread profiling |
| `evidence/06_sys_monitoring/` | Blocker detection and attribution |
| `evidence/07_react_dashboard/` | React dashboard and live flamegraph |
| `evidence/08_snapshot_storage/` | Snapshot storage and retrieval |
| `evidence/10_differential_profiling/` | Differential profiling tests and real snapshots |
| `evidence/11_python_differential_compiler/` | Python compiler and folded-stack validation |
| `evidence/diagnostic_snapshots/` | Thread and coroutine diagnostic snapshots |

Evidence includes screenshots, logs and test outputs where available.

---

## 12. Remaining Development Work

The following requirements remain in the Infotact completion plan:

1. Finish Python differential compiler acceptance and higher-volume aggregation validation.
2. Implement the Rust differential compiler.
3. Validate Python/Rust differential output consistency.
4. Implement regression highlighting and regression detection.
5. Complete the remaining React dashboard acceptance requirements.
6. Implement health-check timeout detection.
7. Integrate automatic hung-process diagnostic snapshots.
8. Complete OS thread-stack validation.
9. Improve exact coroutine/task blocker attribution.
10. Implement dashboard search.
11. Implement blocker alerts.
12. Implement HTML export.
13. Perform the hidden-blocker test without changing target application code.
14. Benchmark profiler overhead and verify the under-2% target.
15. Finalize architecture documentation, benchmark report and demonstration materials.
16. Complete final integration testing, evidence review and GitHub synchronization.

The agreed development window runs through 6 January 2027. The submission date is 7 January 2027.

---

## 13. Engineering and Acceptance Principles

- Follow the official Infotact project requirements.
- Do not mark a requirement complete without implementation, repeatable validation and evidence.
- Do not claim zero overhead without a benchmark.
- Do not claim the hidden-blocker requirement is complete based only on a controlled blocker test.
- Do not treat metadata sample counts and expanded stack samples as identical.
- Do not interpret sample-count increases as direct CPU-time regressions.
- Distinguish manual diagnostic snapshots from automatic timeout-triggered snapshots.
- Preserve backups and keep unnecessary generated files out of Git.
- Record evidence for acceptance-critical functionality.
- Keep incomplete requirements marked Partial or Pending until their acceptance conditions are met.

---

## 14. Project Repository

**GitHub Repository:**  
https://github.com/casparrrkundu-source/infotact-project

**Project:** TachyonPulse — Zero-Overhead Production Async & Thread Profiler  
**Organization:** Infotact Solutions  
**Project status recorded:** 28 December 2026  
**Submission:** 7 January 2027

This README represents the implementation and validation status documented through 28 December 2026. It should be updated as additional requirements are implemented and accepted.
