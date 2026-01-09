# Application Domain: Express Web App

## Overview
The "patient" of the observability system. It is a Node.js/Express application instrumented to provide high-fidelity telemetry.

## Instrumentation Details
- **Library**: `prom-client`
- **Endpoint**: `/metrics` (Scraped every 5 seconds by Prometheus)
- **Standard Metrics**: Includes default process metrics such as memory heap usage, CPU spikes, and event loop lag.

## Custom Golden Signals
- **`http_request_duration_seconds`**: A histogram measuring the latency of every request. Used for P90/P99 latency forecasting.
- **`http_requests_total`**: A counter tracking request volume by HTTP status code. This is the primary trigger for 5xx error alerts.
