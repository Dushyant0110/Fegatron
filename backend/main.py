from fastapi import FastAPI
from backend.simulator import get_all_machines

app = FastAPI(
    title="Fegatron API",
    description="Industrial IoT Monitoring & Predictive Maintenance Platform",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "project": "Fegatron",
        "status": "online"
    }

@app.get("/machines")
def machines():
    return get_all_machines()