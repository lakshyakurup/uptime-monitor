#!/usr/bin/env bash
set -euo pipefail

echo "→ Installing Uptime Monitor dependencies"

# Python (PyYAML for config)
if command -v pip3 &>/dev/null; then
  pip3 install --user pyyaml
  echo "  ✓ Python deps"
else
  echo "  ! pip3 not found – skip Python deps"
fi

# TypeScript side
if command -v npm &>/dev/null; then
  (cd ts && npm install)
  echo "  ✓ TypeScript deps"
else
  echo "  ! npm not found – skip TS deps"
fi

echo "✓ Done. Run ./scripts/check.sh to test."
