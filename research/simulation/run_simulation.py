#!/usr/bin/env python3
import http.server
import socketserver
import webbrowser
import os
import sys

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()

def main():
    os.chdir(DIRECTORY)
    print("=" * 65)
    print("  PIPEGUARD ETL OBSERVABILITY & QUARANTINE PLATFORM")
    print("  M.Tech CSE Dissertation Phase - 1 Research Simulation")
    print(f"  Serving on: http://localhost:{PORT}")
    print("=" * 65)
    
    # Try opening browser automatically
    try:
        webbrowser.open(f"http://localhost:{PORT}/index.html")
    except Exception:
        pass
        
    socketserver.TCPServer.allow_reuse_address = True
    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            print(f"[READY] Local server active at http://localhost:{PORT}/index.html")
            print("[INFO]  Press Ctrl+C to stop the simulation server.")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[STOP] Simulation server stopped.")
    except Exception as e:
        print(f"[ERROR] Could not start server on port {PORT}: {e}")
        print(f"[FALLBACK] You can still open {DIRECTORY}/index.html directly in Chrome.")

if __name__ == "__main__":
    main()
