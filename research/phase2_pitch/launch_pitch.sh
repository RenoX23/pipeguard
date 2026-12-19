#!/usr/bin/env bash
# PipeGuard Phase 2 Deliverables Pitch Launcher
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PORT=8080

echo "=========================================================="
echo "  PIPEGUARD M.TECH DISSERTATION PHASE-2 PITCH PLATFORM"
echo "  Candidate: Renold Stephen R ([student ID])"
echo "  Supervisors: Dr. H. Karthikeyan & Dr. Diana Jeba Jingle I"
echo "=========================================================="
echo ""
echo "  Serving Interactive Pitch Presentation at:"
echo "  ▶ http://localhost:$PORT/index.html"
echo ""
echo "  Or open directly in browser:"
echo "  ▶ file://$SCRIPT_DIR/index.html"
echo "=========================================================="
echo "Starting local presentation server on port $PORT..."
echo "Press Ctrl+C to stop the server."
echo "=========================================================="

# Try opening in browser if possible
if which xdg-open > /dev/null 2>&1; then
  (sleep 1 && xdg-open "http://localhost:$PORT/index.html" >/dev/null 2>&1) &
elif which open > /dev/null 2>&1; then
  (sleep 1 && open "http://localhost:$PORT/index.html" >/dev/null 2>&1) &
fi

cd "$SCRIPT_DIR" || exit 1
python3 -m http.server $PORT
