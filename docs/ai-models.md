# AI Models & Forecasting

## Overview
This domain represents the **AIOps** layer. It moves the project from monitoring (what happened) to forecasting (what will happen).

## Predictive Scripts
- **`forecast_model.py`**: A Python script using `Pandas` and `Requests` to pull historical P90 latency data from Prometheus.
- **Logic**: It calculates a rolling average and uses linear regression to predict if a latency threshold will be breached in the near future.

## MLOps Readiness
The `Dockerfile` in this directory provides a standalone environment for running advanced ML models (LSTMs or Prophet) against the Prometheus time-series data without interfering with the production application.
