from fastapi import FastAPI, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import os
import time

app = FastAPI()
REQ_COUNTER = Counter("app_requests_total", "Total API requests")
SERVICE_NAME = os.getenv("SERVICE_NAME", "backend")
LOG_LEVEL = os.getenv("LOG_LEVEL", "info")
API_KEY = os.getenv("API_KEY", "none")


@app.get("/health")
def health():
    return {"status": "ok", "pod": SERVICE_NAME}


@app.get("/api/stats")
def stats():
    REQ_COUNTER.inc()
    return {"message": f"Handled by {SERVICE_NAME}", "env": LOG_LEVEL, "ts": time.time()}


@app.get("/metrics")
def metrics():
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
