# Prometheus: The Observability Brain

## Configuration
- **`prometheus.yml`**: Defines the global scrape interval (5s) and identifies targets (the app, cAdvisor, and Alertmanager).
- **`remote_write`**: Configured to forward local metrics to long-term storage (e.g., Grafana Cloud) for historical analysis.

## Alerting Logic (`alert_rules.yml`)
- **HighErrorRate**: Triggered if 5xx errors exceed 5% of total traffic over a 1-minute window.
- **LatencySpike**: Fires if the 90th percentile latency exceeds 500ms, indicating a degraded user experience.
- **ServiceDown**: Critical alert if the application becomes unreachable (`up == 0`).
