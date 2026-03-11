#!/usr/bin/env python3
"""分批append大文档到飞书"""

import sys
sys.path.insert(0, '/opt/homebrew/lib/node_modules/openclaw')

from openclaw.extensions.feishu import feishu_doc
import time

DOC_TOKEN = "WrEedWZLPopD5mxv7w9cSXzGnEg"  # A Spy Among Friends
FILE_PATH = "/Users/galthran2027/.openclaw/workspace/knowledge/读书笔记/阅读笔记-A_Spy_Among_Friends_完整版.md"

# 读取文件
with open(FILE_PATH, 'r', encoding='utf-8') as f:
    content = f.read()

# 分块（每次约8000字符）
chunk_size = 8000
chunks = []
for i in range(0, len(content), chunk_size):
    chunks.append(content[i:i+chunk_size])

print(f"总字符数: {len(content)}, 分 {len(chunks)} 块上传")

# 分批append
for idx, chunk in enumerate(chunks):
    result = feishu_doc({
        "action": "append",
        "doc_token": DOC_TOKEN,
        "content": chunk
    })
    print(f"块 {idx+1}/{len(chunks)}: {'OK' if result.get('success') else 'FAIL'}")
    time.sleep(0.5)  # 避免API限流

print("完成!")
