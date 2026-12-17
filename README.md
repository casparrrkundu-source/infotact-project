# TachyonPulse – Python Performance Monitoring and Profiling System

TachyonPulse is a Python-based performance monitoring and profiling system designed to simulate workloads, analyze application performance, detect event-loop delays, and monitor system resource utilization.

The project uses **FastAPI** to provide APIs for performance testing and monitoring.

## 🚀 Project Overview

TachyonPulse aims to help developers understand application performance, identify potential bottlenecks, and monitor CPU and memory utilization through a centralized monitoring system.

## ✅ Features Implemented

### 1. FastAPI Backend
- Developed the backend using FastAPI.
- Integrated API endpoints for workload simulation and performance monitoring.
- Added a health-check endpoint.
- Enabled interactive API documentation using Swagger UI.

### 2. Workload Simulation
- CPU workload simulation.
- Memory allocation simulation.
- Memory clearing functionality.
- Event-loop blocking simulation.

### 3. Performance Profiling
- Implemented sampling-based performance profiling.
- Generated HTML flamegraph output for performance analysis.

### 4. Event Loop Blocker Detection
- Developed an Event Loop Blocker Detector.
- Configured a default delay threshold of 50 milliseconds.
- Implemented background event-loop delay monitoring.
- Recorded detected delays with timestamps.
- Added monitoring start, stop, and status APIs.

### 5. System Performance Monitoring
- Integrated the `psutil` Python library.
- Implemented actual system CPU usage monitoring.
- Implemented RAM utilization monitoring.
- Added total RAM and available RAM information.
- Created the `/system/metrics` API endpoint.
- Successfully tested the endpoint through Swagger UI with HTTP 200.

## 🛠️ Technology Stack

- **Language:** Python
- **Backend Framework:** FastAPI
- **Server:** Uvicorn
- **System Monitoring:** psutil
- **Asynchronous Programming:** asyncio
- **Performance Profiling:** Python profiling tools
- **API Testing:** Swagger UI
- **Version Control:** Git and GitHub

## 📂 Project Structure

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
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/casparrrkundu-source/infotact-project.git
```

### 2. Navigate to the Project Folder

```bash
cd infotact-project
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI Server

On Windows, using the project's virtual environment:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --port 8003
```

### 5. Open API Documentation

Visit:

http://127.0.0.1:8003/docs

## 🔗 Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Backend health check |
| GET | `/simulate/cpu` | Simulate CPU workload |
| GET | `/simulate/memory` | Simulate memory allocation |
| POST | `/simulate/memory/clear` | Clear simulated memory |
| GET | `/simulate/block` | Simulate event-loop blocking |
| GET | `/blockers` | Retrieve detected blockers |
| POST | `/monitor/start` | Start blocker monitoring |
| POST | `/monitor/stop` | Stop blocker monitoring |
| GET | `/monitor/status` | Check monitoring status |
| GET | `/system/metrics` | Retrieve CPU and RAM metrics |

## 🔮 Future Goals

The following features are planned for future development:

1. **Live Performance Dashboard**
   - Develop a user-friendly dashboard.
   - Display CPU and RAM utilization dynamically.
   - Show real-time performance information.

2. **Advanced System Monitoring**
   - Improve continuous CPU and RAM monitoring.
   - Add more system resource metrics.

3. **Performance Analytics**
   - Analyze historical performance data.
   - Identify performance trends and resource bottlenecks.

4. **Advanced Bottleneck Detection**
   - Improve identification of performance-related issues.
   - Provide more detailed diagnostic information.

5. **Visualization and Reporting**
   - Add interactive charts and graphs.
   - Generate performance reports.

6. **Testing and Optimization**
   - Perform comprehensive testing.
   - Improve reliability and application performance.

## 📊 Current Project Status

**Backend Development and Basic System Monitoring – In Progress**

The core backend, workload simulators, profiling functionality, event-loop blocker detection, and basic system CPU/RAM metrics API have been implemented and tested successfully.

The live performance dashboard, advanced analytics, and additional monitoring capabilities are planned for upcoming development.

## 🎯 Project Objective

The main objective of TachyonPulse is to develop a practical Python performance monitoring and profiling platform that helps developers monitor system resources, analyze application behavior, and understand performance bottlenecks.

## 👨‍💻 Author

Developed as part of the Infotact internship project.

**GitHub Repository:**  
https://github.com/casparrrkundu-source/infotact-project

---

*This project is currently under active development.*
