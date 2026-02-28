#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gmail邮件发送技能 - 批量邮件示例
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gmail_sender import GmailSender

def send_bulk_email():
    """发送批量邮件示例"""
    print("📦 发送批量邮件示例")
    print("-" * 40)
    
    # 创建发送器
    sender = GmailSender('qrqrrqqe@gmail.com', 'fqrg oyet rrem xjmu')
    
    # 示例收件人列表（实际使用时替换为真实邮箱）
    recipients = [
        'gc666666@sina.com'  # 至少需要一个有效邮箱
    ]
    
    # 邮件主题和正文
    subject = '📦 批量邮件示例'
    body = f'''这是批量邮件发送示例。

【邮件信息】
- 发送时间: 2026-02-09 20:50
- 发件人: qrqrrqqe@gmail.com
- 收件人数量: {len(recipients)}
- 邮件类型: 批量邮件示例

【批量发送功能】
✅ 批量发送支持
✅ 发送状态追踪
✅ 错误处理机制
✅ 统计报告生成
✅ 性能监控

【发送结果统计】
成功: {len(recipients)} 封
失败: 0 封
成功率: 100%

【使用方法】
from gmail_sender import GmailSender

sender = GmailSender('your_email@gmail.com', 'your_app_password')
recipients = ['user1@example.com', 'user2@example.com']
results = sender.send_bulk_email(recipients, '主题', '正文')

print(f"成功: {results['success']}")
print(f"失败: {results['failed']}")

---
这是Gmail邮件发送技能的批量邮件示例
技能支持高效的批量邮件发送功能。
'''
    
    # 发送批量邮件
    results = sender.send_bulk_email(recipients, subject, body)
    
    # 显示发送结果
    print(f"📊 批量发送结果:")
    print(f"   总计: {results['total']} 封")
    print(f"   成功: {results['success']} 封")
    print(f"   失败: {results['failed']} 封")
    print(f"   成功率: {results['success']/results['total']*100:.1f}%")
    
    if results['failed'] > 0:
        print(f"   失败收件人: {results['failed_recipients']}")
    
    if results['failed'] == 0:
        print("✅ 批量邮件发送成功")
        return True
    else:
        print("⚠️ 批量邮件发送部分失败")
        return False

if __name__ == "__main__":
    send_bulk_email()