#!/usr/bin/env bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR" || exit 1

echo "Starting PipeGuard Simulation Server on http://localhost:8000 ..."
python3 run_simulation.py
