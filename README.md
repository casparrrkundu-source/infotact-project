# TachyonPulse 🚀
### Zero-Overhead Production Async & Thread Profiler

**An external Python performance monitoring and profiling system built with Python 3.15, FastAPI and Tachyon sampling profiler.**

TachyonPulse is an observability and performance profiling project developed as part of the **Infotact Solutions Project Program**.

The project aims to help developers identify CPU-intensive functions, memory usage, event-loop blocking, thread-level performance issues and application bottlenecks in running Python applications.

The long-term objective is to develop a production-oriented profiler capable of attaching to running Python processes, collecting profiling data and presenting performance insights through an interactive dashboard.

> **Development status:** In Progress  
> **Project started:** 10 December 2026  
> **Latest progress update:** 20 December 2026

---

## 1. Project Objectives

The main objectives of TachyonPulse are:

- Attach a profiler to an already-running Python process using its PID.
- Collect statistical profiling samples using Python 3.15 profiling capabilities.
- Analyse CPU-intensive functions and application bottlenecks.
- Monitor system CPU and RAM usage.
- Detect event-loop blocking in asynchronous applications.
- Support profiling of asynchronous workloads and multiple threads.
- Generate flamegraph visualisations.
- Compare performance snapshots and identify regressions.
- Provide live monitoring through a WebSocket-connected dashboard.
- Generate diagnostic reports for performance investigations.

---

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.15 |
| Profiling engine | Python Tachyon sampling profiler |
| Backend framework | FastAPI |
| API server | Uvicorn |
| System monitoring | psutil |
| Frontend | HTML, CSS, JavaScript |
| Advanced dashboard (planned) | React |
| Flamegraph visualisation (planned) | D3-Flamegraph |
| Real-time communication (planned) | WebSocket |
| Version control | Git and GitHub |

---

## 3. Project Structure

```text
TachyonPulse/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── simulator.py
│   │   ├── blocker_detector.py
│   │   └── system_monitor.py
│   │
│   └── tachyon_cli.py
│
├── frontend/
│   ├── index.html
│   └── profiling_test_target.py
│
├── evidence/
│   ├── 01_external_attach/
│   ├── 02_system_monitoring/
│   ├── 03_blocker_detection/
│   └── 10_final_demo/
│
├── .gitignore
└── README.md
```

Additional directories and modules will be added as development progresses.

---

## 4. Features Implemented

The following features have been developed as of 20 December 2026.

### A. FastAPI Backend

- Created the FastAPI application.
- Implemented basic application health checking.
- Added API endpoints for monitoring and workload simulation.
- Configured CORS for frontend communication.

### B. Workload Simulator

Implemented simulation endpoints for:

- CPU-intensive workloads.
- Memory-intensive workloads.
- Event-loop blocking workloads.
- Memory clearing.

These endpoints help generate controlled workloads for profiling and testing.

### C. System Monitoring

Implemented CPU and RAM monitoring using `psutil`.

The monitoring API provides:

- CPU usage percentage.
- RAM usage percentage.
- Total system RAM.
- Available system RAM.

**API endpoint:**

`GET /system/metrics`

### D. Event-Loop Blocker Detection Foundation

Implemented a basic event-loop lag detection mechanism.

Current capabilities:

- Configurable detection threshold.
- Monitoring start and stop controls.
- Blocker count and delay information.
- API-based blocker status retrieval.

The current implementation detects event-loop delays. Exact coroutine-level attribution using `sys.monitoring` is still pending.

### E. Basic Monitoring Dashboard

Created a dark-themed TachyonPulse dashboard using HTML, CSS and JavaScript.

Current dashboard features:

- CPU usage display.
- RAM usage display.
- Total and available RAM.
- Event-loop blocker count.
- Latest blocker delay.
- Detection threshold.
- Monitoring status.
- Start and stop monitoring controls.
- Automatic metric refresh.

The current dashboard is a functional HTML/CSS/JavaScript foundation. React and D3-Flamegraph integration remain planned.

### F. External Tachyon Profiling

Verified the Python 3.15 Tachyon sampling profiler against a running Python process.

Successfully tested external PID attachment and HTML flamegraph generation.

### G. Custom TachyonPulse CLI

Created:

`backend/tachyon_cli.py`

The custom command-line interface provides:

- External process attachment by PID.
- Process existence validation.
- Configurable profiling duration.
- Configurable sampling rate.
- All-thread profiling option.
- Async-aware profiling option.
- HTML flamegraph output.
- Profiling execution status and error handling.

**Example command:**

```powershell
.\.venv\Scripts\python.exe backend\tachyon_cli.py attach 25232 --duration 5 --rate 1000 --all-threads
```

**Successful test results — 20 December 2026:**

| Metric | Result |
|---|---:|
| Target PID | 25232 |
| Profiling duration | 5 seconds |
| Configured sampling rate | 1000 Hz |
| Captured samples | 5,000 |
| Actual sampling rate | 999.94 samples/sec |
| Reported error rate | 0.00 |
| Flamegraph root functions | 2 |
| Unique strings | 24 |

Generated profiling report:

`evidence/01_external_attach/cli_flamegraph_25232.html`

The HTML flamegraph was successfully generated, verified and opened in a browser.

**Note:** The async-aware CLI option has been implemented but still requires a dedicated async workload test.

---

## 5. API Endpoints

The current backend includes the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application welcome and status |
| GET | `/health` | Backend health check |
| GET | `/system/metrics` | CPU and RAM metrics |
| GET | `/blockers` | Retrieve blocker information |
| POST | `/monitor/start` | Start blocker monitoring |
| POST | `/monitor/stop` | Stop blocker monitoring |
| GET | `/monitor/status` | Retrieve monitoring status |
| GET | `/simulate/cpu` | Simulate CPU workload |
| GET | `/simulate/memory` | Simulate memory workload |
| POST | `/simulate/memory/clear` | Clear simulated memory |
| GET | `/simulate/block` | Simulate event-loop blocking |

API documentation is available through FastAPI Swagger UI at:

`http://127.0.0.1:8003/docs`

---

## 6. Running the Project

### Requirements

- Python 3.15
- Windows PowerShell or a compatible terminal
- Git
- Required Python packages

### Step 1: Clone the repository

```powershell
git clone https://github.com/casparrrkundu-source/infotact-project.git
cd infotact-project
```

### Step 2: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 3: Install backend dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install fastapi uvicorn psutil
```

### Step 4: Start the backend

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --port 8003
```

### Step 5: Start the frontend

Open another PowerShell terminal:

```powershell
.\.venv\Scripts\python.exe -m http.server 5500 --directory frontend
```

### Step 6: Open the dashboard

`http://127.0.0.1:5500`

### Step 7: Open API documentation

`http://127.0.0.1:8003/docs`

---

## 7. Evidence and Testing

Testing evidence is maintained inside the `evidence/` directory.

Current evidence includes:

- External PID attachment screenshots.
- Tachyon profiler help and CLI screenshots.
- Invalid PID validation screenshots.
- Successful custom CLI execution.
- Generated HTML flamegraph.
- Flamegraph visualisation screenshots.

Additional evidence will be collected during each new implementation and testing milestone.

---

## 8. Remaining Work and Development Roadmap

The following tasks remain to fulfil the complete Infotact project requirements.

### Phase 1: Advanced Profiling

- [ ] Validate async-aware profiling with real asyncio workloads.
- [ ] Reconstruct asynchronous coroutine and await chains.
- [ ] Implement and validate multithread profiling.
- [ ] Collect and analyse OS thread stack information.
- [ ] Improve event-loop blocker detection.
- [ ] Investigate exact blocking coroutine/function attribution using `sys.monitoring`.

### Phase 2: Advanced Dashboard

- [ ] Integrate React frontend.
- [ ] Integrate D3-Flamegraph.
- [ ] Display static folded profiling data.
- [ ] Add interactive flamegraph navigation.
- [ ] Connect profiler output to the dashboard.

### Phase 3: Differential Profiling

- [ ] Capture baseline and comparison snapshots.
- [ ] Implement differential flamegraph generation.
- [ ] Identify performance regressions.
- [ ] Highlight changes in function execution costs.

### Phase 4: Real-Time Monitoring

- [ ] Implement WebSocket communication.
- [ ] Stream live profiling information.
- [ ] Target flamegraph refresh intervals of 2 seconds.
- [ ] Add real-time blocker notifications.

### Phase 5: Hung-Process Diagnostics

- [ ] Implement health-check timeout detection.
- [ ] Capture diagnostic thread snapshots.
- [ ] Collect coroutine diagnostic information where supported.
- [ ] Save diagnostic reports for investigation.

### Phase 6: Benchmarking and Final Packaging

- [ ] Benchmark target application performance with and without profiling.
- [ ] Measure profiling overhead.
- [ ] Evaluate the Infotact target of less than 2% throughput degradation.
- [ ] Complete integration testing.
- [ ] Add dashboard search and blocker alerts.
- [ ] Implement exportable HTML reports.
- [ ] Prepare final project documentation and demonstration.

---

## 9. Development Timeline

| Period | Planned work |
|---|---|
| 10–19 December 2026 | Initial backend, simulator, monitoring and external profiling foundation |
| 20–21 December | Custom profiling CLI and validation |
| 22 December | Async profiling |
| 23 December | Multithread profiling |
| 24–30 December | React/D3 dashboard, differential analysis and WebSocket streaming |
| 31 December–4 January | Hung-process diagnostics and reporting |
| 5–6 January | Benchmarking, integration and final packaging |

*This is the proposed development schedule, not a confirmed official submission deadline.*

---

## 10. Current Project Status

**Completed foundations:**
- FastAPI backend.
- Workload simulation.
- Basic system monitoring.
- Basic event-loop lag detection.
- Initial monitoring dashboard.
- External Tachyon profiling test.
- Custom TachyonPulse CLI.
- Profiling evidence and GitHub updates.

**Currently in progress:**
- Async-aware profiling validation.
- Advanced profiler functionality.
- React/D3 dashboard development.
- Differential and real-time profiling.

The project is under active development. Features will be marked complete only after implementation, testing and evidence collection.

---

## 11. Repository

**GitHub:**  
https://github.com/casparrrkundu-source/infotact-project

**Project:** TachyonPulse  
**Organisation:** Infotact Solutions  
**Domain:** Observability, APM & Interpreter Internals  
**Language:** Python 3.15

---

*Built as part of the Infotact Solutions project program. Development and testing are ongoing.*
