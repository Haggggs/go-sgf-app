#!/usr/bin/env python3
import os
import sys
import json
import subprocess

# Set environment variables
os.environ["MINIMAX_API_KEY"] = "sk-cp-9KnyDxRWKcdRgyNwhFsLg35cgJqVcq0EYtcerea8vAXqvMp8B1e6T_TqBwsev8L5DBqFqn6h8kNptxrO3UdB3MxqAwBqymEpc0aiYA68R8-sawiZrHZ6PSg"
os.environ["MINIMAX_MCP_BASE_PATH"] = "/Users/galthran2027/.openclaw/minimax-output"
os.environ["MINIMAX_API_HOST"] = "https://api.minimaxi.com"

# Start the MCP server
proc = subprocess.Popen(
    ["/Users/galthran2027/.local/bin/uvx", "minimax-coding-plan-mcp", "--transport", "stdio"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    env=os.environ.copy()
)

# Send initialize request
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

proc.stdin.write(json.dumps(init_request).encode() + b"\n")
proc.stdin.flush()

# Read response
import time
time.sleep(3)
output = proc.stdout.readline()
print("Response:", output)

# Terminate
proc.terminate()
