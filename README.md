# TachyonPulse 🚀
### Python Performance Monitoring and Profiling System

TachyonPulse is a Python-based performance monitoring and profiling system designed to simulate workloads, analyze application performance, and detect event-loop delays.

The project uses FastAPI and Python's asynchronous programming capabilities to provide workload simulation and performance monitoring through REST APIs.

## 🎯 Project Objectives

- Monitor Python application performance.
- Simulate CPU-intensive and memory-intensive workloads.
- Generate profiling reports and flamegraphs.
- Detect event-loop scheduling delays.
- Provide API endpoints to access performance monitoring results.

## 🛠️ Technology Stack

- **Language:** Python 3.15
- **Backend Framework:** FastAPI
- **ASGI Server:** Uvicorn
- **Asynchronous Programming:** asyncio
- **Performance Measurement:** time and time.perf_counter()
- **Version Control:** Git and GitHub

## ✨ Implemented Features

### 1. CPU Workload Simulation
Simulates CPU-intensive operations to observe application performance under computational load.

### 2. Memory Growth Simulation
Allocates and retains memory blocks to simulate memory consumption and provides an endpoint to clear the allocated memory.

### 3. Event-Loop Blocking Simulation
Introduces intentional blocking operations to test how event-loop delays affect asynchronous application execution.

### 4. Python Performance Profiling
Supports sampling-based profiling and flamegraph generation to visualize application performance and identify performance hotspots.

### 5. Event-Loop Blocker Detection
Implements a background monitoring system that measures event-loop scheduling delays.

- Default detection threshold: 50 milliseconds.
- Monitoring runs continuously in the background.
- Delays exceeding the threshold are recorded.
- Each detected event includes a timestamp, measured delay, and threshold.

### 6. Blocker Monitoring API
Provides a REST API endpoint to retrieve detected event-loop delays and monitoring statistics.

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application welcome endpoint |
| GET | `/health` | Health check |
| GET | `/simulate/cpu` | Simulate CPU-intensive workload |
| GET | `/simulate/memory` | Simulate memory growth |
| POST | `/simulate/memory/clear` | Clear simulated memory |
| GET | `/simulate/block` | Simulate event-loop blocking |
| GET | `/blockers` | Retrieve detected event-loop delays |

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/casparrrkundu-source/infotact-project.git
```

### 2. Navigate to the Project Directory

```bash
cd infotact-project
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Install Dependencies

```bash
.venv\Scripts\python.exe -m pip install fastapi uvicorn
```

### 5. Start the Application

```bash
.venv\Scripts\python.exe -m uvicorn backend.app.main:app --port 8002
```

The application will be available at:

`http://127.0.0.1:8002`

## 🧪 Testing the Application

### Test Event-Loop Blocking

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8002/simulate/block?milliseconds=200"
```

### Check Detected Blockers

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8002/blockers"
```

### Example Blocker Detection Response

```json
{
  "threshold_ms": 50,
  "total_blockers": 1,
  "blockers": [
    {
      "timestamp": "2026-12-13T05:24:40.573440",
      "delay_ms": 217.48,
      "threshold_ms": 50
    }
  ]
}
```

The measured delay above is an example from a successful test run.

## 📖 API Documentation

FastAPI automatically generates interactive API documentation.

After starting the server, open:

`http://127.0.0.1:8002/docs`

## 📁 Project Structure

```text
infotact-project/
│
├── backend/
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       ├── simulator.py
│       └── blocker_detector.py
│
├── .gitignore
└── README.md
```

## 🚧 Future Enhancements

- Start and stop monitoring through API endpoints.
- Advanced event-loop blocker analysis.
- Identification of specific blocking functions.
- Asynchronous task performance analysis.
- Differential flamegraph comparison.
- Live performance monitoring dashboard.
- WebSocket-based performance updates.
- Hung-process monitoring and reporting.

## 📌 Project Status

**Current Status: Core Workload Simulation, Performance Profiling, and Event-Loop Delay Detection Implemented.**

The project is under active development, with additional monitoring and analysis capabilities planned for future milestones.

## 👨‍💻 Author

Developed as part of an industrial training project.

**Project Name:** TachyonPulse  
**Repository:** https://github.com/casparrrkundu-source/infotact-project
