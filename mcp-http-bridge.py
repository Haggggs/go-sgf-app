#!/usr/bin/env python3
"""
MCP HTTP Bridge - 将 stdio MCP 转为 HTTP 服务
"""
import os
import json
import subprocess
import threading
import http.server
import socketserver
from urllib.parse import parse_qs, urlparse
import socketserver

os.environ["MINIMAX_API_KEY"] = "sk-cp-9KnyDxRWKcdRgyNwhFsLg35cgJqVcq0EYtcerea8vAXqvMp8B1e6T_TqBwsev8L5DBqFqn6h8kNptxrO3UdB3MxqAwBqymEpc0aiYA68R8-sawiZrHZ6PSg"
os.environ["MINIMAX_MCP_BASE_PATH"] = "/Users/galthran2027/.openclaw/minimax-output"
os.environ["MINIMAX_API_HOST"] = "https://api.minimaxi.com"

# Start MCP server
mcp_proc = subprocess.Popen(
    ["/Users/galthran2027/.local/bin/uvx", "minimax-coding-plan-mcp", "--transport", "stdio"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=open("/Users/galthran2027/.openclaw/logs/mcp-bridge.error.log", "w"),
    env=os.environ.copy()
)

# Send initialize
init_request = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {"name": "openclaw", "version": "1.0.0"}
    }
}
mcp_proc.stdin.write(json.dumps(init_request).encode() + b"\n")
mcp_proc.stdin.flush()

class MCPHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        # Forward to MCP
        mcp_proc.stdin.write(post_data + b"\n")
        mcp_proc.stdin.flush()
        
        # Read response
        import select
        response = b""
        while True:
            ready, _, _ = select.select([mcp_proc.stdout], [], [], 5)
            if ready:
                line = mcp_proc.stdout.readline()
                if line:
                    response = line
                    break
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(response)
    
    def log_message(self, format, *args):
        pass

PORT = 3000
with socketserver.TCPServer(("", PORT), MCPHandler) as httpd:
    print(f"MCP HTTP Bridge running on http://localhost:{PORT}")
    httpd.serve_forever()
