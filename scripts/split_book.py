#!/usr/bin/env python3
"""
电子书自动拆分脚本
用法: python3 split_book.py <电子书路径> [每部分行数]
"""

import os
import sys

def split_book(input_file, lines_per_part=3200):
    """按行数拆分电子书"""
    
    # 读取文件
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    total_lines = len(lines)
    num_parts = (total_lines + lines_per_part - 1) // lines_per_part
    
    base_name = os.path.basename(input_file).replace('.txt', '').replace(' ', '_')
    output_dir = os.path.dirname(input_file)
    
    if output_dir:
        output_dir = output_dir + "/"
    else:
        output_dir = "./"
    
    for i in range(num_parts):
        start = i * lines_per_part
        end = min((i + 1) * lines_per_part, total_lines)
        
        output_file = f"{output_dir}{base_name}_第{i+1}部分.txt"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.writelines(lines[start:end])
        
        print(f"✓ 已生成: {output_file} ({end - start} 行)")
    
    print(f"\n拆分完成: 共 {num_parts} 部分, {total_lines} 行")
    return num_parts

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 split_book.py <电子书路径> [每部分行数]")
        print("示例: python3 split_book.py ~/knowledge/电子书/书名.txt 3200")
        sys.exit(1)
    
    input_file = os.path.expanduser(sys.argv[1])
    lines_per_part = int(sys.argv[2]) if len(sys.argv) > 2 else 3200
    
    if not os.path.exists(input_file):
        print(f"错误: 文件不存在: {input_file}")
        sys.exit(1)
    
    print(f"正在拆分: {input_file}")
    print(f"每部分行数: {lines_per_part}\n")
    
    split_book(input_file, lines_per_part)
