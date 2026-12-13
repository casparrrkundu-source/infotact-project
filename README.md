# ⚡ TachyonPulse
### Python Performance Monitoring and Profiling System

TachyonPulse is a Python-based performance monitoring and profiling system developed using FastAPI. It is designed to simulate workloads, analyze Python application performance, detect event-loop delays, and identify potential performance bottlenecks.

The project is currently under development, with a focus on building a practical performance monitoring and analysis platform.

## 🚀 Features Implemented

### 1. Workload Simulation
- CPU-intensive workload simulation.
- Memory consumption simulation.
- Event-loop blocking simulation.

### 2. Python Performance Profiling
- Sampling-based performance profiling.
- HTML flamegraph generation for visual performance analysis.

### 3. Event Loop Blocker Detection
- Background event-loop delay monitoring.
- Configurable delay threshold (default: 50 ms).
- Detection and recording of event-loop delays.
- Timestamp-based blocker tracking.

### 4. Monitoring API Controls
- Start event-loop monitoring.
- Stop event-loop monitoring.
- Check monitoring status.
- Retrieve detected blockers through API endpoints.

### 5. API Documentation
- REST API development using FastAPI.
- Interactive API testing through Swagger UI.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend framework |
| Uvicorn | ASGI server |
| asyncio | Asynchronous monitoring |
| Git & GitHub | Version control |
| Swagger UI | API documentation and testing |

## 📂 Project Structure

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
├── README.md
└── requirements.txt
```

## 🔗 Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Application health check |
| GET | `/simulate/cpu` | Simulate CPU workload |
| GET | `/simulate/memory` | Simulate memory workload |
| POST | `/simulate/memory/clear` | Clear simulated memory |
| GET | `/simulate/block` | Simulate event-loop blocking |
| GET | `/blockers` | Retrieve detected event-loop blockers |
| POST | `/monitor/start` | Start monitoring |
| POST | `/monitor/stop` | Stop monitoring |
| GET | `/monitor/status` | Check monitoring status |

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/casparrrkundu-source/infotact-project.git
```

### 2. Navigate to the project directory

```bash
cd infotact-project
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the application

```bash
python -m uvicorn backend.app.main:app --port 8003
```

### 6. Open API documentation

Visit:

http://127.0.0.1:8003/docs

## 🧪 Testing Completed

The following functionality has been tested successfully:

- FastAPI server starts successfully.
- Health check endpoint returns a successful response.
- CPU, memory, and blocking workload simulators respond successfully.
- Event-loop monitoring starts and stops through API endpoints.
- Monitoring status correctly reports whether monitoring is running.
- A simulated 200 ms blocking operation was detected.
- The blocker detector successfully recorded an event-loop delay exceeding the configured 50 ms threshold.

## 📌 Future Development Roadmap

The following features are planned but have not yet been implemented:

- [ ] System CPU usage monitoring.
- [ ] RAM utilization monitoring.
- [ ] Live system performance metrics API.
- [ ] Advanced performance analytics.
- [ ] Improved identification of performance bottlenecks.
- [ ] Performance visualization dashboard.
- [ ] Additional monitoring and reporting capabilities.

## 🎯 Project Objective

The objective of TachyonPulse is to build a practical Python performance monitoring and profiling platform that helps developers understand application behavior, detect performance issues, and improve application efficiency.

## 👨‍💻 Author

**TachyonPulse** – An ongoing Python performance monitoring and profiling project.

GitHub Repository:  
https://github.com/casparrrkundu-source/infotact-project

---

**TachyonPulse – Monitor. Analyze. Optimize.**
