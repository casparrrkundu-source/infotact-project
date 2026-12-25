from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

from .simulator import router as simulator_router
from .blocker_detector_integrated import EventLoopBlockerDetector
from .system_monitor import get_system_metrics
app = FastAPI(
    title="TachyonPulse",
    description="Python Performance Monitoring and Profiling System",
    version="0.1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://127.0.0.1:5500",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connect the workload simulator
app.include_router(simulator_router)

blocker_detector = EventLoopBlockerDetector(threshold_ms=50)
@app.get("/system/metrics")
def system_metrics():
    return get_system_metrics()

@app.get("/")
def home():
    return {
        "project": "TachyonPulse",
        "message": "Welcome to TachyonPulse!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/blockers")
def get_blockers():
    return {
        "threshold_ms": blocker_detector.threshold_ms,
        "total_blockers": len(blocker_detector.get_blockers()),
        "blockers": blocker_detector.get_blockers()
    }


@app.post("/monitor/start")
async def start_monitoring():
    started = blocker_detector.start()

    return {
        "message": "Monitoring started" if started else "Monitoring is already running",
        "status": blocker_detector.get_status()
    }


@app.post("/monitor/stop")
async def stop_monitoring():
    stopped = await blocker_detector.stop()

    return {
        "message": "Monitoring stopped" if stopped else "Monitoring is not running",
        "status": blocker_detector.get_status()
    }


@app.get("/monitor/status")
def monitor_status():
    return blocker_detector.get_status()
