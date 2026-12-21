import platform
import psutil
import os
import getpass


def get_system_info():
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage(os.getcwd())

    return {
        "user": getpass.getuser(),
        "hostname": platform.node(),
        "os": platform.system(),
        "os_version": platform.release(),
        "architecture": platform.machine(),
        "python": platform.python_version(),
        "cpu": platform.processor() or "Unknown",
        "cpu_cores": os.cpu_count(),
        "ram_total": round(memory.total / (1024 ** 3), 2),
        "ram_used": round(memory.used / (1024 ** 3), 2),
        "disk_total": round(disk.total / (1024 ** 3), 2),
        "disk_used": round(disk.used / (1024 ** 3), 2)
    }