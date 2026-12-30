# TachyonPulse

**Python Performance Monitoring and Profiling System**  
**Infotact Solutions — Frontier Python Engineering Project 2**

TachyonPulse is a Python performance monitoring and profiling system designed to diagnose performance bottlenecks in running Python applications, particularly applications involving asynchronous workloads (`asyncio`) and multiple operating-system threads.

The project combines external process profiling, event-loop blocker detection, diagnostic snapshots, differential performance analysis, live flamegraph visualization, and a React-based monitoring dashboard.

> **Project status: 31 December 2026**
>
> TachyonPulse is under active development and final acceptance testing. Ten of the 25 Infotact requirements are complete. The remaining requirements are being addressed according to the agreed completion schedule.
>
> The under-2% performance-overhead target and hidden-blocker acceptance test have not yet been demonstrated. No zero-overhead performance claim is made.

| Project information | Details |
|---|---|
| Organization | Infotact Solutions |
| Project | TachyonPulse |
| Development environment | Windows, PowerShell, VS Code |
| Python version | Python 3.15.3 |
| Repository | [GitHub Repository](https://github.com/casparrrkundu-source/infotact-project) |
| Development deadline | 6 January 2027 |
| Submission date | 7 January 2027 |

---

## 1. Project Objectives

The main objectives of TachyonPulse are:

1. Attach to running Python processes using their Process IDs without modifying target application code.
2. Capture Python execution stacks and asynchronous task information.
3. Diagnose operating-system thread execution.
4. Detect event-loop blocking operations using Python's `sys.monitoring` API.
5. Attribute blocking operations to responsible functions and execution contexts.
6. Compare before-and-after profiling snapshots.
7. Compile and analyze profiling data using Python and Rust components.
8. Generate flamegraph visualizations for performance analysis.
9. Stream live profiling information through WebSockets.
10. Capture diagnostic snapshots for unresponsive or hung processes.
11. Provide an interactive React monitoring dashboard.
12. Measure profiler performance overhead and validate the required performance target.

---

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.15 |
| Event-loop monitoring | `sys.monitoring` |
| Backend framework | FastAPI |
| API server | Uvicorn |
| System monitoring | psutil |
| Frontend | React |
| Frontend tooling | Vite |
| Visualization | D3-Flamegraph |
| Live communication | WebSockets |
| Snapshot storage | JSON |
| Differential analysis | Python |
| Differential compiler | Python and Rust |
| Development tools | VS Code, PowerShell, Git |

---

## 3. Infotact Requirement Completion Status

The project tracks all 25 acceptance requirements.

### Requirement summary

| Status | Count |
|---|---:|
| Complete | 10 |
| Partial | 8 |
| Pending | 7 |
| **Total** | **25** |

### Complete requirements

| No. | Requirement | Validation summary |
|---:|---|---|
| 1 | External PID attachment | External process attachment and invalid PID handling tested. |
| 2 | External sampling engine | Representative sampling tests completed, including approximately 1,000 samples/second. |
| 3 | Async task-tree diagnostics | Async profiling and task information tested. |
| 4 | Coroutine await-chain diagnostics | Coroutine and await-chain profiling tested. |
| 6 | 50 ms blocker detection | Controlled 50 ms and 200 ms blocker tests passed. |
| 13 | React monitoring dashboard | Live profiler integration, sample counter, flamegraph, monitoring controls and production build validated. |
| 14 | D3-Flamegraph integration | Flamegraph rendering and visualization integrated into the dashboard. |
| 15 | WebSocket live streaming | Live profiling snapshots streamed to the React dashboard. |
| 16 | Two-second flamegraph refresh | Two-second live update interval validated. |
| 25 | Live-profiler snapshot storage and retrieval | Persistent JSON snapshots, listing and retrieval validated. |

### Partial requirements

| No. | Requirement | Remaining work |
|---:|---|---|
| 5 | OS thread-stack diagnostics | Complete acceptance-level stack validation. |
| 7 | Exact blocker attribution | Validate attribution across representative blocking operations and execution contexts. |
| 10 | Differential profiling | Complete regression-specific acceptance tests and evidence. |
| 11 | Python differential compiler | Complete higher-volume raw-stack aggregation and scale validation. |
| 12 | Rust differential compiler | Complete scale testing and Python/Rust parity validation. |
| 19 | Thread/coroutine diagnostic dumps | Complete dump acceptance tests and verify diagnostic content. |
| 23 | README and architecture documentation | Finalize architecture, setup, usage and evidence documentation. |
| 24 | Benchmark and demo | Complete formal benchmark results and repeatable demonstration materials. |

### Pending requirements

| No. | Requirement | Planned work |
|---:|---|---|
| 8 | Hidden blocker detection | Demonstrate detection without modifying target application code. |
| 9 | Under-2% throughput degradation | Conduct repeatable baseline-versus-monitored benchmark. |
| 17 | Health-check timeout | Implement and validate health-check timeout handling. |
| 18 | Automatic hung-process snapshots | Automatically capture diagnostic snapshots when a process becomes unresponsive. |
| 20 | Dashboard search | Implement function search and filtering. |
| 21 | Blocker alerts | Implement dashboard blocker alerts. |
| 22 | HTML export | Generate and validate standalone HTML reports. |

**Acceptance rule:** A requirement is marked Complete only after implementation, repeatable validation and supporting evidence are available.

---

## 4. System Architecture

```text
                 TachyonPulse
                      |
          External Python Target
                      |
             External Profiler
                      |
                FastAPI Backend
                      |
       +--------------+--------------+
       |              |              |
   Live Profiler  Blocker Detector  Diagnostics
       |              |              |
       +--------------+--------------+
                      |
              Snapshot Storage
                      |
             Differential Engine
                      |
               WebSocket Stream
                      |
               React Dashboard
                      |
                D3 Flamegraph
```

### Main backend components

| Module | Responsibility |
|---|---|
| `backend/app/main.py` | FastAPI application and API routes |
| `backend/app/blocker_detector_integrated.py` | Integrated event-loop blocker detection |
| `backend/app/live_profiler.py` | Continuous external process profiling |
| `backend/app/live_snapshot_storage.py` | Persistent profiling snapshot storage |
| `backend/app/diagnostic_snapshots.py` | Thread and asyncio diagnostic snapshots |
| `backend/app/differential_profiler.py` | Before-and-after profiling comparison |
| `backend/app/python_differential_compiler.py` | Python folded-stack compilation and comparison |
| `backend/tachyon_cli.py` | External PID profiling command-line interface |

---

## 5. Implemented Features

### 5.1 External Process Profiling

TachyonPulse supports profiling an independently running Python process using its PID.

Implemented functionality:

- External process attachment.
- PID validation.
- Invalid PID handling.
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

### 5.2 Asynchronous Profiling

Implemented and tested:

- Async profiling workloads.
- Multiple concurrent asyncio tasks.
- Async-aware stack profiling.
- Task and coroutine information.

Evidence: `evidence/04_async_profiling/`

### 5.3 Multi-thread Profiling

Implemented:

- Multi-thread profiling test workloads.
- External sampling of a running Python process.
- Worker-function visibility in profiling output.

Comprehensive OS thread-stack acceptance validation remains in progress.

Evidence: `evidence/05_thread_profiling/`

### 5.4 Event-loop Blocker Detection

The integrated blocker detector uses Python's `sys.monitoring` API.

Implemented functionality:

- Event-loop blocker detection.
- 50 ms detection threshold.
- Function-level attribution.
- Identification of blocking operations such as `time.sleep`.
- FastAPI monitoring endpoints.

Controlled validation:

- 50 ms blocker detected.
- 200 ms blocker detected.
- Blocking function and operation information recorded.

Evidence: `evidence/06_sys_monitoring/`

### 5.5 React Monitoring Dashboard

The React dashboard integrates the backend monitoring services and provides:

- CPU and RAM metrics.
- Blocker information.
- Monitoring start and stop controls.
- Live profiler connection status.
- Target process PID.
- Actual live profiler sample counter.
- Last-update timestamp.
- Embedded D3 flamegraph visualization.

Dashboard validation completed on 31 December:

- WebSocket connection established.
- Live sample counter verified against backend profiler status.
- Flamegraph rendered successfully.
- Start Monitoring control validated.
- Stop Monitoring control validated.
- Frontend production build completed successfully.

Evidence:

`evidence/07_react_dashboard/`

Key screenshots:

- `react_dashboard_start_monitoring.png`
- `websocket_live_profiler_active.png`
- `websocket_live_profiler_status_count.png`

### 5.6 WebSocket Live Profiling

The backend streams profiling snapshots through:

```text
/ws/flamegraph
```

Implemented functionality:

- WebSocket connection.
- Live flamegraph snapshot transmission.
- React frontend integration.
- Automatic reconnection handling.
- Two-second update interval.

The dashboard displays the actual live profiler sample count from the backend status payload rather than confusing it with the flamegraph's aggregated sample value.

Evidence: `evidence/07_react_dashboard/`

### 5.7 Live Snapshot Storage

Implemented in:

`backend/app/live_snapshot_storage.py`

Capabilities:

- Save profiling snapshots as JSON.
- Record PID and capture timestamps.
- Store profiling metadata.
- List saved snapshots.
- Retrieve individual snapshots.

Evidence: `evidence/08_snapshot_storage/`

### 5.8 Differential Profiling

Implemented in:

`backend/app/differential_profiler.py`

Capabilities include:

- Before-and-after snapshot comparison.
- Function-level sample aggregation.
- Function change identification.
- Added and removed function detection.
- Sample-share comparisons.
- Differential report generation.

Regression-specific acceptance testing and evidence remain in progress.

### 5.9 Python Differential Compiler

Implemented in:

`backend/app/python_differential_compiler.py`

Capabilities include:

- Folded-stack path generation.
- Function-name resolution.
- Duplicate stack-path aggregation.
- Before-and-after stack comparison.
- Added, removed, changed and unchanged path identification.
- Sample-delta reporting.

Higher-volume raw-stack aggregation and scale validation remain scheduled.

### 5.10 Diagnostic Snapshots

Manual thread and asyncio diagnostic snapshot functionality has been developed and tested.

Remaining work includes completing acceptance validation and integrating automatic snapshot capture with health-check timeout and hung-process detection.

---

## 6. Installation and Execution

### Prerequisites

- Windows operating system.
- Python 3.15.
- Git.
- Node.js and npm.
- VS Code.
- Required profiling/sampling dependencies.

### Clone the repository

```powershell
git clone https://github.com/casparrrkundu-source/infotact-project.git

cd C:\TachyonPulse
```

### Create the Python environment

```powershell
py -3.15 -m venv .venv

.\.venv\Scripts\python.exe -m pip install fastapi uvicorn psutil
```

Install any additional profiling dependencies required by the project in the same virtual environment.

### Start the backend

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8003
```

Backend:

```text
http://127.0.0.1:8003
```

API documentation:

```text
http://127.0.0.1:8003/docs
```

### Start the React dashboard

Open a second PowerShell terminal:

```powershell
cd C:\TachyonPulse\frontend\dashboard

npm install

npm run dev
```

Open the local Vite URL displayed in the terminal.

### Production build

```powershell
npm run build
```

On PowerShell installations where npm.ps1 execution is blocked, use:

```powershell
npm.cmd run build
```

### External profiling CLI

```powershell
cd C:\TachyonPulse

.\.venv\Scripts\python.exe .\backend\tachyon_cli.py --help

.\.venv\Scripts\python.exe .\backend\tachyon_cli.py attach --help
```

Use a valid PID belonging to a running Python process.

---

## 7. Backend API Reference

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Backend health |
| GET | `/system/metrics` | CPU and RAM metrics |
| GET | `/blockers` | Blocker information |
| POST | `/monitor/start` | Start blocker monitoring |
| POST | `/monitor/stop` | Stop blocker monitoring |
| GET | `/monitor/status` | Monitoring status |
| POST | `/live-profiler/start?pid=<PID>` | Start live profiling |
| POST | `/live-profiler/stop` | Stop live profiling |
| GET | `/live-profiler/status` | Live profiler status |
| POST | `/live-profiler/snapshot` | Save a profiler snapshot |
| GET | `/live-profiler/snapshots` | List saved snapshots |
| GET | `/live-profiler/snapshots/{snapshot_id}` | Retrieve a snapshot |
| WebSocket | `/ws/flamegraph` | Live flamegraph streaming |

Refer to `/docs` for the current API parameters and response schemas.

---

## 8. Testing

Run focused differential profiling tests:

```powershell
.\.venv\Scripts\python.exe -m unittest backend.test_differential_profiler -v
```

Run Python compiler tests:

```powershell
.\.venv\Scripts\python.exe -m unittest backend.test_python_differential_compiler -v
```

Run both modules:

```powershell
.\.venv\Scripts\python.exe -m unittest backend.test_differential_profiler backend.test_python_differential_compiler -v
```

Validate backend syntax:

```powershell
.\.venv\Scripts\python.exe -m py_compile backend\app\main.py
```

Check Git changes:

```powershell
git status --short

git diff --check
```

These are focused test commands, not a claim that the entire project test suite has passed.

---

## 9. Evidence and Validation

The project maintains evidence folders for acceptance testing.

| Directory | Purpose |
|---|---|
| `evidence/01_external_attach/` | External PID attachment |
| `evidence/04_async_profiling/` | Async profiling |
| `evidence/05_thread_profiling/` | Multi-thread profiling |
| `evidence/06_sys_monitoring/` | Blocker detection and attribution |
| `evidence/07_react_dashboard/` | React dashboard and WebSocket visualization |
| `evidence/08_snapshot_storage/` | Snapshot persistence and retrieval |
| `evidence/10_differential_profiling/` | Differential profiler validation |
| `evidence/11_python_differential_compiler/` | Python compiler validation |
| `evidence/diagnostic_snapshots/` | Diagnostic snapshot outputs |

Additional evidence directories will be added as the remaining acceptance tests are completed.

---

## 10. Remaining Development Schedule

The remaining work follows the agreed Infotact completion plan.

| Date | Planned work | Requirements |
|---|---|---|
| 31 Dec 2026 | React dashboard completion and integration verification | #13–16 |
| 1 Jan 2027 | Health-check timeout implementation and validation | #17 |
| 2 Jan 2027 | Automatic hung-process snapshots | #18 |
| 3 Jan 2027 | Thread/coroutine diagnostics and exact attribution | #5, #7, #19 |
| 4 Jan 2027 | Dashboard search, blocker alerts and HTML export | #20, #21, #22 |
| 5 Jan 2027 | Hidden-blocker test and overhead benchmark | #8, #9 |
| 6 Jan 2027 | Differential/compiler validation, documentation and final integration | #10–12, #23, #24 |
| 7 Jan 2027 | Final submission to Infotact Solutions | Submission |

The development and finalization deadline is 6 January 2027. The following day is reserved for submission.

---

## 11. Final Acceptance Criteria

Before submission, the following must be reviewed:

- All 25 Infotact requirements.
- Repeatable validation for each completed requirement.
- Regression-specific differential profiling tests.
- Python and Rust compiler scale and parity tests.
- Hidden-blocker acceptance test.
- Measured throughput degradation against the under-2% target.
- Health-check timeout behaviour.
- Automatic hung-process diagnostic snapshots.
- Dashboard search, blocker alerts and HTML export.
- Final README and architecture documentation.
- Benchmark results and demonstration script.
- Complete evidence review.
- GitHub synchronization.

Any requirement that does not satisfy its acceptance conditions will remain marked Partial or Pending.

---

## 12. Engineering Principles

TachyonPulse development follows these principles:

1. Follow the official Infotact acceptance requirements.
2. Validate implementation through repeatable tests.
3. Preserve evidence for acceptance-critical functionality.
4. Avoid unsupported performance claims.
5. Distinguish manual diagnostic snapshots from automatic snapshots.
6. Keep differential profiling interpretations grounded in comparable sampling conditions.
7. Preserve backups and avoid staging unrelated files.
8. Maintain accurate Complete, Partial and Pending statuses.
9. Document known limitations honestly.
10. Synchronize validated changes with GitHub.

---

## 13. Repository

**GitHub Repository:**

https://github.com/casparrrkundu-source/infotact-project

**Branch:** `main`

**Latest dashboard integration commit:** `61bebdb`

**Project:** TachyonPulse  
**Organization:** Infotact Solutions  
**Submission deadline:** 7 January 2027

---

*TachyonPulse — Python Performance Monitoring and Profiling System.*
