from fastapi import FastAPI
import asyncio
from datetime import datetime

from .simulator import router as simulator_router
from .blocker_detector import EventLoopBlockerDetector
app = FastAPI(
    title="TachyonPulse",
    description="Python Performance Monitoring and Profiling System",
    version="0.1.0"
)

# Connect the workload simulator
app.include_router(simulator_router)
blocker_detector = EventLoopBlockerDetector(threshold_ms=50)
@app.on_event("startup")
async def start_blocker_monitor():
    asyncio.create_task(blocker_detector.monitor())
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