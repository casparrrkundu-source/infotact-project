# ⚡ TachyonPulse
### Python Performance Monitoring and Profiling System

TachyonPulse is a Python-based performance monitoring and profiling system developed using **FastAPI, Python, HTML, CSS, and JavaScript**. It is designed to monitor system resources, simulate workloads, detect event-loop blocking, and provide real-time performance information through a web-based dashboard.

**Project:** TachyonPulse  
**Internship Organization:** Infotact  
**Domain:** Python Development | Performance Monitoring  
**Version:** 0.1.0  
**Status:** In Development

---

## 🚀 Project Overview

TachyonPulse aims to help developers understand application performance and identify potential bottlenecks.

The system provides backend APIs for monitoring CPU and RAM utilization, simulating CPU and memory workloads, and detecting event-loop delays. A frontend dashboard displays live system metrics in an easy-to-understand interface.

## ✨ Features Implemented

### 1. FastAPI Backend
- Developed a REST API using FastAPI.
- Implemented health-check and monitoring endpoints.
- Integrated workload simulation and monitoring modules.

### 2. CPU Workload Simulation
- Simulates CPU-intensive workloads.
- Allows configurable simulation duration.

### 3. Memory Workload Simulation
- Simulates memory consumption.
- Supports configurable memory allocation.
- Includes an API to clear simulated memory.

### 4. Event-Loop Blocker Detection
- Detects event-loop delays.
- Uses a configurable blocking threshold of 50 milliseconds.
- Records detected delays and timestamps.

### 5. System CPU and RAM Monitoring
- Collects actual system CPU utilization.
- Monitors RAM usage percentage.
- Reports total and available RAM.

### 6. Live Web Dashboard
- Developed using HTML, CSS, and JavaScript.
- Displays CPU usage and RAM usage.
- Shows total and available system RAM.
- Automatically refreshes monitoring metrics.
- Connected to the FastAPI backend.

### 7. GitHub Integration
- Project source code maintained using Git and GitHub.
- Regular commits and repository updates.
- Updated project documentation.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| Psutil | System resource monitoring |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Live metric updates |
| Git & GitHub | Version control |

## 📁 Project Structure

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
│   └── index.html
│
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites
- Python
- Visual Studio Code
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/casparrrkundu-source/infotact-project.git
```

### Step 2: Open the Project Folder

```bash
cd infotact-project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

If installing dependencies individually:

```bash
pip install fastapi uvicorn psutil
```

### Step 5: Start the Backend

```bash
python -m uvicorn backend.app.main:app --port 8003
```

Backend URL:

http://127.0.0.1:8003

API Documentation:

http://127.0.0.1:8003/docs

### Step 6: Start the Frontend

Open a second terminal and run:

```bash
python -m http.server 5500 --directory frontend
```

Dashboard URL:

http://127.0.0.1:5500

**Note:** Keep both backend and frontend servers running while using the dashboard.

---

## 🔗 Important API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home endpoint |
| GET | `/health` | Backend health check |
| GET | `/blockers` | Event-loop blocker information |
| GET | `/monitor/status` | Monitoring status |
| POST | `/monitor/start` | Start monitoring |
| POST | `/monitor/stop` | Stop monitoring |
| GET | `/system/metrics` | System CPU and RAM metrics |
| GET | `/simulate/cpu` | Simulate CPU workload |
| GET | `/simulate/memory` | Simulate memory workload |
| POST | `/simulate/memory/clear` | Clear simulated memory |
| GET | `/simulate/block` | Simulate event-loop blocking |

## 📊 Dashboard Preview

The TachyonPulse dashboard currently displays:

- Live CPU utilization.
- Live RAM utilization.
- Total system RAM.
- Available system RAM.
- Automatically refreshed monitoring values.

The dashboard is being developed further to include event-loop blocker information and interactive monitoring controls.

## 🔮 Future Development Goals

The following improvements are planned:

1. Integrate event-loop blocker detection into the frontend dashboard.
2. Display total detected blockers and delay times.
3. Add interactive Start and Stop monitoring buttons.
4. Implement performance history and graphical charts.
5. Improve profiling and bottleneck analysis.
6. Enhance dashboard design and user experience.
7. Perform complete system testing and debugging.

## 🎯 Project Objective

The main objective of TachyonPulse is to develop a practical Python performance monitoring system that helps developers observe system resource usage, simulate workloads, identify event-loop delays, and understand application performance through a centralized dashboard.

---

## 👨‍💻 Developer

**Developed as part of the Infotact Internship Project.**

**Project Name:** TachyonPulse  
**Repository:** https://github.com/casparrrkundu-source/infotact-project

---

*Building a smarter way to monitor Python application performance.*
