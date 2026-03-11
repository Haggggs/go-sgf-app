#!/usr/bin/env python3
"""
飞书文档自动上传
用法: python3 upload_to_feishu.py <书名>
"""

import os
import sys
import time
import subprocess

WORKSPACE = "/Users/galthran2027/.openclaw/workspace"
NOTES_DIR = f"{WORKSPACE}/knowledge/读书笔记"

def create_feishu_doc(title):
    """创建飞书文档"""
    
    cmd = [
        "openclaw", "feishu_doc",
        "--action", "create",
        "--title", title
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    
    import json
    try:
        data = json.loads(result.stdout)
        if 'doc_token' in data:
            return data['doc_token'], data.get('url', '')
        # 尝试其他格式
        for key in data:
            if isinstance(data[key], dict) and 'doc_token' in data[key]:
                return data[key]['doc_token'], data[key].get('url', '')
    except:
        pass
    
    # 尝试解析输出
    output = result.stdout
    if 'docx/' in output:
        token = output.split('docx/')[1].strip()
        return token, f"https://feishu.cn/docx/{token}"
    
    raise Exception(f"无法解析文档创建结果: {output}")

def append_to_feishu(doc_token, content):
    """分次append内容"""
    
    # 按段落拆分，每次约1-1.5万字
    chunk_size = 12000
    chunks = [content[i:i+chunk_size] for i in range(0, len(content), chunk_size)]
    
    print(f"内容总长: {len(content)} 字符, 将分 {len(chunks)} 次上传")
    
    for i, chunk in enumerate(chunks, 1):
        cmd = [
            "openclaw", "feishu_doc",
            "--action", "append",
            "--doc_token", doc_token,
            "--content", chunk
        ]
        
        try:
            subprocess.run(cmd, check=True, capture_output=True, text=True)
            print(f"  ✓ 第 {i}/{len(chunks)} 部分已上传")
        except Exception as e:
            print(f"  ✗ 第 {i} 部分上传失败: {e}")
        
        # 避免请求过快
        time.sleep(1)
    
    return len(chunks)

def upload_to_feishu(book_name):
    """主流程"""
    
    # 读取完整笔记
    note_file = f"{NOTES_DIR}/{book_name}_完整版.md"
    
    if not os.path.exists(note_file):
        print(f"错误: 文件不存在: {note_file}")
        return
    
    print(f"读取笔记: {note_file}")
    
    with open(note_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print(f"内容长度: {len(content)} 字符\n")
    
    # 创建文档
    title = f"阅读笔记-{book_name} 超详细完整版"
    print(f"创建飞书文档: {title}")
    
    try:
        doc_token, url = create_feishu_doc(title)
        print(f"✓ 文档创建成功: {url}\n")
    except Exception as e:
        print(f"✗ 文档创建失败: {e}")
        return
    
    # 分次上传
    print("开始上传内容...")
    num_chunks = append_to_feishu(doc_token, content)
    
    print(f"\n✅ 全部完成!")
    print(f"   书名: {book_name}")
    print(f"   上传: {num_chunks} 次")
    print(f"   链接: {url}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 upload_to_feishu.py <书名>")
        print("示例: python3 upload_to_feishu.py Empire_of_Pain")
        sys.exit(1)
    
    book_name = sys.argv[1]
    upload_to_feishu(book_name)
