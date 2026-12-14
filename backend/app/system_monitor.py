import psutil


def get_system_metrics():
    # Get CPU usage percentage
    cpu_usage = psutil.cpu_percent(interval=1)

    # Get RAM information
    memory = psutil.virtual_memory()

    return {
        "cpu_usage_percent": cpu_usage,
        "ram_usage_percent": memory.percent,
        "total_ram_mb": round(memory.total / (1024 * 1024), 2),
        "available_ram_mb": round(memory.available / (1024 * 1024), 2)
    }
