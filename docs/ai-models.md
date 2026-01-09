# AI Models & Forecasting

## **Overview**

This domain represents the **AIOps layer**, transitioning the project from reactive monitoring to **proactive forecasting**. It utilizes historical data to predict system behavior and prevent potential service degradations.

## **Predictive Analytics**

* **`forecast_model.py`**: A Python-based AIOps tool that bridges raw telemetry and automated decision-making by analyzing application latency trends.
* **Regression Logic**: The script calculates a **rolling moving average** and uses linear regression to predict if a latency threshold will be breached in the near future.

---

## **Core Functionality**

The forecasting script performs four primary operations to identify performance issues before they impact users:

1. **Data Ingestion**: Connects to the [Prometheus](https://github.com/Here2ServeU/aiops-prometheus-grafana/tree/main) server (`http://prometheus:9090`) to retrieve **90th percentile (P90) latency** over a 6-hour window.
2. **Data Transformation**: Converts raw JSON from the [Prometheus API](https://github.com/Here2ServeU/aiops-prometheus-grafana/tree/main) into a **Pandas DataFrame** for advanced time-series analysis.
3. **Trend Analysis**: Smooths temporary "blips" or noise in telemetry to identify the true underlying system behavior.
4. **Predictive Alerting**: Automatically triggers an **AIOps Alert** if the trend exceeds a **0.5s threshold**, enabling preemptive remediation.

---

## **Technical Implementation**

* **Infrastructure Ready**: Optimized for **Docker environments**, using service-level DNS (`PROMETHEUS_URL`) to communicate across the monitoring network.
* **Time-Series Precision**: Utilizes a **1-minute step interval** to capture emerging patterns without excessive overhead.
* **Resiliency**: Features built-in **error handling** to provide clear diagnostic messages if the connection to the monitoring server is interrupted.
* **MLOps Readiness**: Includes a standalone `Dockerfile` to support advanced ML models like **LSTMs** or **Prophet** without impacting the production application.
