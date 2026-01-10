# Slack Webhook Setup Guide

This document provides step-by-step instructions on how to create a Slack Incoming Webhook and configure it for use with the **AIOps Observability** stack.

## 1. Create a Slack App

1. Log in to your [Slack Workspace](https://github.com/Here2ServeU/aiops-prometheus-grafana#1-prerequisites) via a web browser.
2. Navigate to the [Slack API: Applications](https://api.slack.com/apps) page.
3. Click **Create New App** and select **From scratch**.
4. Name your app (e.g., `AIOps-Alert-Bot`) and select the workspace where you want to receive alerts.

## 2. Enable Incoming Webhooks

1. In the app settings sidebar, locate **Features** and click on **Incoming Webhooks**.
2. Toggle the switch to **On**.
3. Click the **Add New Webhook to Workspace** button at the bottom of the page.
4. Select the specific channel where you want the alerts to appear and click **Allow**.

## 3. Copy Your Webhook URL

1. Once authorized, you will see a new entry in the **Webhook URLs for Your Workspace** section.
2. Click **Copy** to save the URL. It will look something like this:
`https://hooks.slack.com/services/T00000000/B00000000/XXXXXXXXXXXXXXXXXXXXXXXX`

---

## 4. Integrate with the Infrastructure

To use this webhook with the [docker-compose.yml](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docker-compose.yml) setup in this project, follow these steps:

### Option A: Environment Variable (Recommended)

Before running the stack, export the URL in your terminal:

```bash
export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/YOUR/WEBHOOK/HERE"

```

### Option B: Alertmanager Configuration

If you are manually editing the [alertmanager/](https://github.com/Here2ServeU/aiops-prometheus-grafana/tree/main/alertmanager) configuration, ensure your `alertmanager.yml` contains:

```yaml
receivers:
- name: 'slack-notifications'
  slack_configs:
  - api_url: 'https://hooks.slack.com/services/YOUR/WEBHOOK/HERE'
    channel: '#your-channel-name'
    send_resolved: true

```

## 5. Testing the Connection

After running `docker compose up -d`, you can trigger a test alert by running the [simulate_incident.sh](https://github.com/Here2ServeU/aiops-prometheus-grafana#7-scripts--aiops-service-the-chaos--control) script:

```bash
bash scripts/simulate_incident.sh

```

Check your Slack channel; you should see a notification regarding high latency or error rates.
