# Application Domain: Express Web App

## Overview

The "patient" of the observability system. This [Node.js/Express application](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/app.md) is instrumented with `prom-client` to provide high-fidelity telemetry, allowing the [AIOps service](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/aiops-service.md) to monitor its health.

---

## File Breakdown & Usage

### 1. `public/` Directory (e.g., `index.html`)

* **What it is:** The front-end layer of the application.
* **What it does:** Contains static assets like HTML, CSS, and client-side JavaScript that users interact with in their browser.
* **How to use it:** Any files placed here are served automatically by the Express server. You can modify `index.html` to change the user interface of your "patient" app.

### 2. `server.js`

* **What it is:** The core application logic and entry point.
* **What it does:** It sets up the Express web server, defines application routes, and handles the [Prometheus instrumentation](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/app.md).
* **How to use it:** This is where you add new API endpoints or custom business logic. It also exposes the `/metrics` endpoint used for [scraping telemetry](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/app.md).

### 3. `Dockerfile`

* **What it is:** The deployment blueprint.
* **What it does:** It packages the Node.js environment, the application code, and its dependencies into a single [Docker container](https://www.google.com/search?q=https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/infrastructure.md).
* **How to use it:** Used by `docker-compose.yml` to build and run the app consistently across different environments without needing to install Node.js locally.

### 4. `package.json` & `package-lock.json`

* **What it is:** Dependency and metadata management.
* **What it does:** `package.json` lists the libraries needed (like `express` and `prom-client`), while `package-lock.json` ensures the exact same versions are installed every time.
* **How to use it:** Run `npm install` to download the dependencies listed here if you are developing outside of Docker.

---

## Instrumentation & Golden Signals

The app is configured to export specific metrics to [Prometheus](https://www.google.com/search?q=https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/prometheus.md) for monitoring:

* **`http_request_duration_seconds`**: A histogram measuring the latency of every request, used for [P90/P99 forecasting](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/ai-models.md).
* **`http_requests_total`**: A counter tracking request volume and status codes to trigger [5xx error alerts](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/alertmanager.md).
* **Standard Metrics**: Includes default process data like memory heap usage and [CPU spikes](https://github.com/Here2ServeU/aiops-prometheus-grafana/blob/main/docs/app.md).

