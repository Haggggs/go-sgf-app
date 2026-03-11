#!/usr/bin/env python3
"""
一键OCR优化测试脚本
自动测试多种配置并选择最佳方案
"""

import os
import sys
import time

# 虚拟环境路径
VENV_PYTHON = "/Users/galthran2027/.openclaw/workspace/ocr_venv/bin/python3"

def run_command(cmd):
    """运行命令"""
    os.system(cmd)

def test_different_configs():
    """测试不同配置"""
    
    test_image = "/tmp/book1_test-001.png"
    
    configs = [
        ("EasyOCR (ch_tra+en)", f"""
import easyocr
reader = easyocr.Reader(['ch_tra','en'], gpu=False)
result = reader.readtext('{test_image}')
for b,t,c in result[:5]:
    if c > 0.2: print(t)
"""),
        ("EasyOCR (ch_sim+en)", f"""
import easyocr
reader = easyocr.Reader(['ch_sim','en'], gpu=False)
result = reader.readtext('{test_image}')
for b,t,c in result[:5]:
    if c > 0.2: print(t)
"""),
    ]
    
    print("=" * 60)
    print("OCR 引擎对比测试")
    print("=" * 60)
    
    for name, code in configs:
        print(f"\n【{name}】")
        start = time.time()
        
        # 保存代码
        with open('/tmp/test_ocr.py', 'w') as f:
            f.write(code)
        
        # 运行
        os.system(f"{VENV_PYTHON} /tmp/test_ocr.py 2>/dev/null")
        
        print(f"耗时: {time.time() - start:.2f}秒")

if __name__ == '__main__':
    test_different_configs()
