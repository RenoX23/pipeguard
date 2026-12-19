#!/usr/bin/env bash
# PipeGuard Live Demo Launcher

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_FILE="$DIR/PipeGuard_Demo.html"
PORT=5173

echo "=========================================================="
echo "  PipeGuard: Live ETL Data Quality & Anomaly Detection UI"
echo "  Second Review Demo Platform"
echo "=========================================================="
echo ""
echo "  Option 1 (Web URL):"
echo "    http://localhost:$PORT/PipeGuard_Demo.html"
echo ""
echo "  Option 2 (Direct File):"
echo "    $TARGET_FILE"
echo "    (You can double-click this HTML file in your file explorer)"
echo ""
echo "=========================================================="
echo "Starting local demo server on port $PORT..."
echo "Press Ctrl+C to stop the server."
echo "=========================================================="
echo ""

# Try opening in GUI browser if desktop session is active
if which xdg-open > /dev/null 2>&1; then
  (sleep 1 && xdg-open "http://localhost:$PORT/PipeGuard_Demo.html" >/dev/null 2>&1) &
elif which open > /dev/null 2>&1; then
  (sleep 1 && open "http://localhost:$PORT/PipeGuard_Demo.html" >/dev/null 2>&1) &
fi

python3 -m http.server $PORT --directory "$DIR"
