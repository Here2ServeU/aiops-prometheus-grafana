#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${BASE_URL:-http://localhost:3000}"
DURATION_SECONDS="${DURATION_SECONDS:-120}"

echo "[INFO] Simulating incident on ${BASE_URL} for ${DURATION_SECONDS}s"
echo "[INFO] This generates latency and 5xx to trigger alerts"

end=$((SECONDS + DURATION_SECONDS))
while [ $SECONDS -lt $end ]; do
  # Burst traffic
  for _ in $(seq 1 5); do
    curl -s "${BASE_URL}/api?fail=1" >/dev/null || true
    curl -s "${BASE_URL}/slow?ms=2500" >/dev/null || true
  done
  sleep 0.1
done

echo "[INFO] Done"
