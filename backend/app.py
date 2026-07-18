from fastapi import FastAPI
from backend.services.gpu_service import GpuService
from backend.services.motherboard_service import MotherboardService
from backend.services.cpu_service import CpuService
import json


# ===========
# SERVICES
# ===========
cpu_service = CpuService()
gpu_service = GpuService()
motherboard_service = MotherboardService()


app = FastAPI()

# ============
# CPU ROUTES
# ============
@app.get("/cpu")
def fetch_cpu_data():
    return cpu_service.fetch_data()

@app.get("/cpu/{id}")
def get_cpu_by_id(id):
    cpu = cpu_service.fetch_data()
    
    for cpu_id in cpu:
        if cpu_id["id"] == id:
            return cpu_id
    
    return {"error": "CPU ID not found"}

# ============
# GPU ROUTES
# ============
@app.get("/gpu")
def fetch_gpu_data():
    return gpu_service.fetch_data()

@app.get("/gpu/{id}")
def get_gpu_by_id(id):
    gpu = gpu_service.fetch_data()

    for gpu_id in gpu:
        if gpu_id["id"] == id:
            return gpu_id
    return {"error": "GPU ID not found"}

# ====================
# MOTHERBOARD ROUTES
# ====================
@app.get("/motherboard")
def fetch_motherboard_data():
    return motherboard_service.fetch_data()

@app.get("/motherboard/{id}")
def get_motherboard_by_id(id):
    motherboard = motherboard_service.fetch_data()

    for motherboard_id in motherboard:
        if motherboard_id["id"] == id:
            return motherboard_id
    
    return {"error": "Motherboard ID not found"}