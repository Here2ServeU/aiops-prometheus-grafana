## AI Models & Forecasting: Technical Overview

This layer bridges raw telemetry with automated decision-making using historical data to predict and prevent service degradations.

### 1. `forecast_model.py`

**What it is:** A Python-based AIOps engine that performs [time-series analysis](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/ai-models.md#predictive-analytics) on application metrics.

* **Data Ingestion:** Queries the [Prometheus server](https://github.com/Here2ServeU/aiops-prometheus-grafana/tree/main) for 90th percentile (P90) latency over a 6-hour window.
* **Predictive Logic:** Uses linear regression and a **rolling moving average** to smooth out noise and identify underlying trends.
* **Thresholding:** If the regression model predicts latency will exceed the **0.5s threshold**, it triggers a proactive alert.

### 2. `Dockerfile`

**What it is:** A configuration file to package the AI environment as a standalone [Docker container](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/ai-models.md#technical-implementation).

* **Purpose:** Isolates MLOps workloads from the main application to prevent resource contention.
* **Capability:** Ready to support advanced models like [LSTMs or Prophet](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/ai-models.md#technical-implementation) without modifying the production infrastructure.

### 3. `requirements.txt`

**What it is:** A list of Python libraries necessary for the model to run.

* **Key Libraries:** Likely includes `pandas` for data transformation and `requests` to communicate with the [Prometheus API](https://github.com/Here2ServeU/aiops-prometheus-grafana/tree/main).

---

## Beginner's Guide: How AI Predicts the Future

If you are new to DevOps or AI, think of this service as a **"Weather Forecast"** for your computer application.

### The Big Picture

Standard monitoring only tells you when something is **already broken** (like a smoke alarm). Our AI model looks at how things are *changing* to tell you if they **might break soon** (like a storm warning).

| File | Simple Analogy | What it actually does |
| --- | --- | --- |
| **`forecast_model.py`** | **The Forecaster** | A script that reads "speed data" from the app and calculates if it's slowing down too much. |
| **`Dockerfile`** | **The Shipping Box** | Ensures the "Forecaster" has its own private space to work so it doesn't get confused by other programs. |
| **`requirements.txt`** | **The Tool List** | A list of specific tools (libraries) the Forecaster needs to do its math, like a calculator or a graph paper. |

### How it works in 4 easy steps:

1. **Look Back:** It asks [Prometheus](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/ai-models.md#core-functionality) (the system's memory) how fast the app was over the last 6 hours.
2. **Clean Up:** It ignores tiny, one-second glitches (noise) so it can see the real trend.
3. **Predict:** It draws a line into the future. If that line looks like it will hit a "danger zone" (0.5 seconds), it gets worried.
4. **Warn:** It sends a signal to [Alertmanager](https://github.com/Here2ServeU/aiops-prometheus-grafana/tree/main) saying, "Hey, we aren't broken yet, but we will be in 20 minutes if we don't fix this!".

