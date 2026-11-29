#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "Starting Uptime Monitor dashboard on http://localhost:8080"
python3 python/api.py
