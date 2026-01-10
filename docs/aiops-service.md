# AIOps Service: Component Breakdown

The **AIOps Service** is a Python-based automation engine designed to listen for alerts and execute self-healing logic.

### 1. `.env.example`

**What it is:** A template for environment variables.
**What it does:** Defines the configuration parameters required for the service to communicate with other parts of the stack, such as Prometheus, Slack, or the Docker socket.

* **Key Variables:**
* `PROMETHEUS_URL`: The endpoint where the service queries for metrics.
* `SLACK_WEBHOOK_URL`: Used to send notifications when an automated action is taken.
* `REMEDIATION_ENABLED`: A boolean flag to toggle whether the service should actually perform actions or just log them.



### 2. `Dockerfile`

**What it is:** The blueprint for the containerized service.
**What it does:** Packages the Python environment, dependencies, and code into a portable Docker image.

* **Base Image:** Typically uses a lightweight version like `python:3.12-slim`.
* **Build Process:** Sets the working directory to `/app`, copies the `requirements.txt`, installs dependencies, and then copies the source code.

### 3. `main.py`

**What it is:** The core application logic.
**What it does:** This is the entry point that runs the remediation loop.

* **Anomaly Detection:** Contains scripts that poll Prometheus for patterns that static thresholds might miss.
* **Self-Healing Logic:** Executes specific tasks like restarting a container via the Docker API or clearing a cache when a resource bottleneck is predicted.
* **Event Handling:** Often acts as a webhook receiver for Prometheus [Alertmanager](https://www.google.com/search?q=https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/alertmanager.md) to trigger actions immediately upon alert.

### 4. `requirements.txt`

**What it is:** A list of Python library dependencies.
**What it does:** Ensures all necessary packages are installed during the build process.

* **Likely Packages:** * `requests`: For making API calls to Prometheus and Slack.
* `docker`: To interact with the host's Docker engine for restarts.
* `prometheus-api-client`: For simplified metric querying.



---

## How to Use the AIOps Service

1. **Initialize Environment:**
Copy the example file: `cp .env.example .env` and fill in your actual URLs and keys.
2. **Deploy via Docker Compose:**
The service is managed as part of the main [docker-compose.yml](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docker-compose.yml). Start it using:
```bash
docker compose up -d aiops-service

```


3. **Simulate an Incident:**
Use the provided [simulation script](https://www.google.com/search?q=https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/scripts/simulate_incident.sh) to force a failure and watch the service detect and resolve it.
4. **Monitor Logs:**
View the service's decision-making process in real-time:
```bash
docker compose logs -f aiops-service

```



Would you like me to generate a specific `main.py` script that handles a common remediation task, like restarting a service when high latency is detected?
