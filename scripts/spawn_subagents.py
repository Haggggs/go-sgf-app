#!/usr/bin/env python3
"""
并行启动subagent生成笔记
用法: python3 spawn_subagents.py <书名> <部分数>

注意：需要先配置OpenClaw Python SDK
pip install openclaw
"""

import os
import sys
import time

WORKSPACE = "/Users/galthran2027/.openclaw/workspace"

def get_subagent_prompt(book_name, part_num):
    """生成subagent提示词"""
    
    part_file = f"{WORKSPACE}/{book_name}_第{part_num}部分.txt"
    
    return f"""请读取 {part_file}

这是关于{book_name}的书籍。请生成一份**超详细的中文读书笔记**，要求：

1. **书籍概述** - 作者简介、创作背景，主要内容、核心观点
2. **主题探讨** - 深入分析书中主题
3. **精彩片段** - 详细描述书中的精彩段落
4. **读后感** - 心得体会

**重要**：
- 用**中文**输出
- 字数必须达到**2万字以上**（越多越好）
- 内容详细深入
- 保存到 {WORKSPACE}/knowledge/读书笔记/阅读笔记-{book_name}_第{part_num}部分.md

直接保存文件，不要询问确认。"""

def spawn_subagents(book_name, num_parts):
    """启动多个subagent任务"""
    
    try:
        from openclaw import OpenClaw
        claw = OpenClaw()
        use_sdk = True
    except ImportError:
        use_sdk = False
        print("注意: 未安装OpenClaw SDK，将使用CLI方式")
    
    for i in range(1, num_parts + 1):
        prompt = get_subagent_prompt(book_name, i)
        
        if use_sdk:
            try:
                result = claw.sessions_spawn(
                    label=f"{book_name}-p{i}",
                    mode="run",
                    runtime="subagent",
                    task=prompt,
                    timeoutSeconds=600
                )
                if result.get('status') == 'accepted':
                    print(f"✓ 已启动: {book_name}-p{i}")
                else:
                    print(f"✗ 启动失败 {book_name}-p{i}: {result}")
            except Exception as e:
                print(f"✗ 启动失败 {book_name}-p{i}: {e}")
        else:
            # 使用subprocess + openclaw CLI
            import subprocess
            
            # 构建命令 - 使用heredoc避免引号问题
            script = f'''
import json
result = {{
    "label": "{book_name}-p{i}",
    "mode": "run", 
    "runtime": "subagent",
    "task": """{prompt}""",
    "timeoutSeconds": 600
}}
print(json.dumps(result))
'''
            
            cmd = [
                "python3", "-c",
                f"from openclaw import OpenClaw; claw = OpenClaw(); print(claw.sessions_spawn(**{json.dumps({{'label':'{book_name}-p{i}','mode':'run','runtime':'subagent','task':{json.dumps(prompt)},'timeoutSeconds':600}})}))"
            ]
            
            try:
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                if result.returncode == 0 and 'accepted' in result.stdout:
                    print(f"✓ 已启动: {book_name}-p{i}")
                else:
                    print(f"✗ 启动失败 {book_name}-p{i}: {result.stderr or result.stdout}")
            except Exception as e:
                print(f"✗ 启动失败 {book_name}-p{i}: {e}")
        
        # 避免同时启动太多
        time.sleep(3)
    
    print(f"\n全部启动完成: {num_parts} 个任务")
    print("请等待任务完成后，执行:")
    print(f"  python3 {WORKSPACE}/scripts/merge_notes.py {book_name}")
    print(f"  python3 {WORKSPACE}/scripts/upload_to_feishu.py {book_name}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("用法: python3 spawn_subagents.py <书名> <部分数>")
        print("示例: python3 spawn_subagents.py Empire_of_Pain 4")
        sys.exit(1)
    
    book_name = sys.argv[1]
    num_parts = int(sys.argv[2])
    
    print(f"正在为《{book_name}》启动 {num_parts} 个并行任务...\n")
    spawn_subagents(book_name, num_parts)
