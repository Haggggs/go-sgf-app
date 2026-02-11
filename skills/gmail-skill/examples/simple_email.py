#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gmail邮件发送技能 - 简单邮件示例
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gmail_sender import GmailSender

def send_simple_email():
    """发送简单邮件示例"""
    print("📧 发送简单邮件示例")
    print("-" * 40)
    
    # 创建发送器
    sender = GmailSender('qrqrrqqe@gmail.com', 'fqrg oyet rrem xjmu')
    
    # 发送邮件
    success = sender.send_email(
        to='gc666666@sina.com',
        subject='🎉 简单邮件示例',
        body='''这是一封简单的示例邮件。

【邮件内容】
- 发送时间: 2026-02-09 20:50
- 发件人: qrqrrqqe@gmail.com
- 收件人: gc666666@sina.com
- 邮件类型: 简单邮件示例

【技能功能】
✅ 支持文本邮件发送
✅ 支持中文内容
✅ 支持UTF-8编码
✅ 完善的错误处理
✅ 详细的日志记录

【使用方法】
from gmail_sender import GmailSender

sender = GmailSender('your_email@gmail.com', 'your_app_password')
sender.send_email('recipient@example.com', '主题', '正文')

---
这是Gmail邮件发送技能的简单示例邮件
'''
    )
    
    if success:
        print("✅ 邮件发送成功")
        return True
    else:
        print("❌ 邮件发送失败")
        return False

if __name__ == "__main__":
    send_simple_email()