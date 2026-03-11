import requests
import base64
import subprocess
import json
import os
import time
import signal
import sys

class ImageUnderstanding:
    """图片理解处理器 - 通过 MCP 协议调用 MiniMax"""
    
    def __init__(self, mcp_url: str = None):
        self.mcp_url = mcp_url
        self.session_id = None
        self.process = None
        
    def initialize(self):
        """初始化 MCP 连接 - 每次请求时启动"""
        pass  # 不再需要预初始化
    
    def _start_mcp(self):
        """启动 MCP 服务器进程"""
        env = os.environ.copy()
        env["MINIMAX_API_KEY"] = "sk-cp-9KnyDxRWKcdRgyNwhFsLg35cgJqVcq0EYtcerea8vAXqvMp8B1e6T_TqBwsev8L5DBqFqn6h8kNptxrO3UdB3MxqAwBqymEpc0aiYA68R8-sawiZrHZ6PSg"
        env["MINIMAX_MCP_BASE_PATH"] = "/Users/galthran2027/.openclaw/minimax-output"
        env["MINIMAX_API_HOST"] = "https://api.minimaxi.com"
        
        self.process = subprocess.Popen(
            ["/Users/galthran2027/.local/bin/uvx", "minimax-coding-plan-mcp", "--transport", "stdio"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
            bufsize=1
        )
        
        # 发送 initialize 请求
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
        
        self.process.stdin.write(json.dumps(init_request).encode() + b"\n")
        self.process.stdin.flush()
        
        # 读取响应
        response = self.process.stdout.readline()
        return json.loads(response)
    
    def analyze_image(self, image_path: str, prompt: str = "描述这张图片") -> str:
        """分析图片内容"""
        # 读取图片并转为 Base64
        with open(image_path, "rb") as f:
            image_data = base64.b64encode(f.read()).decode()
        data_url = f"data:image/jpeg;base64,{image_data}"
        
        # 启动 MCP
        self._start_mcp()
        
        # 发送图片分析请求
        request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": "understand_image",
                "arguments": {
                    "prompt": prompt,
                    "image_source": data_url
                }
            }
        }
        
        self.process.stdin.write(json.dumps(request).encode() + b"\n")
        self.process.stdin.flush()
        
        # 读取响应
        import select
        response = b""
        while True:
            ready, _, _ = select.select([self.process.stdout], [], [], 30)
            if ready:
                line = self.process.stdout.readline()
                if line:
                    response = line
                    break
        
        # 关闭 MCP
        self.process.terminate()
        self.process.wait()
        
        result = json.loads(response)
        return result.get("result", {}).get("content", [{}])[0].get("text", "")
    
    def close(self):
        """关闭 MCP 连接"""
        if self.process:
            self.process.terminate()
            self.process.wait()


# 测试
if __name__ == "__main__":
    handler = ImageUnderstanding()
    
    # 测试一个简单的请求
    print("初始化 MCP...")
    handler._start_mcp()
    print("MCP 已启动")
    
    # 关闭
    handler.close()
    print("测试完成")
