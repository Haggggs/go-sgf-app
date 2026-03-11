#!/usr/bin/env python3
"""
电子书转换器 - 支持 EPUB、PDF 等格式转换为 TXT
"""

import os
import sys
import argparse
import subprocess
import shutil
from pathlib import Path

# 默认配置
DEFAULT_KNOWLEDGE_DIR = os.path.expanduser("~/.openclaw/workspace/knowledge/电子书/")
DEFAULT_OUTPUT_DIR = "/tmp/"

# Calibre 路径 (Mac)
CALIBRE_PATHS = [
    "/Applications/calibre.app/Contents/MacOS/ebook-convert",
    "ebook-convert",
    "calibre"
]

def find_calibre():
    """查找可用的 Calibre"""
    for path in CALIBRE_PATHS:
        try:
            result = subprocess.run(
                [path, "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                return path
        except:
            continue
    return None

def convert_epub(input_file, output_file):
    """使用 Calibre 转换 EPUB"""
    calibre = find_calibre()
    if not calibre:
        print("❌ 未找到 Calibre，请安装: brew install calibre")
        return False
    
    try:
        cmd = [calibre, input_file, output_file]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if result.returncode == 0:
            print(f"✅ EPUB转换成功: {output_file}")
            return True
        else:
            print(f"❌ EPUB转换失败: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 转换出错: {e}")
        return False

def convert_pdf(input_file, output_file):
    """使用 pdftotext 转换 PDF"""
    try:
        cmd = ["pdftotext", input_file, output_file]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode == 0 and os.path.exists(output_file):
            print(f"✅ PDF转换成功: {output_file}")
            return True
        else:
            print(f"❌ PDF转换失败: {result.stderr}")
            return False
    except FileNotFoundError:
        print("❌ pdftotext 未找到，请安装: brew install poppler")
        return False
    except Exception as e:
        print(f"❌ 转换出错: {e}")
        return False

def get_output_filename(input_path, output_dir):
    """生成输出文件名"""
    basename = os.path.splitext(os.path.basename(input_path))[0]
    return os.path.join(output_dir, f"{basename}.txt")

def convert_file(input_file, output_dir=DEFAULT_OUTPUT_DIR):
    """转换单个文件"""
    if not os.path.exists(input_file):
        print(f"❌ 文件不存在: {input_file}")
        return None
    
    ext = os.path.splitext(input_file)[1].lower()
    output_file = get_output_filename(input_file, output_dir)
    
    if ext == ".epub" or ext == ".mobi" or ext == ".azw3" or ext == ".html":
        success = convert_epub(input_file, output_file)
    elif ext == ".pdf":
        success = convert_pdf(input_file, output_file)
    else:
        print(f"❌ 不支持的格式: {ext}")
        return None
    
    return output_file if success else None

def copy_to_knowledge(file_path, knowledge_dir):
    """复制文件到知识库"""
    os.makedirs(knowledge_dir, exist_ok=True)
    dest = os.path.join(knowledge_dir, os.path.basename(file_path))
    shutil.copy2(file_path, dest)
    print(f"✅ 已复制到知识库: {dest}")
    return dest

def convert_folder(folder_path, output_dir, copy_to_knowledge_flag, knowledge_dir):
    """转换文件夹中的所有电子书"""
    supported_exts = (".epub", ".pdf", ".mobi", ".azw3", ".html")
    files = []
    
    for root, dirs, filenames in os.walk(folder_path):
        for filename in filenames:
            if filename.lower().endswith(supported_exts):
                files.append(os.path.join(root, filename))
    
    if not files:
        print("❌ 文件夹中没有找到支持的电子书文件")
        return
    
    print(f"📚 找到 {len(files)} 个电子书文件\n")
    
    success_count = 0
    for i, file in enumerate(files, 1):
        print(f"[{i}/{len(files)}] 转换: {os.path.basename(file)}")
        result = convert_file(file, output_dir)
        if result and copy_to_knowledge_flag:
            copy_to_knowledge(result, knowledge_dir)
        if result:
            success_count += 1
        print()
    
    print(f"📊 完成: 成功 {success_count}/{len(files)} 个文件")

def main():
    parser = argparse.ArgumentParser(description="电子书转换器 - EPUB/PDF 转 TXT")
    parser.add_argument("-i", "--input", required=True, help="输入文件或文件夹路径")
    parser.add_argument("-o", "--output", default=DEFAULT_OUTPUT_DIR, help=f"输出目录 (默认: {DEFAULT_OUTPUT_DIR})")
    parser.add_argument("--copy", action="store_true", help="转换后自动复制到知识库")
    parser.add_argument("--knowledge-dir", default=DEFAULT_KNOWLEDGE_DIR, help=f"知识库路径 (默认: {DEFAULT_KNOWLEDGE_DIR})")
    parser.add_argument("--format", default="txt", help="输出格式 (默认: txt)")
    
    args = parser.parse_args()
    
    input_path = os.path.abspath(os.path.expanduser(args.input))
    
    if os.path.isdir(input_path):
        convert_folder(input_path, args.output, args.copy, args.knowledge_dir)
    else:
        result = convert_file(input_path, args.output)
        if result and args.copy:
            copy_to_knowledge(result, args.knowledge_dir)

if __name__ == "__main__":
    main()
