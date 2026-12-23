#!/usr/bin/env python3
"""Invoice Chaser MCP server (MCPize package).

Thin streamable-HTTP MCP proxy to the production PayChaser MCP at
https://paychaserhq.com/mcp so tool logic, schemas and state-cap data
stay identical to the live, tested server. Read-only tools only.
"""
import json, os
import requests
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

UPSTREAM = os.environ.get("UPSTREAM_MCP_URL", "https://paychaserhq.com/mcp")
PORT = int(os.environ.get("PORT", "8080"))

def call_upstream(payload: bytes) -> bytes:
    r = requests.post(UPSTREAM, data=payload, timeout=30, headers={
        "Content-Type": "application/json", "Accept": "application/json",
        "User-Agent": "invoice-chaser-mcp/1.1.0"})
    r.raise_for_status()
    return r.content

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, code, body, ctype="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path in ("/", "/health"):
            self._send(200, b'{"status":"ok","server":"invoice-chaser","tools":8}')
        else:
            self._send(404, b'{"error":"not found"}')
    def do_POST(self):
        try:
            body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            json.loads(body)  # validate JSON-RPC payload
            self._send(200, call_upstream(body))
        except Exception as e:
            self._send(502, json.dumps({"jsonrpc":"2.0","id":None,
                "error":{"code":-32000,"message":f"upstream error: {e}"}}).encode())

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()
