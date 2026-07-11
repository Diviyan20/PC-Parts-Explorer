from fastapi import FastAPI
from backend.models.cpu import get_cpu_data
import json

app = FastAPI()

@app.get("/cpu")
def fetch_cpu_data():
    return get_cpu_data()