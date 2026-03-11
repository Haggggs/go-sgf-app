#!/usr/bin/env python3
"""
PDF OCR 一键优化脚本
自动处理PDF并输出优化后的OCR结果
"""

import os
import sys
import time
from pathlib import Path

# 配置
PDF_PATH = "/Users/galthran2027/Downloads/國運與天涯：我與父親胡宗南、母親葉霞翟的生命紀事 (胡為真 ，汪士淳) (Z-Library).pdf"
OUTPUT_DIR = "/Users/galthran2027/Downloads/國運與天涯_EasyOCR_v2"
VENV_PYTHON = "/Users/galthran2027/.openclaw/workspace/ocr_venv/bin/python3"

# EasyOCR 引擎代码
OCR_CODE = '''
import sys
sys.path.insert(0, "/Users/galthran2027/.openclaw/workspace/ocr_venv/lib/python3.14/site-packages")

import easyocr
from pdf2image import convert_from_path
from PIL import Image, ImageEnhance
import numpy as np
import os

# 初始化
print("初始化 EasyOCR...")
reader = easyocr.Reader(["ch_tra", "en"], gpu=False)
print("完成")

# PDF处理
pdf_path = "{pdf_path}"
pages = convert_from_path(pdf_path, dpi=400, first_page=1, last_page=20)

os.makedirs("{output_dir}", exist_ok=True)

for i, page in enumerate(pages, 1):
    print(f"处理第 {{i}}/{{len(pages)}} 页...", end="\\r")
    
    # 预处理
    img = page.convert("RGB")
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.3)
    
    # OCR
    results = reader.readtext(np.array(img))
    
    # 提取文字
    texts = []
    for bbox, text, conf in results:
        if conf > 0.15:
            texts.append(text)
    
    full_text = " ".join(texts)
    
    # 保存
    with open(f"{{output_dir}}/page_{{i}}.txt", "w", encoding="utf-8") as f:
        f.write(full_text)
    
    print(f"处理第 {{i}}/{{len(pages)}} 页... ({{len(full_text)}} 字符)")

print("\\n完成!")
'''

def main():
    """主函数"""
    print("=" * 60)
    print("PDF OCR 优化处理")
    print("=" * 60)
    
    # 创建输出目录
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # 写入OCR代码
    with open('/tmp/run_ocr.py', 'w') as f:
        f.write(OCR_CODE.format(pdf_path=PDF_PATH, output_dir=OUTPUT_DIR))
    
    # 运行
    print(f"开始处理...")
    start_time = time.time()
    
    os.system(f"{VENV_PYTHON} /tmp/run_ocr.py")
    
    elapsed = time.time() - start_time
    print(f"\\n处理完成! 耗时: {elapsed/60:.1f} 分钟")
    
    # 统计结果
    files = os.listdir(OUTPUT_DIR)
    txt_files = [f for f in files if f.endswith('.txt')]
    
    total_chars = 0
    for f in txt_files:
        with open(f"{OUTPUT_DIR}/{f}", 'r') as fp:
            total_chars += len(fp.read())
    
    print(f"处理页面: {len(txt_files)}")
    print(f"总字符数: {total_chars}")
    print(f"输出目录: {OUTPUT_DIR}")

if __name__ == '__main__':
    main()
