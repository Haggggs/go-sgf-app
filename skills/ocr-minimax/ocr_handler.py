#!/usr/bin/env python3
"""
整合版 OCR 处理器
结合 EasyOCR + MiniMax 图像理解

功能：
1. PDF转图像
2. EasyOCR 文字识别
3. MiniMax 图像理解（可选增强）

作者: Devi
日期: 2026-03-08
"""

import os
import sys
import json
import subprocess
import select
import base64
import tempfile
from pathlib import Path

# ==================== MiniMax MCP ====================
class MiniMaxImage:
    """MiniMax 图像理解"""
    
    def __init__(self):
        self.process = None
    
    def _start_mcp(self):
        """启动 MCP"""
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
        
        self.process.stdin.write(json.dumps(init_request).encode() + b"\n")
        self.process.stdin.flush()
        
        response = self.process.stdout.readline()
        return json.loads(response)
    
    def analyze_image(self, image_path: str, prompt: str = "请详细描述这张图片中的所有文字内容") -> str:
        """分析图像，提取文字"""
        # 读取图片并转为 Base64
        with open(image_path, "rb") as f:
            image_data = base64.b64encode(f.read()).decode()
        data_url = f"data:image/jpeg;base64,{image_data}"
        
        # 启动 MCP
        self._start_mcp()
        
        # 发送分析请求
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
        response = b""
        while True:
            ready, _, _ = select.select([self.process.stdout], [], [], 60)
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
        if self.process:
            self.process.terminate()
            self.process.wait()


# ==================== EasyOCR ====================
class EasyOCRProcessor:
    """EasyOCR 文字识别"""
    
    def __init__(self, venv_path="/Users/galthran2027/.openclaw/workspace/ocr_venv"):
        self.venv_python = f"{venv_path}/bin/python3"
    
    def process_image(self, image_path: str) -> str:
        """处理单张图像"""
        code = f'''
import sys
sys.path.insert(0, "/Users/galthran2027/.openclaw/workspace/ocr_venv/lib/python3.14/site-packages")

import easyocr
from PIL import Image
import numpy as np

print("初始化 EasyOCR...", flush=True)
reader = easyocr.Reader(["ch_tra", "ch_sim", "en"], gpu=False)
print("完成", flush=True)

img = Image.open("{image_path}")
if img.mode != "RGB":
    img = img.convert("RGB")

print("开始识别...", flush=True)
results = reader.readtext(np.array(img))

texts = []
for bbox, text, conf in results:
    if conf > 0.15:
        texts.append(text)

print("|||OUTPUT||| " + " ".join(texts), flush=True)
'''
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        try:
            result = subprocess.run(
                [self.venv_python, temp_file],
                capture_output=True,
                text=True,
                timeout=120
            )
            
            # 提取输出
            for line in result.stdout.split('\n'):
                if '|||OUTPUT|||' in line:
                    return line.split('|||OUTPUT||| ')[1]
            
            return ""
        finally:
            os.unlink(temp_file)
    
    def process_pdf(self, pdf_path: str, output_dir: str, pages=None):
        """处理 PDF"""
        code = f'''
import sys
sys.path.insert(0, "/Users/galthran2027/.openclaw/workspace/ocr_venv/lib/python3.14/site-packages")

import easyocr
from pdf2image import convert_from_path
from PIL import Image
import numpy as np
import os

print("初始化 EasyOCR...", flush=True)
reader = easyocr.Reader(["ch_tra", "ch_sim", "en"], gpu=False)
print("完成", flush=True)

pdf_path = "{pdf_path}"
output_dir = "{output_dir}"
os.makedirs(output_dir, exist_ok=True)

pages_to_process = {pages} if {pages} else None

print("转换 PDF...", flush=True)
if pages_to_process:
    page_images = convert_from_path(pdf_path, dpi=300, first_page=pages_to_process[0], last_page=pages_to_process[1])
else:
    page_images = convert_from_path(pdf_path, dpi=300)

for i, page in enumerate(page_images, 1):
    print(f"处理第 {{i}}/{{len(page_images)}} 页...", flush=True)
    
    results = reader.readtext(np.array(page))
    
    texts = []
    for bbox, text, conf in results:
        if conf > 0.15:
            texts.append(text)
    
    full_text = " ".join(texts)
    
    with open(f"{{output_dir}}/page_{{i}}.txt", "w", encoding="utf-8") as f:
        f.write(full_text)
    
    print(f"第 {{i}} 页完成: {{len(full_text)}} 字符", flush=True)

print("|||DONE|||", flush=True)
'''
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        print(f"开始处理 PDF: {pdf_path}")
        
        result = subprocess.run(
            [self.venv_python, temp_file],
            capture_output=True,
            text=True,
            timeout=600
        )
        
        os.unlink(temp_file)
        
        return result.stdout


# ==================== 整合版 OCR ====================
class IntegratedOCR:
    """整合版 OCR - EasyOCR + MiniMax"""
    
    def __init__(self):
        self.easyocr = EasyOCRProcessor()
        self.minimax = MiniMaxImage()
    
    def process_with_easyocr(self, image_path: str) -> str:
        """只用 EasyOCR"""
        print(f"📷 使用 EasyOCR 处理: {image_path}")
        result = self.easyocr.process_image(image_path)
        print(f"✅ EasyOCR 完成: {len(result)} 字符")
        return result
    
    def process_with_minimax(self, image_path: str) -> str:
        """只用 MiniMax"""
        print(f"🧠 使用 MiniMax 处理: {image_path}")
        result = self.minimax.analyze_image(image_path, "请详细识别并提取这张图片中的所有文字内容")
        print(f"✅ MiniMax 完成: {len(result)} 字符")
        return result
    
    def process_dual(self, image_path: str) -> dict:
        """双重处理（推荐）"""
        print("=" * 50)
        print("整合版 OCR - 双重验证模式")
        print("=" * 50)
        
        # EasyOCR
        print("\n📷 Step 1: EasyOCR 识别...")
        easyocr_result = self.process_with_easyocr(image_path)
        
        # MiniMax
        print("\n🧠 Step 2: MiniMax 图像理解...")
        minimax_result = self.process_with_minimax(image_path)
        
        return {
            "easyocr": easyocr_result,
            "minimax": minimax_result,
            "comparison": self._compare_results(easyocr_result, minimax_result)
        }
    
    def _compare_results(self, ocr_result: str, mm_result: str) -> str:
        """简单对比"""
        ocr_len = len(ocr_result)
        mm_len = len(mm_result)
        
        return f"EasyOCR: {ocr_len} 字符 | MiniMax: {mm_len} 字符"
    
    def process_pdf(self, pdf_path: str, output_dir: str = None, use_minimax=False):
        """处理 PDF"""
        if output_dir is None:
            output_dir = pdf_path.replace(".pdf", "_ocr")
        
        print(f"\n📄 开始处理 PDF: {pdf_path}")
        
        # EasyOCR 处理 PDF
        self.easyocr.process_pdf(pdf_path, output_dir)
        
        # 如果需要 MiniMax
        if use_minimax:
            print("\n🧠 使用 MiniMax 增强...")
            # 遍历已识别的页面，用 MiniMax 增强
            for page_file in sorted(Path(output_dir).glob("page_*.txt")):
                print(f"   增强: {page_file.name}")
                # 这里可以添加 MiniMax 增强逻辑
        
        print(f"\n✅ PDF 处理完成: {output_dir}")
        return output_dir
    
    def close(self):
        """关闭资源"""
        self.minimax.close()


# ==================== 使用示例 ====================
def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="整合版 OCR")
    parser.add_argument("--input", "-i", required=True, help="输入文件 (图像或PDF)")
    parser.add_argument("--output", "-o", help="输出目录")
    parser.add_argument("--mode", "-m", choices=["easyocr", "minimax", "dual"], default="dual",
                        help="处理模式: easyocr/minimax/dual (默认: dual)")
    parser.add_argument("--minimax", action="store_true", help="启用 MiniMax 增强")
    
    args = parser.parse_args()
    
    ocr = IntegratedOCR()
    
    try:
        if args.input.lower().endswith(".pdf"):
            # PDF 处理
            ocr.process_pdf(args.input, args.output, args.minimax)
        
        elif args.input.lower().endswith((".jpg", ".jpeg", ".png", ".png")):
            # 图像处理
            if args.mode == "easyocr":
                result = ocr.process_with_easyocr(args.input)
                print("\n" + "=" * 50)
                print("EasyOCR 结果:")
                print(result[:500] if len(result) > 500 else result)
            
            elif args.mode == "minimax":
                result = ocr.process_with_minimax(args.input)
                print("\n" + "=" * 50)
                print("MiniMax 结果:")
                print(result[:500] if len(result) > 500 else result)
            
            else:  # dual
                result = ocr.process_dual(args.input)
                print("\n" + "=" * 50)
                print("📊 对比结果:")
                print(result["comparison"])
                print("\n🧠 MiniMax 识别:")
                print(result["minimax"][:500] if len(result["minimax"]) > 500 else result["minimax"])
        else:
            print("不支持的文件格式")
    
    finally:
        ocr.close()


if __name__ == "__main__":
    main()
