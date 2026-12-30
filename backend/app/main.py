import asyncio
import json
from datetime import datetime

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .simulator import router as simulator_router
from .blocker_detector_integrated import EventLoopBlockerDetector
from .system_monitor import get_system_metrics
from .live_profiler import LiveProfilerService
from .live_snapshot_storage import LiveSnapshotStorage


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
snapshot_storage = LiveSnapshotStorage()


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
# Live flamegraph snapshot storage API
# --------------------------------------------------

@app.post("/live-profiler/snapshot")
def save_live_snapshot():
    snapshot = live_profiler.get_snapshot()

    if not snapshot.get("available"):
        raise HTTPException(
            status_code=409,
            detail="No live profiling snapshot is available",
        )

    status = live_profiler.get_status()

    try:
        return snapshot_storage.save_snapshot(
            snapshot=snapshot,
            pid=snapshot["pid"],
            started_at=status["started_at"],
            sample_count=status["samples"],
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except OSError as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Could not save snapshot: {exc}",
        ) from exc


@app.get("/live-profiler/snapshots")
def list_live_snapshots():
    try:
        return {
            "total": len(snapshot_storage.list_snapshots()),
            "snapshots": snapshot_storage.list_snapshots(),
        }
    except OSError as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Could not list snapshots: {exc}",
        ) from exc


@app.get("/live-profiler/snapshots/{snapshot_id}")
def retrieve_live_snapshot(snapshot_id: str):
    try:
        snapshot = snapshot_storage.get_snapshot(snapshot_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except (OSError, json.JSONDecodeError) as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Could not read snapshot: {exc}",
        ) from exc

    if snapshot is None:
        raise HTTPException(
            status_code=404,
            detail="Snapshot not found",
        )

    return snapshot


# --------------------------------------------------
# WebSocket flamegraph streaming
# --------------------------------------------------

@app.websocket("/ws/flamegraph")
async def flamegraph_websocket(websocket: WebSocket):
    await websocket.accept()

    try:
        while True:
            # Get the latest flamegraph data
            snapshot = live_profiler.get_snapshot()

            # Get the actual profiler status and sample count
            status = live_profiler.get_status()

            await websocket.send_json({
                "type": "flamegraph_snapshot",
                "timestamp": datetime.now().isoformat(),
                "data": snapshot,
                "status": status,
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
