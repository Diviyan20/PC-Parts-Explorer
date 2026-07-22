from fastapi import FastAPI, Request, Query
from typing import Optional
from backend.services.gpu_service import GpuService
from backend.services.motherboard_service import MotherboardService
from backend.services.cpu_service import CpuService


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
def get_cpu(
    brand: Optional[str] = Query(default=None),
    search: Optional[str] = Query(default=None)
):
    if brand:
        return cpu_service.fetch_by_brand(brand)
    if search:
        return cpu_service.fetch_by_search(search)
    
    return cpu_service.fetch_all_data() # No filters, return everything
    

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
def get_gpu(
    brand: Optional[str] = Query(default=None),
    search: Optional[str] = Query(default=None)
):
    if brand:
        return gpu_service.fetch_by_brand(brand)
    
    if search:
        return gpu_service.fetch_by_search(search)
    
    return gpu_service.fetch_all_data()
    

@app.get("/gpu/{id}")
def get_gpu_by_id(id):
    gpu = gpu_service.fetch_all_data()

    for gpu_id in gpu:
        if gpu_id["id"] == id:
            return gpu_id
    return {"error": "GPU ID not found"}

# ====================
# MOTHERBOARD ROUTES
# ====================
@app.get("/motherboard")
def get_motherboard(
    brand: Optional[str] =  Query(default=None),
    search: Optional[str] = Query(default=None)
):
    if brand:
        return motherboard_service.fetch_by_brand(brand)

    if search:
        return motherboard_service.search_by_brand(search)
    
    return motherboard_service.fetch_all_data()

@app.get("/motherboard/{id}")
def get_motherboard_by_id(id):
    motherboard = motherboard_service.fetch_data()

    for motherboard_id in motherboard:
        if motherboard_id["id"] == id:
            return motherboard_id
    
    return {"error": "Motherboard ID not found"}