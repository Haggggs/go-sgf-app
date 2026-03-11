#!/usr/bin/env python3
"""
电子书笔记处理主脚本 - 一键完成所有流程
用法: python3 process_book.py <书名> [每部分行数]
示例: python3 process_book.py Empire_of_Pain 3200
"""

import os
import sys
import subprocess
import time

WORKSPACE = "/Users/galthran2027/.openclaw/workspace"
SCRIPTS_DIR = f"{WORKSPACE}/scripts"

def run_cmd(cmd, description):
    """运行命令并打印结果"""
    print(f"\n{'='*50}")
    print(f"▶ {description}")
    print(f"{'='*50}")
    
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(result.stdout)
        return True
    else:
        print(f"✗ 错误: {result.stderr}")
        return False

def process_book(book_name, lines_per_part=3200):
    """处理一本书的完整流程"""
    
    ebook_dir = f"{WORKSPACE}/knowledge/电子书"
    ebook_file = f"{ebook_dir}/{book_name}.txt"
    
    # 检查电子书文件
    # 尝试多种可能的文件名
    possible_files = [
        f"{ebook_dir}/{book_name}.txt",
        f"{ebook_dir}/{book_name}_*.txt",  # 模糊匹配
    ]
    
    # 查找实际文件
    actual_file = None
    for pattern in possible_files:
        if '*' in pattern:
            import glob
            matches = glob.glob(pattern)
            if matches:
                actual_file = matches[0]
                break
        elif os.path.exists(pattern):
            actual_file = pattern
            break
    
    if not actual_file:
        print(f"错误: 未找到电子书文件: {book_name}")
        print(f"请确保文件存在于: {ebook_dir}/")
        return
    
    ebook_file = actual_file
    print(f"找到电子书: {ebook_file}")
    
    # ========== 步骤1: 拆分 ==========
    print("\n" + "="*60)
    print("步骤1: 拆分电子书")
    print("="*60)
    
    cmd = f"python3 {SCRIPTS_DIR}/split_book.py '{ebook_file}' {lines_per_part}"
    if not run_cmd(cmd, "拆分电子书"):
        return
    
    time.sleep(2)
    
    # ========== 步骤2: 启动subagent ==========
    print("\n" + "="*60)
    print("步骤2: 启动并行处理")
    print("="*60)
    
    # 计算部分数
    part_files = []
    i = 1
    while True:
        part_file = f"{WORKSPACE}/{book_name}_第{i}部分.txt"
        if os.path.exists(part_file):
            part_files.append(part_file)
            i += 1
        else:
            break
    
    num_parts = len(part_files)
    print(f"将启动 {num_parts} 个并行任务\n")
    
    cmd = f"python3 {SCRIPTS_DIR}/spawn_subagents.py '{book_name}' {num_parts}"
    if not run_cmd(cmd, "启动并行任务"):
        return
    
    # 等待用户确认
    print("\n" + "="*60)
    print("⏳ 等待笔记生成完成...")
    print("="*60)
    print(f"请等待所有 {num_parts} 个任务完成后，再运行下一步。")
    print(f"完成后执行: python3 {SCRIPTS_DIR}/merge_notes.py {book_name}")
    print(f"然后执行: python3 {SCRIPTS_DIR}/upload_to_feishu.py {book_name}")

def main():
    if len(sys.argv) < 2:
        print("""
╔════════════════════════════════════════════════════════════╗
║         电子书笔记处理自动化 - 一键处理流程           ║
╠════════════════════════════════════════════════════════════╣
║  用法: python3 process_book.py <书名> [每部分行数]    ║
║                                                        ║
║  示例:                                                ║
║    python3 process_book.py Empire_of_Pain              ║
║    python3 process_book.py Filterworld 3200           ║
║                                                        ║
║  注意: 此脚本会启动并行任务生成笔记，               ║
║        完成后需手动执行合并和上传步骤               ║
╚════════════════════════════════════════════════════════════╝
        """)
        sys.exit(1)
    
    book_name = sys.argv[1]
    lines_per_part = int(sys.argv[2]) if len(sys.argv) > 2 else 3200
    
    print(f"""
╔════════════════════════════════════════════════════════════╗
║         电子书笔记处理自动化                           ║
╠════════════════════════════════════════════════════════════╣
║  书名: {book_name}
║  每部分行数: {lines_per_part}
╚════════════════════════════════════════════════════════════╝
    """)
    
    process_book(book_name, lines_per_part)

if __name__ == "__main__":
    main()
