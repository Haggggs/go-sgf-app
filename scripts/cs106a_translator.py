#!/usr/bin/env python3
"""
CS106A Lecture Translator
批量翻译Stanford CS106A课程讲座
"""

import os
import re
import html
from pathlib import Path

# 配置
TRANSCRIPTS_DIR = Path("/Users/galthran2027/Downloads/Stanford-CS106A/ProgrammingMethodology/materials/icspmcs106a/transcripts")
OUTPUT_DIR = Path("/Users/galthran2027/.openclaw/workspace/knowledge/cs106a-translated")

def extract_text_from_html(html_content):
    """从HTML提取纯文本"""
    # 移除HTML标签
    text = re.sub(r'<[^>]+>', '\n', html_content)
    # 解码HTML实体
    text = html.unescape(text)
    # 清理多余空白
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = text.strip()
    return text

def create_bilingual_template(lecture_num, english_text):
    """创建中英对照模板"""
    return f"""# CS106A Lecture {lecture_num} - 中英对照

---

## 英文原文

{english_text}

---

## 中文翻译

[待翻译]

---

*翻译进度: 0%*
"""

def main():
    # 创建输出目录
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    # 获取所有lecture文件
    html_files = sorted(TRANSCRIPTS_DIR.glob("ProgrammingMethodology-Lecture*.html"))
    
    print(f"找到 {len(html_files)} 个讲座文件")
    
    for html_file in html_files:
        # 提取lecture编号
        match = re.search(r'Lecture(\d+)', html_file.name)
        if not match:
            continue
        
        lecture_num = int(match.group(1))
        output_file = OUTPUT_DIR / f"Lecture{lecture_num:02d}-bilingual.md"
        
        # 如果文件已存在，跳过
        if output_file.exists():
            print(f"Lecture {lecture_num} 已存在，跳过")
            continue
        
        # 读取HTML
        with open(html_file, 'r', encoding='utf-8', errors='ignore') as f:
            html_content = f.read()
        
        # 提取文本
        english_text = extract_text_from_html(html_content)
        
        # 创建模板
        content = create_bilingual_template(lecture_num, english_text[:5000])  # 先保存前5000字符
        
        # 写入文件
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"Lecture {lecture_num}: 已创建模板 (字符数: {len(english_text)})")
    
    print(f"\n完成！所有模板已保存到: {OUTPUT_DIR}")
    print("下一步: 使用AI翻译中文部分")

if __name__ == "__main__":
    main()
