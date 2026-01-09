# AIOps Observability Showcase: From Reactive to Proactive

## **The Problem: The "Wall of Red"**

In traditional IT operations, teams are often buried under **"alert noise."** When a system fails, hundreds of individual alerts fire at once, making it impossible to identify the root cause. This **reactive approach** leads to long downtime, high stress, and "firefighting" instead of innovating.

## **The Solution: Intelligent Observability**

This project demonstrates an **AIOps-ready infrastructure** designed to eliminate noise and predict failures. By combining automated metrics collection with intelligent alert routing and simulation scripts, we move from "fixing what's broken" to **predicting and preventing** incidents before they impact the user.

---

## **I. Infrastructure & Orchestration**

### **1. `docker-compose.yml` (The Blueprint)**

This is the heart of the demo. It defines how all seven services (Express app, Prometheus, Alertmanager, Grafana, and the AIOps simulation scripts) are built and networked together.

* **Networking**: Creates a shared virtual network so containers can communicate using their service names (e.g., Prometheus connects to `app:3000`).
* **Volume Mounting**: Maps local configuration files (like `prometheus.yml`) into the containers so you can make live changes without rebuilding images.
* **Environment Variables**: Ingests your `SLACK_WEBHOOK_URL` to securely pass it to Alertmanager.

### **2. `.gitignore` (The Clean-up Utility)**

Ensures that your local environment specific data doesn't accidentally get committed to GitHub.

* **Exclusions**: Typically ignores `prometheus_data/` and `grafana_data/` so you don’t upload gigabytes of historical metrics, as well as any `.env` files containing sensitive Slack URLs.

---

## **II. Monitoring & Alerting Layers**

### **3. `app/` (The Metrics Source)**

A Node.js/Express application designed to be the "patient" being monitored.

* **Instrumentation**: Uses a library (like `prom-client`) to expose a `/metrics` endpoint.
* **Standard Metrics**: Exports default Node.js stats (memory usage, CPU) and custom "Golden Signals" like request latency and 5xx error counts.

### **4. `prometheus/` (The Brain)**

Collects and evaluates data based on two key files:

* **`prometheus.yml`**: The configuration that tells Prometheus to "scrape" (pull) data from your app every few seconds.
* **`alert_rules.yml`**: Contains logic like "If 5xx errors > 5% for 1 minute, fire a 'HighErrorRate' alert".

### **5. `alertmanager/` (The Messenger)**

Receives alerts from Prometheus and decides what to do with them.

* **Deduplication**: If 10 instances of the app fail at once, it sends only **one** Slack notification to prevent "alert fatigue."
* **Routing**: Uses your Slack Webhook to push formatted alerts into your team's channel.

---

## **III. Visualization & Simulation**

### **6. `grafana/` (The Window)**

Provides the visual dashboard. In this demo, it is "pre-provisioned," meaning:

* **Datasources**: It is already set up to talk to Prometheus out of the box.
* **Dashboards**: It loads a JSON file representing the "AIOps Prometheus Grafana Showcase" dashboard so the user doesn't have to build graphs manually.

### **7. `scripts/` & `aiops-service/` (The Chaos & Control)**

This is where the "AIOps" story comes to life by simulating real-world scenarios.

* **`normal_traffic.sh`**: Generates a steady stream of healthy requests to create a baseline on your graphs.
* **`simulate_incident.sh`**: Artificially injects latency (slow response times) or 500-level errors to trigger your Prometheus alerts.
* **`aiops-service`**: Acts as a "smart agent" that could potentially automate remediation (like restarting a container) once it detects the incident patterns.

---

## **IV. Setup & Operations**

### **1. Prerequisites**

Before starting the infrastructure, ensure you have the following installed on your local machine:

* **Docker Desktop** (with Docker Compose v2)
* **A Slack Workspace** (where you have permission to add an Incoming Webhook)

### **2. Quick Start: Deploying the Stack**

Follow these steps to get the environment running in minutes:

1. **Configure Environment**: Set your Slack webhook URL in your terminal session to enable notifications.
```bash
export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/YOUR/WEBHOOK/HERE"

```


2. **Launch Containers**: Build and start all services in detached mode.
```bash
docker compose up -d --build

```


3. **Verify Services**: Check that all containers are running and healthy.
```bash
docker compose ps

```



### **3. Operational Flow**

Once the stack is live, follow this sequence to experience the AIOps demo:

* **Access the Dashboard**: Open **Grafana** at `http://localhost:3001` (User: `admin` / Pass: `admin`) to view real-time system health.
* **Establish Baseline**: Run `bash scripts/normal_traffic.sh` to generate healthy "Traffic" and "Latency" metrics on your graphs.
* **Trigger Incident**: Run `bash scripts/simulate_incident.sh`. Watch as the **Prometheus** error rate spikes, the **Grafana** dashboard turns red, and an alert is instantly pushed to your **Slack** channel via Alertmanager.
* **AIOps Remediation**: Observe how the `aiops-service` identifies the pattern and prepares a response (e.g., automated scaling or service restart).

### **4. Teardown**

To stop the demo and clean up all resources (including volumes):

```bash
docker compose down -v

```

---

## **Conclusion: Why This Matters**

This infrastructure isn't just a collection of tools; it’s a **blueprint for modern reliability**. By mastering this stack, you are moving beyond simple monitoring into the world of **automated operations**, where data-driven insights prevent outages before they happen.


---

