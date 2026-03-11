#!/usr/bin/env python3
"""
MCP HTTP Server - 将 MCP stdio 转为 HTTP
"""
import os
import sys
import json
import subprocess
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse

os.environ["MINIMAX_API_KEY"] = "sk-cp-9KnyDxRWKcdRgyNwhFsLg35cgJqVcq0EYtcerea8vAXqvMp8B1e6T_TqBwsev8L5DBqFqn6h8kNptxrO3UdB3MxqAwBqymEpc0aiYA68R8-sawiZrHZ6PSg"
os.environ["MINIMAX_MCP_BASE_PATH"] = "/Users/galthran2027/.openclaw/minimax-output"
os.environ["MINIMAX_API_HOST"] = "https://api.minimaxi.com"

mcp_process = None

def start_mcp():
    global mcp_process
    mcp_process = subprocess.Popen(
        ["/Users/galthran2027/.local/bin/uvx", "minimax-coding-plan-mcp", "--transport", "stdio"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=os.environ.copy()
    )
    
    # Initialize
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
    mcp_process.stdin.write(json.dumps(init_request).encode() + b"\n")
    mcp_process.stdin.flush()
    
    # Read response
    response = mcp_process.stdout.readline()
    print("MCP initialized:", response)

class MCPHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        
        # Forward to MCP
        mcp_process.stdin.write(post_data + b"\n")
        mcp_process.stdin.flush()
        
        # Read response (with timeout)
        import select
        while True:
            ready, _, _ = select.select([mcp_process.stdout], [], [], 10)
            if ready:
                response = mcp_process.stdout.readline()
                break
        
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(response or b'{}')
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def log_message(self, format, *args):
        pass

# Start MCP
print("Starting MCP server...")
start_mcp()

# Start HTTP server
PORT = 3000
server = HTTPServer(('localhost', PORT), MCPHandler)
print(f"MCP HTTP Server running on http://localhost:{PORT}")
server.serve_forever()
