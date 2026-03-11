#!/usr/bin/env python3
"""
自动分批上传到飞书 - 改进版
用法: python3 auto_upload.py <书名>
"""

import os
import sys
import time

WORKSPACE = "/Users/galthran2027/.openclaw/workspace"

def read_parts(book_name):
    """读取所有部分笔记"""
    notes_dir = f"{WORKSPACE}/knowledge/读书笔记"
    
    parts = []
    i = 1
    while True:
        part_file = f"{notes_dir}/阅读笔记-{book_name}_第{i}部分.md"
        if os.path.exists(part_file):
            with open(part_file, 'r', encoding='utf-8') as f:
                parts.append(f.read())
            i += 1
        else:
            break
    
    return parts

def create_doc(title):
    """创建飞书文档"""
    from openclaw import OpenClaw
    claw = OpenClaw()
    result = claw.feishu_doc(action="create", title=title)
    return result['doc_token'], result['url']

def split_content(content, max_size=12000):
    """按大小分割内容"""
    chunks = []
    lines = content.split('\n')
    current = ""
    
    for line in lines:
        if len(current) + len(line) + 1 > max_size:
            if current:
                chunks.append(current)
            current = line
        else:
            current += '\n' + line
    
    if current:
        chunks.append(current)
    
    return chunks

def upload_chunks(doc_token, chunks):
    """分批上传"""
    from openclaw import OpenClaw
    claw = OpenClaw()
    
    for i, chunk in enumerate(chunks, 1):
        try:
            claw.feishu_doc(
                action="append",
                doc_token=doc_token,
                content=chunk
            )
            print(f"  ✓ 第 {i}/{len(chunks)} 部分")
        except Exception as e:
            print(f"  ✗ 第 {i} 部分失败: {e}")
        time.sleep(1)
    
    return len(chunks)

def main(book_name):
    print(f"📖 处理: {book_name}\n")
    
    # 读取
    parts = read_parts(book_name)
    if not parts:
        print("错误: 未找到笔记文件")
        return
    
    print(f"找到 {len(parts)} 个部分")
    
    # 合并
    content = "\n\n".join(parts)
    print(f"总字符: {len(content)} (~{len(content)//2} 字)\n")
    
    # 分割
    chunks = split_content(content, max_size=12000)
    print(f"将分 {len(chunks)} 批上传\n")
    
    # 创建文档
    title = f"阅读笔记-{book_name} 超详细完整版"
    print(f"创建文档: {title}")
    
    try:
        doc_token, url = create_doc(title)
        print(f"✓ 创建成功: {url}\n")
    except Exception as e:
        print(f"✗ 创建失败: {e}")
        return
    
    # 上传
    print("开始上传...")
    num = upload_chunks(doc_token, chunks)
    
    print(f"\n✅ 完成! 共 {num} 批, {len(content)} 字符")
    print(f"📄 {url}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 auto_upload.py <书名>")
        sys.exit(1)
    
    main(sys.argv[1])
