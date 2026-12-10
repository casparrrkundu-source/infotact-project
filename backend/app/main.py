from fastapi import FastAPI
from datetime import datetime
from fastapi import Request
import time
from threading import Lock
app = FastAPI(
    title="TachyonPulse",
    description="Python Performance Monitoring and Profiling System",
    version="0.1.0"
)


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

request_stats = {
    "total_requests": 0,
    "total_duration_ms": 0.0,
    "by_route": {}
}

stats_lock = Lock()


@app.middleware("http")
async def performance_monitor(request: Request, call_next):
    start_time = time.perf_counter()
    status_code = 500

    try:
        response = await call_next(request)
        status_code = response.status_code
        return response

    finally:
        duration = (time.perf_counter() - start_time) * 1000

        if request.url.path != "/metrics":
            route = f"{request.method} {request.url.path}"

            with stats_lock:
                request_stats["total_requests"] += 1
                request_stats["total_duration_ms"] += duration

                if route not in request_stats["by_route"]:
                    request_stats["by_route"][route] = {
                        "count": 0,
                        "total_time_ms": 0.0,
                        "errors": 0
                    }

                stats = request_stats["by_route"][route]
                stats["count"] += 1
                stats["total_time_ms"] += duration

                if status_code >= 400:
                    stats["errors"] += 1


@app.get("/metrics")
def get_metrics():
    with stats_lock:
        total = request_stats["total_requests"]
        duration = request_stats["total_duration_ms"]

        return {
            "project": "TachyonPulse",
            "total_requests": total,
            "average_response_time_ms": (
                round(duration / total, 3) if total else 0
            ),
            "routes": request_stats["by_route"]
        }
