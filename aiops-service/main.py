
# AIOps Service - Cognitive Signal Detection Layer
import os, time, threading, requests
from fastapi import FastAPI
from prometheus_api_client import PrometheusConnect

PROMETHEUS_URL = os.getenv("PROMETHEUS_URL", "http://prometheus:9090")
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL", "")
APP_JOB = os.getenv("APP_JOB", "express-app")
THRESHOLD = float(os.getenv("LATENCY_P95_THRESHOLD_SECONDS", "0.5"))
INTERVAL = int(os.getenv("EVAL_INTERVAL_SECONDS", "15"))

app = FastAPI(title="AIOps Service")
prom = PrometheusConnect(url=PROMETHEUS_URL, disable_ssl=True)

state = {}

def notify(msg):
    if SLACK_WEBHOOK_URL:
        requests.post(SLACK_WEBHOOK_URL, json={"text": msg})

def evaluate():
    while True:
        try:
            q = f'''
            histogram_quantile(0.95,
              sum(rate(http_request_duration_seconds_bucket{{job="{APP_JOB}"}}[2m])) by (le)
            )
            '''
            r = prom.custom_query(q)
            if r:
                latency = float(r[0]["value"][1])
                state["latency_p95"] = latency
                if latency > THRESHOLD:
                    notify(f"[AIOps] Latency anomaly detected: p95={latency}s")
        except Exception as e:
            state["error"] = str(e)
        time.sleep(INTERVAL)

@app.on_event("startup")
def start():
    threading.Thread(target=evaluate, daemon=True).start()

@app.get("/health")
def health():
    return {"status": "ok", "state": state}
