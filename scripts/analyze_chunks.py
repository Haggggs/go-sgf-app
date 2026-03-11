#!/usr/bin/env python3
"""
自动分批上传到飞书 - 优化版 v2
问题：飞书append会压缩内容，需要用更小的批次
"""

import os
import sys

WORKSPACE = "/Users/galthran2027/.openclaw/workspace"

def split_into_small_chunks(content, max_chars=5000):
    """按更小的单位分割内容"""
    chunks = []
    paragraphs = content.split('\n\n')
    current = ""
    
    for para in paragraphs:
        if len(current) + len(para) + 2 > max_chars:
            if current:
                chunks.append(current.strip())
            # 如果单段就超过限制，按行分割
            if len(para) > max_chars:
                lines = para.split('\n')
                for line in lines:
                    if len(current) + len(line) + 1 > max_chars:
                        if current:
                            chunks.append(current.strip())
                        current = line
                    else:
                        current += '\n' + line
            else:
                current = para
        else:
            current += '\n\n' + para
    
    if current.strip():
        chunks.append(current.strip())
    
    return chunks

def main(book_name):
    print(f"📖 处理: {book_name}\n")
    
    notes_dir = f"{WORKSPACE}/knowledge/读书笔记"
    
    # 读取所有部分
    all_content = f"# {book_name}\n\n"
    i = 1
    while True:
        part_file = f"{notes_dir}/阅读笔记-{book_name}_第{i}部分.md"
        if os.path.exists(part_file):
            with open(part_file, 'r', encoding='utf-8') as f:
                all_content += f.read() + "\n\n"
            i += 1
        else:
            break
    
    total_chars = len(all_content)
    print(f"总字符: {total_chars} (~{total_chars//2} 中文字)")
    
    # 分割成小chunk
    chunks = split_into_small_chunks(all_content, max_chars=5000)
    print(f"将分 {len(chunks)} 批上传 (每批~5000字符)\n")
    
    # 打印每个chunk的大小供调试
    for i, c in enumerate(chunks[:5]):
        print(f"  Chunk {i+1}: {len(c)} 字符")
    if len(chunks) > 5:
        print(f"  ... 共 {len(chunks)} 个")
    print()
    
    print("建议手动分批上传，因为：")
    print("1. 飞书API每次append有字数限制")
    print("2. 需要创建文档后逐个append")
    print("3. 建议每批3000-5000字符")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 analyze_chunks.py <书名>")
        sys.exit(1)
    
    main(sys.argv[1])
