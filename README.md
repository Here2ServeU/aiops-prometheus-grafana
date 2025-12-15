# Prometheus + Grafana Consultant Demo (Docker)

This repo is a self-contained demo you can run on a laptop to show:
- An Express web app exporting Prometheus metrics
- Prometheus scraping app + container metrics and evaluating alert rules
- Alertmanager sending notifications to Slack
- Grafana with a pre-provisioned datasource and dashboard
- Traffic scripts for normal load and incident simulation

## Prerequisites
- Docker Desktop
- Docker Compose v2
- A Slack Incoming Webhook URL (set as an environment variable)

## Quick start
1) Export your Slack webhook URL:
```bash
export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/XXX/YYY/ZZZ"
```

2) Start the stack:
```bash
docker compose up -d --build
docker compose ps
```

3) Open the UIs:
- Express app: http://localhost:3000
- Prometheus: http://localhost:9090
- Alertmanager: http://localhost:9093
- Grafana: http://localhost:3001

Grafana login:
- username: admin
- password: admin

## Demo flow
### 1) Verify metrics are flowing
- App metrics: http://localhost:3000/metrics
- Prometheus targets: http://localhost:9090/targets

### 2) Show the Grafana dashboard
- Grafana -> Dashboards -> "AIOps Prometheus Grafana Showcase"

### 3) Run traffic (normal)
```bash
bash scripts/normal_traffic.sh
```

### 4) Simulate incident (latency + 5xx)
```bash
bash scripts/simulate_incident.sh
```

### 5) Show alerting + Slack notifications
- Prometheus -> Alerts
- Alertmanager -> Alerts
- Slack channel receives alerts from Alertmanager

## Stop and clean up
```bash
docker compose down -v
```
