#!/usr/bin/env python3
"""
Simple stdlib HTTP API that exposes the latest check results.
Run: python python/api.py
Then open http://localhost:8080
"""

from __future__ import annotations

import json
import http.server
import socketserver
from pathlib import Path
from urllib.parse import urlparse

from checker import load_targets, run_checks

PORT = 8080
CONFIG = "config/targets.yaml"


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/status":
            targets = load_targets(CONFIG)
            results = run_checks(targets)
            payload = [
                {
                    "name": r.name,
                    "url": r.url,
                    "online": r.online,
                    "status_code": r.status_code,
                    "latency_ms": r.latency_ms,
                    "error": r.error,
                }
                for r in results
            ]
            body = json.dumps({"results": payload}, indent=2).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        # Serve the web dashboard
        if parsed.path in ("/", "/index.html"):
            self.path = "/web/index.html"
        return super().do_GET()


def main():
    # Serve from repo root so /web and /api both work
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Uptime Monitor API + Dashboard → http://localhost:{PORT}")
        print(f"JSON endpoint                 → http://localhost:{PORT}/api/status")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
