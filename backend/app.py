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

@app.get("/cpu")
def fetch_cpu_data():
    return cpu_service.fetch_data()

@app.get("/gpu")
def fetch_gpu_data():
    return gpu_service.fetch_data()

@app.get("/motherboard")
def fetch_motherboard_data():
    return motherboard_service.fetch_data()