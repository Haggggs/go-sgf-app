#!/usr/bin/env python3
"""
每日任务报告生成器
自动读取知识库目录，生成格式化的任务报告
"""

import os
from datetime import datetime

def generate_daily_report(date_str=None):
    if date_str is None:
        date_str = datetime.now().strftime("%Y-%m-%d")
    
    knowledge_dir = "/Users/galthran2027/.openclaw/workspace/knowledge"
    today_dir = os.path.join(knowledge_dir, date_str)
    
    if not os.path.exists(today_dir):
        return f"📁 {date_str} 无任务记录"
    
    # 读取所有md文件
    files = [f for f in os.listdir(today_dir) if f.endswith('.md')]
    
    if not files:
        return f"📁 {date_str} 无任务记录"
    
    report = f"# 📋 {date_str} 任务报告\n\n"
    report += f"共完成 {len(files)} 项任务\n\n"
    report += "---"
    
    for f in sorted(files):
        filepath = os.path.join(today_dir, f)
        report += f"\n\n## 📄 {f.replace('.md', '')}\n"
        
        with open(filepath, 'r') as fp:
            content = fp.read()
            # 提取任务概要
            lines = content.split('\n')
            in_task = False
            for line in lines:
                if line.startswith('##'):
                    in_task = True
                if in_task and line.strip():
                    report += line + "\n"
                    if len(line) < 100 and ('状态' in line or '✅' in line or '###' in line):
                        report += "\n"
    
    return report

if __name__ == "__main__":
    # 默认今天，也可以指定日期
    print(generate_daily_report("2026-03-07"))
