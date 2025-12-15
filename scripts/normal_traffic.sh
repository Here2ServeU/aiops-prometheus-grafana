#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${BASE_URL:-http://localhost:3000}"
DURATION_SECONDS="${DURATION_SECONDS:-120}"

echo "[INFO] Sending normal traffic to ${BASE_URL} for ${DURATION_SECONDS}s"

end=$((SECONDS + DURATION_SECONDS))
while [ $SECONDS -lt $end ]; do
  curl -s "${BASE_URL}/" >/dev/null || true
  curl -s "${BASE_URL}/api" >/dev/null || true
  curl -s "${BASE_URL}/slow?ms=200" >/dev/null || true
  sleep 0.2
done

echo "[INFO] Done"
