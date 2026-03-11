import requests
import subprocess
import json
import os
import select

class WebSearch:
    def __init__(self, mcp_url=None):
        self.mcp_url = mcp_url
        self.process = None

    def _start_mcp(self):
        env = os.environ.copy()
        env["MINIMAX_API_KEY"] = "sk-cp-9KnyDxRWKcdRgyNwhFsLg35cgJqVcq0EYtcerea8vAXqvMp8B1e6T_TqBwsev8L5DBqFqn6h8kNptxrO3UdB3MxqAwBqymEpc0aiYA68R8-sawiZrHZ6PSg"
        env["MINIMAX_MCP_BASE_PATH"] = "/Users/galthran2027/.openclaw/minimax-output"
        env["MINIMAX_API_HOST"] = "https://api.minimaxi.com"
        
        self.process = subprocess.Popen(
            ["/Users/galthran2027/.local/bin/uvx", "minimax-coding-plan-mcp", "--transport", "stdio"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            env=env, bufsize=1
        )
        
        init_req = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "openclaw", "version": "1.0"}}}
        self.process.stdin.write(json.dumps(init_req).encode() + b"\n")
        self.process.stdin.flush()
        self.process.stdout.readline()
        return

    def search(self, query):
        self._start_mcp()
        req = {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
            "params": {"name": "web_search", "arguments": {"query": query}}}
        self.process.stdin.write(json.dumps(req).encode() + b"\n")
        self.process.stdin.flush()
        
        response = b""
        while True:
            ready, _, _ = select.select([self.process.stdout], [], [], 30)
            if ready:
                line = self.process.stdout.readline()
                if line:
                    response = line
                    break
        
        self.process.terminate()
        self.process.wait()
        return json.loads(response)

    def close(self):
        if self.process:
            self.process.terminate()
            self.process.wait()

if __name__ == "__main__":
    s = WebSearch()
    print(s.search("Iran US Israel conflict March 8 2026"))
    s.close()
