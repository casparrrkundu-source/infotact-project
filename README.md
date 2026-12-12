# TachyonPulse 🚀
### Python Performance Monitoring & Profiling System

TachyonPulse is a Python-based performance monitoring and profiling project designed to analyze application performance, identify bottlenecks, and visualize profiling results.

## 🎯 Project Objectives
- Monitor Python application performance.
- Identify CPU-intensive operations.
- Simulate memory growth.
- Detect event-loop blocking.
- Profile running Python processes.
- Generate flamegraph visualizations.

## 🛠️ Technologies Used
- Python 3.15
- FastAPI
- Uvicorn
- Asyncio
- psutil
- Python Profiling API
- Git & GitHub

## ✨ Implemented Features
- FastAPI backend application.
- CPU workload simulation.
- Memory growth simulation and memory clearing.
- Event-loop blocking simulation.
- Live process profiling using PID attachment.
- Async-aware profiling.
- HTML flamegraph generation.

## 📂 Project Structure

```text
infotact-project/
├── backend/
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       └── simulator.py
├── .gitignore
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/casparrrkundu-source/infotact-project.git
```

Move into the project folder:

```bash
cd infotact-project
```

Create a virtual environment:

```bash
py -3.15 -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install fastapi "uvicorn[standard]" psutil
```

## ▶️ Run the Application

```bash
python -m uvicorn backend.app.main:app --port 8001
```

Open the API documentation:

http://127.0.0.1:8001/docs

## 📊 Run the Profiler

Replace `YOUR_PID` with your application's process ID:

```bash
python -m profiling.sampling attach --duration 10 --async-aware --flamegraph -o tachyonpulse_profile.html YOUR_PID
```

## 🚧 Project Status

**Currently in Development**

### Completed
1. FastAPI backend setup.
2. CPU, memory and event-loop blocking simulations.
3. Live Python process profiling.
4. Captured 10,000 profiling samples.
5. Generated an HTML flamegraph.
6. Created and published your GitHub README.
7. Corrected .gitignore.
8. Removed unwanted Python cache tracking.
9. Successfully synchronized local changes with GitHub.

### Upcoming
- Event-loop blocker detection.
- Advanced async task analysis.
- Differential flamegraph comparison.
- Live performance monitoring dashboard.
- WebSocket-based performance updates.

## 👨‍💻 Project Information

**Organization:** Infotact  
**Project:** TachyonPulse  
**Category:** Python Development | Performance Profiling

## 🎯 Future Goal

To develop a lightweight performance monitoring system that helps developers identify application bottlenecks and optimize Python applications.
