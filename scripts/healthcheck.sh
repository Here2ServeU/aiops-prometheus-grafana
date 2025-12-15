#!/usr/bin/env bash
set -euo pipefail

echo "[INFO] Containers"
docker compose ps

echo
echo "[INFO] App health"
curl -sSf http://localhost:3000/health | cat
echo

echo
echo "[INFO] Prometheus targets"
curl -sSf http://localhost:9090/api/v1/targets | head -c 500
echo
