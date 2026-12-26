import asyncio
from datetime import datetime

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from .simulator import router as simulator_router
from .blocker_detector_integrated import EventLoopBlockerDetector
from .system_monitor import get_system_metrics
from .live_profiler import LiveProfilerService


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

# Existing event-loop blocker detector
blocker_detector = EventLoopBlockerDetector(threshold_ms=50)

# Continuous external profiler
live_profiler = LiveProfilerService()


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
    blockers = blocker_detector.get_blockers()

    return {
        "threshold_ms": blocker_detector.threshold_ms,
        "total_blockers": len(blockers),
        "blockers": blockers
    }


@app.post("/monitor/start")
async def start_monitoring():
    started = blocker_detector.start()

    return {
        "message": (
            "Monitoring started"
            if started
            else "Monitoring is already running"
        ),
        "status": blocker_detector.get_status()
    }


@app.post("/monitor/stop")
async def stop_monitoring():
    stopped = await blocker_detector.stop()

    return {
        "message": (
            "Monitoring stopped"
            if stopped
            else "Monitoring is not running"
        ),
        "status": blocker_detector.get_status()
    }


@app.get("/monitor/status")
def monitor_status():
    return blocker_detector.get_status()


# --------------------------------------------------
# Live external profiling API
# --------------------------------------------------

@app.post("/live-profiler/start")
def start_live_profiler(pid: int):
    try:
        result = live_profiler.start(pid)
        return {
            **result,
            "status": live_profiler.get_status()
        }
    except (ValueError, OSError, RuntimeError) as exc:
        return {
            "started": False,
            "error": str(exc),
            "status": live_profiler.get_status()
        }


@app.post("/live-profiler/stop")
def stop_live_profiler():
    result = live_profiler.stop()

    return {
        **result,
        "status": live_profiler.get_status()
    }


@app.get("/live-profiler/status")
def live_profiler_status():
    return live_profiler.get_status()


# --------------------------------------------------
# WebSocket flamegraph streaming
# --------------------------------------------------

@app.websocket("/ws/flamegraph")
async def flamegraph_websocket(websocket: WebSocket):
    await websocket.accept()

    try:
        while True:
            snapshot = live_profiler.get_snapshot()

            await websocket.send_json({
                "type": "flamegraph_snapshot",
                "timestamp": datetime.now().isoformat(),
                "data": snapshot
            })

            await asyncio.sleep(2)

    except WebSocketDisconnect:
        print("Flamegraph WebSocket client disconnected")

    except Exception as exc:
        print(f"Flamegraph WebSocket error: {exc}")

        try:
            await websocket.close(code=1011)
        except Exception:
            pass
