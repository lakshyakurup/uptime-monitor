#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "═══ Python Checker ═══"
python3 python/checker.py --config config/targets.yaml

echo ""
echo "═══ TypeScript Checker ═══"
if command -v npx &>/dev/null; then
  (cd ts && npx ts-node src/checker.ts)
else
  echo "(npx / ts-node not available – skipping)"
fi

echo ""
echo "✓ Checks complete"
