#!/usr/bin/env python3
"""
合并笔记为完整版
用法: python3 merge_notes.py <书名>
"""

import os
import sys
import time

WORKSPACE = "/Users/galthran2027/.openclaw/workspace"
NOTES_DIR = f"{WORKSPACE}/knowledge/读书笔记"

def merge_notes(book_name):
    """合并所有部分笔记"""
    
    # 查找所有部分
    parts = []
    i = 1
    while True:
        part_file = f"{NOTES_DIR}/阅读笔记-{book_name}_第{i}部分.md"
        if os.path.exists(part_file):
            parts.append(part_file)
            i += 1
        else:
            break
    
    if not parts:
        print(f"错误: 未找到笔记文件: 阅读笔记-{book_name}_第X部分.md")
        return False
    
    print(f"找到 {len(parts)} 个部分笔记")
    
    # 合并内容
    merged_content = f"# {book_name} 超详细完整版\n\n"
    
    for i, part_file in enumerate(parts, 1):
        print(f"读取第{i}部分: {os.path.basename(part_file)}")
        with open(part_file, 'r', encoding='utf-8') as f:
            content = f.read()
            # 跳过重复的标题
            lines = content.split('\n')
            skip_title = True
            for line in lines:
                if skip_title and line.startswith('#'):
                    continue
                skip_title = False
                merged_content += line + '\n'
            
            merged_content += "\n\n---\n\n"
    
    # 写入完整版
    output_file = f"{NOTES_DIR}/{book_name}_完整版.md"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(merged_content)
    
    # 统计字数
    char_count = len(merged_content)
    word_count = char_count // 2  # 粗略估计
    
    print(f"\n✓ 合并完成: {output_file}")
    print(f"  总字数: 约 {word_count} 字")
    print(f"  字符数: {char_count}")
    
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 merge_notes.py <书名>")
        print("示例: python3 merge_notes.py Empire_of_Pain")
        sys.exit(1)
    
    book_name = sys.argv[1]
    merge_notes(book_name)
