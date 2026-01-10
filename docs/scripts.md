# Automation & Simulation Scripts

The `scripts/` directory contains essential utilities for maintaining system health and testing the [AIOps intelligence](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/ai-models.md) of the stack.

## 1. `healthcheck.sh`

* **What it is**: A diagnostic utility for the infrastructure.
* **What it does**: It pings the core services (Prometheus, Grafana, Alertmanager, and the Express App) to ensure they are online and responding.
* **How to use**: Run this after starting the stack to confirm everything is ready.
```bash
bash scripts/healthcheck.sh

```



## 2. `normal_traffic.sh`

* **What it is**: A background traffic generator.
* **What it does**: It sends a steady stream of "healthy" requests to the [Express Web App](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/app.md). This establishes a baseline for your [Grafana dashboards](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/infrastructure.md) and provides historical data for the AI models.
* **How to use**: Leave this running in a separate terminal to populate your metrics.
```bash
bash scripts/normal_traffic.sh

```



## 3. `simulate_incident.sh`

* **What it is**: A chaos engineering tool.
* **What it does**: It intentionally floods the application with high-latency requests and 500-level errors. This is designed to trigger the [Alertmanager rules](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/alertmanager.md) and test if the [AIOps service](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/aiops-service.md) can detect and remediate the issue.
* **How to use**: Run this to see your alerting pipeline in action.
```bash
bash scripts/simulate_incident.sh

```



---

## Usage Workflow

1. **Start the Stack**: Use `docker compose up -d`.
2. **Verify**: Run `healthcheck.sh` to ensure all containers are healthy.
3. **Baseline**: Start `normal_traffic.sh` to begin collecting metrics.
4. **Test**: Execute `simulate_incident.sh` and monitor [Slack](https://www.google.com/search?q=https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/slack-webhook-setup.md) for notifications.

