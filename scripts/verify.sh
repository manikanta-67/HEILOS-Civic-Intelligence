#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
(cd "$ROOT/frontend" && npm test && npm run build)
(cd "$ROOT/python-engine" && python -m pytest)
(cd "$ROOT/rust-engine" && cargo test)
echo "All configured checks completed."
