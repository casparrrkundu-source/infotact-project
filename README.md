# TachyonPulse — Python Performance Monitoring and Profiling System

**TachyonPulse** is a Python performance monitoring and profiling system developed for the **Infotact Solutions** project. It is designed to inspect running Python applications, profile asynchronous and multithreaded workloads, identify event-loop blocking operations, and present profiling information through a live web dashboard.

> **Project status (27 December 2026):** Core external sampling, async profiling, controlled blocker detection, diagnostic snapshots, React dashboard integration, D3 flamegraph display, WebSocket streaming, two-second live flamegraph refresh, and live-profiler snapshot storage and retrieval have been implemented and tested. Differential profiling, hidden-blocker acceptance testing, automated hung-process snapshots, the under-2% overhead benchmark, and several dashboard features remain outstanding.

**Submission target:** 7 January 2027  
**Organisation:** Infotact Solutions  
**Repository:** https://github.com/casparrrkundu-source/infotact-project

---

## Contents

1. [Project objectives](#1-project-objectives)
2. [Technology stack](#2-technology-stack)
3. [Architecture and current capabilities](#3-architecture-and-current-capabilities)
4. [Infotact acceptance checklist](#4-infotact-acceptance-checklist)
5. [Completed work and validation evidence](#5-completed-work-and-validation-evidence)
6. [Project structure](#6-project-structure)
7. [Setup and run instructions](#7-setup-and-run-instructions)
8. [API endpoints](#8-api-endpoints)
9. [Evidence and validation policy](#9-evidence-and-validation-policy)
10. [Remaining work and development plan](#10-remaining-work-and-development-plan)
11. [Known limitations](#11-known-limitations)

---

## 1. Project objectives

TachyonPulse aims to provide a production-oriented profiling and monitoring workflow for Python applications:

- Attach an external sampler to an already-running Python process by PID.
- Collect stack samples from running processes, including asynchronous and multithreaded workloads.
- Reconstruct asyncio task trees and coroutine await-chain information.
- Detect event-loop blocking operations, including controlled blockers around the 50 ms threshold.
- Attribute blocking activity to the responsible function and operation.
- Stream live profiling snapshots to a React dashboard.
- Display profiling data as an interactive flamegraph.
- Compare profiling snapshots to identify performance regressions.
- Detect hung or unresponsive processes and capture diagnostic snapshots.
- Measure profiling overhead against the target of less than 2% throughput degradation.

The acceptance checklist in Section 4 is the source of truth for completion status. A feature is not marked complete merely because code exists: it must also pass repeatable validation, with evidence retained where applicable.

---

## 2. Technology stack

| Technology | Role |
|---|---|
| Python 3.15 | Backend, sampling orchestration and diagnostics |
| Python profiling sampling APIs | External process sampling and flamegraph data |
| `sys.monitoring` | Runtime event monitoring and controlled blocker attribution |
| FastAPI | HTTP API and WebSocket backend |
| Uvicorn | ASGI application server |
| psutil | Process validation and CPU/RAM metrics |
| asyncio | Async workload and event-loop testing |
| threading | Background sampler and multithreaded workload testing |
| React 19 | Monitoring dashboard |
| Vite 8 | Frontend development server and production build |
| D3-Flamegraph | Interactive flamegraph visualisation |
| WebSockets | Live flamegraph snapshot delivery |
| HTML, CSS and JavaScript | Dashboard and flamegraph presentation |
| Rust | Planned differential compiler component |
| Git and GitHub | Version control and project history |

Versions above describe the current development environment where specified; they are not a substitute for a pinned dependency manifest.

---

## 3. Architecture and current capabilities

### Backend

The FastAPI application provides system metrics, blocker-monitoring controls, live-profiler controls, and a WebSocket endpoint. The live profiler runs the external sampling operation in a background thread and protects flamegraph collection and snapshot generation with a lock.

The live-profiler service validates the requested PID with psutil before starting. It exposes status information including the target PID, running state, start timestamp, sample count, and any sampler error.

### External sampling

The project uses the Python profiling sampling APIs to attach to a separately running Python process. The sampler supports all-thread sampling and async-aware collection. The resulting flamegraph data includes a string table and hierarchical sample information.

### Event-loop blocker detection

The integrated blocker detector uses Python 3.15 `sys.monitoring` callbacks and a configurable threshold currently set to 50 ms. A controlled test has verified detection of a blocking `time.sleep()` operation. Current attribution identifies the function and operation; exact coroutine/task attribution and hidden-blocker acceptance testing remain incomplete.

### Diagnostics

The diagnostic snapshot manager can manually capture thread and asyncio task snapshots for a target PID and save metadata alongside the text dumps. Automatic capture triggered by a health-check timeout is not yet implemented.

### Dashboard and live flamegraph

The React dashboard displays system metrics and blocker information and embeds the existing D3 flamegraph HTML. The React application connects to the backend WebSocket, receives flamegraph snapshots, and forwards them to the embedded flamegraph using `postMessage`.

The backend sends snapshots every two seconds. Live dashboard testing confirmed that the sample count and flamegraph data update repeatedly while profiling is running.

---

## 4. Infotact acceptance checklist

Status is based on implementation and validation completed by **27 December 2026**.

**Status definitions**

- **Complete — validated:** Implemented and passed the relevant test; evidence is available where required.
- **Partial:** Some implementation or controlled validation exists, but the full acceptance condition is not yet demonstrated.
- **Pending:** Not yet implemented or not yet validated.

| # | Infotact requirement | Status | Current result / remaining acceptance work |
|---:|---|---|---|
| 1 | External PID attachment | **Complete — validated** | CLI attached to a separate Python process; invalid PID handling and generated flamegraph tested. |
| 2 | External sampling engine | **Complete — validated** | External sampling tested at approximately 1,000 samples/sec with zero reported sampling errors in the recorded runs. |
| 3 | Async task-tree diagnostics | **Complete — validated** | Async-aware profiling and diagnostic snapshots exposed multiple asyncio tasks and their frames. |
| 4 | Coroutine await-chain diagnostics | **Complete — validated** | Async snapshot output showed task/coroutine frames and await paths for the test workload. Broader acceptance coverage can still be expanded. |
| 5 | OS thread-stack diagnostics | **Partial** | Thread profiling and a thread snapshot were tested; comprehensive multi-worker thread-stack snapshot validation remains. |
| 6 | Detect hidden 50 ms `time.sleep()` blocker | **Complete — controlled test** | A controlled 50 ms blocking workload was detected above the configured 50 ms threshold. |
| 7 | Exact blocker attribution | **Partial** | Function-level and `time.sleep` operation attribution work in the controlled test; exact coroutine/task attribution is not yet demonstrated. |
| 8 | Hidden blocker test without changing target code | **Pending** | Must detect the blocker in an independently running target without adding test-specific instrumentation to that target. |
| 9 | Under 2% throughput degradation benchmark | **Pending** | Baseline and profiled throughput benchmark, repeatable test conditions, and recorded results are still required. |
| 10 | Differential profiling | **Pending** | Before/after snapshot comparison and regression output remain to be implemented and validated. |
| 11 | Python differential compiler | **Pending** | Python differential compiler remains to be implemented and tested. |
| 12 | Rust differential compiler | **Pending** | Rust component remains to be implemented and tested. |
| 13 | React monitoring dashboard | **Partial** | React dashboard, system metrics, blocker information, controls, and live-profiler status are present; remaining dashboard acceptance features are listed below. |
| 14 | D3-Flamegraph integration | **Complete — validated** | Existing D3 flamegraph is embedded in the React dashboard; visual rendering and interactions were tested. |
| 15 | WebSocket live streaming | **Complete — validated** | Backend WebSocket snapshots are received by React and forwarded to the flamegraph iframe. |
| 16 | Two-second live flamegraph refresh | **Complete — validated** | Repeated live updates were observed and confirmed at the two-second streaming interval. |
| 17 | Health-check timeout detection | **Pending** | Timeout detection and the corresponding hung-process workflow remain to be implemented. |
| 18 | Automatic hung-process snapshots | **Pending** | Snapshot capture must be triggered automatically when the health-check timeout condition is reached. |
| 19 | Thread/coroutine diagnostic dumps | **Partial** | Manual thread and async diagnostic snapshots work; automated triggering and comprehensive multi-worker validation remain. |
| 20 | Dashboard search | **Pending** | Search/filter functionality required by the acceptance checklist remains. |
| 21 | Blocker alerts | **Pending** | Dashboard alerting for detected blockers remains. |
| 22 | HTML export | **Pending** | Dashboard/report export acceptance remains. |
| 23 | README and architecture documentation | **Partial** | This README is being updated; a complete architecture document and final verified run/submission documentation remain. |
| 24 | Benchmarks and demo materials | **Partial** | Profiling reports, screenshots and logs exist; formal overhead benchmarks and final demonstration package remain. |
| 25 | Live-profiler snapshot storage and retrieval | **Complete - validated** | Saved, listed and retrieved a live flamegraph snapshot through the API; metadata and JSON persistence verified; 14 automated tests passed and evidence recorded. |

**Current checklist count: 9 complete, 6 partial, 10 pending (25 total).** These counts reflect the acceptance status, not the number of source files or commits.

---

## 5. Completed work and validation evidence

### 5.1 External PID attachment and sampling

- Added the custom CLI at `backend/tachyon_cli.py`.
- Tested attachment to a separately running Python process.
- Tested invalid PID handling.
- Ran a five-second sampling session at approximately 1,000 samples/sec.
- Generated HTML flamegraph output.
- Recorded a representative run of 5,000 samples over five seconds with zero reported sampling errors.

Evidence: `evidence/01_external_attach/`

### 5.2 Async profiling

- Added `frontend/async_profiling_test_target.py`.
- Created a workload with multiple asyncio tasks, including `fast_task`, `background_task`, and `mixed_task`.
- Ran async-aware external profiling.
- Inspected the generated flamegraph and task-related frames.
- Recorded a representative five-second run with 5,000 samples and zero reported sampling errors.

Evidence: `evidence/04_async_profiling/`

### 5.3 Multithread profiling

- Added `frontend/multithread_profiling_test_target.py`.
- Created CPU, calculation and background worker threads.
- Ran external profiling with all-thread sampling.
- Verified worker function names in the resulting flamegraph.
- Recorded a representative five-second run with 5,000 samples and zero reported sampling errors.

Evidence: `evidence/05_thread_profiling/`

### 5.4 Blocker detection and attribution

- Tested Python 3.15 `sys.monitoring` availability.
- Created controlled blocker-attribution experiments.
- Integrated the sys.monitoring-based detector into the FastAPI application.
- Verified a controlled 200 ms blocker.
- Verified a controlled 50 ms blocker against the configured 50 ms threshold.
- Confirmed function-level attribution and `time.sleep` operation identification.

Evidence: `evidence/06_sys_monitoring/`

**Important limitation:** these controlled tests do not yet satisfy the separate hidden-blocker requirement or prove exact coroutine/task attribution.

### 5.5 Manual diagnostic snapshots

- Added `backend/app/diagnostic_snapshots.py`.
- Captured thread and async snapshots for running Python processes.
- Saved timestamped dump files and snapshot metadata.
- Validated an asyncio workload with multiple tasks.
- Confirmed a successful snapshot result with no capture errors for the tested workload.

Evidence: `evidence/diagnostic_snapshots/`

### 5.6 React dashboard and D3 flamegraph

- Created the React/Vite application in `frontend/dashboard/`.
- Added system metrics, blocker information, monitoring controls and live-profiler status.
- Integrated the existing D3 flamegraph HTML in an iframe.
- Tested flamegraph visibility, sizing, hover information, zoom and reset interactions.
- Confirmed the React production build succeeds.

Evidence: `evidence/07_react_dashboard/`

### 5.7 WebSocket live flamegraph

- Added `backend/app/live_profiler.py` for continuous background sampling.
- Added live-profiler start, stop and status API endpoints.
- Added the `/ws/flamegraph` WebSocket endpoint.
- Added React WebSocket connection, reconnect handling and iframe snapshot delivery.
- Added live snapshot handling to `frontend/dashboard/public/async-flamegraph.html`.
- Tested multiple successive WebSocket snapshots.
- Confirmed the dashboard displayed a connected WebSocket, target PID, increasing sample count and changing flamegraph.
- Confirmed repeated live flamegraph updates at the two-second interval.
- Tested clean profiler shutdown.
- Improved PID validation and thread-safe sample-count access.

Evidence:
- `evidence/07_react_dashboard/websocket_three_snapshots.png`
- `evidence/07_react_dashboard/websocket_live_flamegraph.png`

### 5.8 Latest verified repository milestone

The live WebSocket flamegraph work was committed and pushed to `main`:

- Commit: `0dbf7d3`
- Message: `Add live WebSocket flamegraph streaming`
- Six files changed; two WebSocket evidence screenshots included.
- Local branch was confirmed up to date with `origin/main` after the push.

---

### 5.9 Live-profiler snapshot storage and retrieval

- Added `backend/app/live_snapshot_storage.py` for persistent JSON snapshot storage.
- Added snapshot metadata: snapshot ID, target PID, capture timestamp, session start time and sample count.
- Added atomic JSON file saving and snapshot listing and retrieval.
- Added `POST /live-profiler/snapshot` to save the current live flamegraph.
- Added `GET /live-profiler/snapshots` to list saved snapshots.
- Added `GET /live-profiler/snapshots/{snapshot_id}` to retrieve a saved snapshot.
- Verified a real profiling session against target PID `65432`.
- Saved and retrieved snapshot `snapshot_20261227T131040_951f42804138`.
- Verified 76,053 samples, valid JSON persistence, 59 string entries and one thread entry.
- Passed 8 storage tests and 6 API route tests.
- Python syntax validation and `git diff --check` completed.

Evidence: `evidence/08_snapshot_storage/`

Implementation and live API validation are complete. This manual snapshot workflow does not yet implement automatic snapshots triggered by a health-check timeout.

---

## 6. Project structure

The following is a high-level map of the current project. Evidence and test files may expand as development continues.

Additional snapshot-storage files:

- `backend/app/live_snapshot_storage.py`
- `backend/test_live_snapshot_storage.py`
- `backend/test_live_snapshot_api.py`
- `evidence/08_snapshot_storage/`

```text
TachyonPulse/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── blocker_detector.py
│   │   ├── blocker_detector_integrated.py
│   │   ├── diagnostic_snapshots.py
│   │   ├── live_profiler.py
│   │   ├── simulator.py
│   │   └── system_monitor.py
│   └── tachyon_cli.py
│
├── frontend/
│   ├── index.html
│   ├── async_profiling_test_target.py
│   ├── multithread_profiling_test_target.py
│   └── dashboard/
│       ├── public/
│       │   └── async-flamegraph.html
│       └── src/
│           ├── App.jsx
│           ├── App.css
│           ├── index.css
│           └── main.jsx
│
├── evidence/
│   ├── 01_external_attach/
│   ├── 04_async_profiling/
│   ├── 05_thread_profiling/
│   ├── 06_sys_monitoring/
│   ├── 07_react_dashboard/
│   └── diagnostic_snapshots/
│
├── README.md
└── .gitignore
```

---

## 7. Setup and run instructions

### Prerequisites

- Windows PowerShell (commands below use the Windows virtual environment path).
- Python 3.15 and the project virtual environment at `.venv/`.
- Node.js and npm for the React dashboard.
- Project Python and npm dependencies installed.

### Start the backend

From the repository root:

```powershell
Set-Location C:\TachyonPulse

.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8003 --reload --ws websockets-sansio
```

The explicit `websockets-sansio` setting is used in the tested development environment for the WebSocket endpoint.

- API root: http://127.0.0.1:8003/
- Interactive API documentation: http://127.0.0.1:8003/docs
- Health endpoint: http://127.0.0.1:8003/health

### Start the React dashboard

Open a second PowerShell window:

```powershell
Set-Location C:\TachyonPulse\frontend\dashboard
npm.cmd run dev
```

Open the Vite URL shown in the terminal, normally:

http://localhost:5173/

### Build the dashboard

```powershell
Set-Location C:\TachyonPulse\frontend\dashboard
npm.cmd run build
```

The production build was successfully tested on 26 December 2026.

### Use the live profiler API

Start profiling a running Python process (replace `<PID>` with the target process ID):

```powershell
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8003/live-profiler/start?pid=<PID>"
```

Check status:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8003/live-profiler/status"
```

Stop profiling:

```powershell
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8003/live-profiler/stop"
```

The dashboard connects to the backend WebSocket at:

`ws://127.0.0.1:8003/ws/flamegraph`

### Use the profiling CLI

Show available commands:

```powershell
.\.venv\Scripts\python.exe backend\tachyon_cli.py --help
```

Inspect the attach command and its available options:

```powershell
.\.venv\Scripts\python.exe backend\tachyon_cli.py attach --help
```

Use a valid PID belonging to a running Python process. The CLI supports configurable duration and sampling rate, and the available async/thread options should be checked with its help output.

---

## 8. API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application welcome/status response |
| GET | `/health` | Backend health response |
| GET | `/system/metrics` | System CPU and memory metrics |
| GET | `/blockers` | Detected blocker information |
| POST | `/monitor/start` | Start event-loop blocker monitoring |
| POST | `/monitor/stop` | Stop event-loop blocker monitoring |
| GET | `/monitor/status` | Blocker-monitor status |
| POST | `/live-profiler/start?pid=<PID>` | Start external profiling for a target PID |
| POST | `/live-profiler/stop` | Stop the live profiler |
| GET | `/live-profiler/status` | Live-profiler status and sample count |
| POST | `/live-profiler/snapshot` | Save the current live flamegraph and metadata |
| GET | `/live-profiler/snapshots` | List saved live-profiler snapshots |
| GET | `/live-profiler/snapshots/{snapshot_id}` | Retrieve a saved snapshot and its flamegraph |
| WebSocket | `/ws/flamegraph` | Stream flamegraph snapshots every two seconds |

The workload simulator also exposes the routes registered by `backend/app/simulator.py`; use the interactive API documentation at `/docs` for the current request schemas.

---

## 9. Evidence and validation policy

Evidence is stored under `evidence/`. Relevant current locations include:

| Location | Evidence |
|---|---|
| `evidence/01_external_attach/` | CLI attachment output, generated flamegraph and screenshots |
| `evidence/04_async_profiling/` | Async profiling output and flamegraph |
| `evidence/05_thread_profiling/` | Multithread profiling output and flamegraph |
| `evidence/06_sys_monitoring/` | Controlled blocker attribution and 50 ms test logs/screenshots |
| `evidence/07_react_dashboard/` | React dashboard, D3 integration, stop-monitoring and WebSocket screenshots |
| `evidence/diagnostic_snapshots/` | Manual thread/async dump validation and metadata |

The project follows these validation rules:

1. A feature is not marked complete solely because its source code exists.
2. The relevant behavior must be tested with a repeatable procedure.
3. Evidence should be saved for acceptance-critical demonstrations.
4. Controlled tests must be distinguished from hidden-target or production-like acceptance tests.
5. Performance targets must be supported by measured results, not assumptions.

---

## 10. Remaining work and development plan

The following work remains before final submission. The order below follows the current development plan and may be adjusted to resolve integration or test findings.

| Planned date | Focus | Required result |
|---|---|---|
| 27 Dec 2026 | Snapshot storage and profiling metadata | Persist snapshots and metadata; test retrieval and consistency. |
| 28 Dec | Differential engine | Compare before/after snapshots and produce meaningful differences. |
| 29 Dec | Regression highlighting and Rust component | Highlight regressions; implement and validate the Rust differential component. |
| 30 Dec | WebSocket integration hardening | Validate connection lifecycle, error handling and data consistency. |
| 31 Dec | Live dashboard completion | Finish dashboard integration and verify two-second updates under repeatable conditions. |
| 1 Jan 2027 | Health-check timeout | Detect a target that fails the configured health check. |
| 2 Jan | Automatic hung-process snapshots | Trigger and save diagnostic snapshots on timeout. |
| 3 Jan | Thread/coroutine diagnostic dumps | Complete multi-thread validation and automated diagnostic workflow. |
| 4 Jan | Search, alerts and HTML export | Implement and test dashboard search, blocker alerts and export. |
| 5 Jan | Integration and acceptance testing | Run hidden-blocker test, overhead benchmark and end-to-end regression tests. |
| 6 Jan | Final fixes and submission preparation | Complete README/architecture/run docs, evidence, benchmarks and demo materials. |
| 7 Jan | Submission | Reserved for Infotact submission. |

### Outstanding acceptance work in detail

- **Thread diagnostics:** demonstrate snapshots containing the expected multiple worker-thread stacks.
- **Exact blocker attribution:** improve from function/operation-level attribution to the required coroutine/task attribution.
- **Hidden blocker:** detect a blocking operation in a target process without modifying the target application code.
- **Overhead benchmark:** compare baseline and profiled throughput under documented, repeatable conditions; determine whether degradation is below 2%.
- **Differential profiling:** store baseline and comparison snapshots, implement the Python compiler, implement the Rust component, and validate regression highlighting.
- **Dashboard:** complete search, blocker alerts and HTML export; perform full integration testing.
- **Hung-process handling:** implement health-check timeout detection and automatic thread/coroutine snapshot capture.
- **Documentation and demo:** add a complete architecture document, verified setup instructions, benchmark report, final screenshots/logs and a repeatable demonstration script.

---

## 11. Known limitations

- Blocker attribution currently demonstrates function and operation identification in a controlled test; exact coroutine/task attribution is not yet complete.
- The 50 ms blocker result is a controlled acceptance test, not yet proof of hidden-blocker detection in an unmodified target.
- Comprehensive multi-worker OS thread-stack snapshot validation remains outstanding.
- Manual diagnostic snapshot capture works; automatic capture on health-check timeout remains pending.
- The under-2% throughput degradation target has not yet been benchmarked and is not claimed as achieved.
- Differential Python/Rust compilation, regression highlighting, dashboard search, blocker alerts and HTML export remain outstanding.
- The live profiler is designed to sample a target Python process; the in-process `sys.monitoring` blocker detector and external sampling engine are separate mechanisms.

---

## Project information

- **Project:** TachyonPulse
- **Domain:** Python Performance Monitoring and Profiling
- **Organisation:** Infotact Solutions
- **Current status:** In development; acceptance checklist tracked above
- **Submission target:** 7 January 2027
- **GitHub:** https://github.com/casparrrkundu-source/infotact-project
