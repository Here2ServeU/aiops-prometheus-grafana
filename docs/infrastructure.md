# Infrastructure & Orchestration

## Overview
This domain manages the lifecycle and networking of the entire AIOps stack using **Docker Compose**. It ensures that all services—from the application to the AI forecaster—are deployed in a consistent, isolated environment.

## Key Components
- **`docker-compose.yml`**: The primary manifest. It defines service dependencies, internal networking via the `monitoring` bridge, and persistent volumes for Prometheus and Grafana data.
- **`.env.example`**: Provides a template for required environment variables, specifically the `SLACK_WEBHOOK_URL` used for external alerting.

## Multi-Cloud Deployment
This architecture is designed to be cloud-agnostic. The documentation in the main README provides specific pathways for migrating this local Compose stack to:
- **AWS ECS/Fargate**
- **Azure Container Instances**
- **Google Cloud Run**
- **OCI Container Instances**
