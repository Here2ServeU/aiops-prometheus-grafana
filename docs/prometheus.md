# Prometheus: The Observability Brain

Prometheus serves as the central engine for the entire stack. It is responsible for **collecting metrics**, **storing historical data**, and **evaluating alerting rules**.

## 1. Core Configuration (`prometheus.yml`)

The [prometheus.yml](https://www.google.com/search?q=https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/prometheus/prometheus.yml) file defines how Prometheus interacts with the rest of the infrastructure.

* **Global Scrape Interval**: Set to **5 seconds** to ensure high-resolution data for AI forecasting.
* **Scrape Targets**: Prometheus is configured to pull data from multiple sources:
* **The App**: Your [Node.js Express application](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/app.md).
* **cAdvisor**: Provides real-time [container resource usage](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/infrastructure.md) (CPU, RAM).
* **Alertmanager**: Linked to handle the delivery of alerts.


* **Remote Write**: Configured to forward local metrics to long-term storage, such as [Grafana Cloud](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/prometheus.md), for historical analysis.

## 2. Alerting Rules (`alerts.yml`)

The [alerts.yml](https://www.google.com/search?q=https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/prometheus/alerts.yml) file contains the mathematical logic used to detect system failures.

| Alert Name | Condition | Severity |
| --- | --- | --- |
| **ServiceDown** | Triggered if the application becomes unreachable (`up == 0`). | **Critical** |
| **HighErrorRate** | Fires if 5xx errors exceed **5%** of total traffic over a 1-minute window. | **Warning** |
| **LatencySpike** | Triggered if the 90th percentile latency exceeds **500ms**. | **Warning** |

---

## How to Add New Alerts

1. Open [prometheus/alerts.yml](https://www.google.com/search?q=https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/prometheus/alerts.yml) in your editor.
2. Define a new rule under the `groups` section using **PromQL**.
3. Restart the Prometheus container to apply changes:
```bash
docker compose restart prometheus

```

