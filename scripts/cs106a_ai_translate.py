#!/usr/bin/env python3
"""
CS106A Lecture AI Translator
使用AI批量翻译讲座内容
"""

import os
import re
from pathlib import Path
from openai import OpenAI

# 配置
TRANSLATED_DIR = Path("/Users/galthran2027/.openclaw/workspace/knowledge/cs106a-translated")
OUTPUT_DIR = Path("/Users/galthran2027/.openclaw/workspace/knowledge/cs106a-translated")

# 初始化OpenAI客户端 (使用MiniMax兼容模式)
client = OpenAI(
    api_key=os.environ.get("MINIMAX_API_KEY", "your-api-key"),
    base_url="https://api.minimax.chat/v1"
)

SYSTEM_PROMPT = """你是一个专业的计算机科学课程翻译助手。你的任务是将Stanford CS106A编程方法论课程的讲座内容翻译成中文，并保持中英对照格式。

翻译要求：
1. 保持专业术语的英文原词（如Karel, Java, Eclipse等）
2. 保持讲座的原始结构和风格
3. 在中文翻译后面加上英文原文对照
4. 使用markdown格式
5. 技术术语首次出现时保留英文并给出中文解释

请翻译以下讲座内容："""

def translate_text(text, chunk_size=4000):
    """分块翻译文本"""
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])
    
    translated_chunks = []
    for i, chunk in enumerate(chunks):
        print(f"  翻译块 {i+1}/{len(chunks)}...")
        
        try:
            response = client.chat.completions.create(
                model="MiniMax-M2.1",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": f"请翻译以下讲座内容（第{i+1}部分，共{len(chunks)}部分）:\n\n{chunk}"}
                ],
                temperature=0.3
            )
            translated_chunks.append(response.choices[0].message.content)
        except Exception as e:
            print(f"  翻译错误: {e}")
            translated_chunks.append(f"[翻译失败: {e}]")
    
    return "\n\n".join(translated_chunks)

def update_lecture_file(lecture_file):
    """更新单个讲座文件"""
    with open(lecture_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查是否已翻译
    if "[待翻译]" not in content and "## 中文翻译" in content:
        # 检查是否已有翻译内容
        if len(content) > 10000:
            print(f"  {lecture_file.name} 已翻译，跳过")
            return False
    
    # 提取英文原文部分
    match = re.search(r'## 英文原文\n(.*?)\n---\n## 中文翻译', content, re.DOTALL)
    if not match:
        print(f"  {lecture_file.name} 格式错误")
        return False
    
    english_text = match.group(1).strip()
    
    # 如果英文太长，截取部分翻译
    if len(english_text) > 8000:
        english_text = english_text[:8000]
        print(f"  {lecture_file.name} 内容较长，翻译前8000字符")
    
    # 翻译
    chinese_translation = translate_text(english_text)
    
    # 更新内容
    new_content = content.replace(
        "## 中文翻译\n\n[待翻译]",
        f"## 中文翻译\n\n{chinese_translation}"
    )
    new_content = new_content.replace("*翻译进度: 0%", "*翻译进度: 50%")
    
    # 写回文件
    with open(lecture_file, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    return True

def main():
    # 获取所有讲座文件
    lecture_files = sorted(TRANSLATED_DIR.glob("Lecture*-bilingual.md"))
    
    print(f"找到 {len(lecture_files)} 个讲座文件")
    print("开始翻译...\n")
    
    # 逐个翻译
    for lecture_file in lecture_files:
        print(f"处理: {lecture_file.name}")
        try:
            update_lecture_file(lecture_file)
            print(f"  完成!")
        except Exception as e:
            print(f"  错误: {e}")
    
    print(f"\n翻译完成！")

if __name__ == "__main__":
    main()
