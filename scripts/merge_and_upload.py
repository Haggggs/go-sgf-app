#!/usr/bin/env python3
"""
合并笔记并自动分批上传到飞书
用法: python3 merge_and_upload.py <书名>

注意：需要先安装openclaw CLI并配置好
"""

import os
import sys
import time
import subprocess
import json

WORKSPACE = "/Users/galthran2027/.openclaw/workspace"

def run_openclaw(args):
    """运行openclaw命令"""
    cmd = ["openclaw"] + args
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise Exception(f"OpenClaw error: {result.stderr}")
    return result.stdout

def create_feishu_doc(title):
    """创建飞书文档"""
    output = run_openclaw(["feishu_doc", "--action", "create", "--title", title])
    
    # 解析输出
    # 输出格式可能是: {"doc_token": "...", "url": "...", ...}
    try:
        data = json.loads(output)
        if 'doc_token' in data:
            return data['doc_token'], data.get('url', '')
    except:
        pass
    
    # 尝试解析URL
    if 'docx/' in output:
        token = output.split('docx/')[1].strip().split()[0]
        return token, f"https://feishu.cn/docx/{token}"
    
    raise Exception(f"无法解析文档创建结果: {output}")

def append_to_feishu(doc_token, content, max_chars=15000):
    """分多次append内容到飞书"""
    
    # 分批处理
    chunks = []
    current = ""
    
    # 按段落分割
    paragraphs = content.split('\n\n')
    
    for para in paragraphs:
        if len(current) + len(para) + 2 > max_chars:
            if current:
                chunks.append(current)
            current = para
        else:
            current += '\n\n' + para
    
    if current:
        chunks.append(current)
    
    print(f"内容总长: {len(content)} 字符, 将分 {len(chunks)} 次上传\n")
    
    for i, chunk in enumerate(chunks, 1):
        try:
            # 使用临时文件避免命令行参数过长
            import tempfile
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
                f.write(chunk)
                temp_file = f.name
            
            # 读取文件内容作为输入
            with open(temp_file, 'r') as f:
                content_data = f.read()
            
            cmd = ["openclaw", "feishu_doc", "--action", "append", 
                   "--doc_token", doc_token]
            
            result = subprocess.run(cmd, input=content_data, capture_output=True, text=True)
            
            os.unlink(temp_file)
            
            if result.returncode == 0:
                print(f"  ✓ 第 {i}/{len(chunks)} 部分已上传")
            else:
                print(f"  ✗ 第 {i} 部分上传失败")
                
        except Exception as e:
            print(f"  ✗ 第 {i} 部分上传失败: {e}")
        
        time.sleep(1)
    
    return len(chunks)

def merge_and_upload(book_name):
    """合并笔记并上传飞书"""
    
    notes_dir = f"{WORKSPACE}/knowledge/读书笔记"
    
    # 查找所有部分
    parts = []
    i = 1
    while True:
        part_file = f"{notes_dir}/阅读笔记-{book_name}_第{i}部分.md"
        if os.path.exists(part_file):
            parts.append(part_file)
            i += 1
        else:
            break
    
    if not parts:
        print(f"错误: 未找到笔记文件")
        return
    
    print(f"找到 {len(parts)} 个部分笔记")
    
    # 合并内容
    merged_content = f"# {book_name} 超详细完整版\n\n"
    
    for i, part_file in enumerate(parts, 1):
        print(f"读取第{i}部分: {os.path.basename(part_file)}")
        with open(part_file, 'r', encoding='utf-8') as f:
            merged_content += f.read() + "\n\n"
    
    # 统计
    char_count = len(merged_content)
    print(f"\n合并完成: {char_count} 字符, 约 {char_count//2} 字\n")
    
    # 创建飞书文档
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
    num_chunks = append_to_feishu(doc_token, merged_content)
    
    print(f"\n✅ 全部完成!")
    print(f"   书名: {book_name}")
    print(f"   总字符: {char_count}")
    print(f"   上传: {num_chunks} 次")
    print(f"   链接: {url}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 merge_and_upload.py <书名>")
        print("示例: python3 merge_and_upload.py The_Anxious_Generation")
        sys.exit(1)
    
    book_name = sys.argv[1]
    merge_and_upload(book_name)
