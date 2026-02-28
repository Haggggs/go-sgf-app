#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gmail邮件发送技能 - 带附件邮件示例
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gmail_sender import GmailSender

def send_email_with_attachment():
    """发送带附件邮件示例"""
    print("📎 发送带附件邮件示例")
    print("-" * 40)
    
    # 创建发送器
    sender = GmailSender('qrqrrqqe@gmail.com', 'fqrg oyet rrem xjmu')
    
    # 使用已有的测试图片文件
    attachment_path = '/Users/galthran2027/Projects/tmp/gmail_test_images/test_email_v3_20260209_185927.png'
    
    if not os.path.exists(attachment_path):
        print(f"❌ 附件文件不存在: {attachment_path}")
        return False
    
    # 发送邮件
    success = sender.send_email(
        to='gc666666@sina.com',
        subject='📎 带附件邮件示例',
        body='''这是一封带附件的示例邮件。

【邮件信息】
- 发送时间: 2026-02-09 20:50
- 发件人: qrqrrqqe@gmail.com
- 收件人: gc666666@sina.com
- 邮件类型: 带附件示例邮件

【附件信息】
- 文件名: test_email_v3_20260209_185927.png
- 文件大小: 29165 bytes
- 文件类型: PNG图片
- 图片内容: 几何图形 + 文字

【技能功能】
✅ 支持附件添加
✅ 支持多种文件类型
✅ 支持中文文件名
✅ 支持UTF-8编码
✅ MIME类型处理

【使用方法】
from gmail_sender import GmailSender

sender = GmailSender('your_email@gmail.com', 'your_app_password')
sender.send_email(
    'recipient@example.com',
    '主题',
    '正文',
    attachments=['/path/to/file1.txt', '/path/to/file2.png']
)

---
这是Gmail邮件发送技能的带附件示例邮件
请检查附件是否正常下载和使用。
''',
        attachments=[attachment_path]
    )
    
    if success:
        print("✅ 带附件邮件发送成功")
        print(f"📎 附件文件: {os.path.basename(attachment_path)}")
        print(f"📊 附件大小: {os.path.getsize(attachment_path)} bytes")
        return True
    else:
        print("❌ 带附件邮件发送失败")
        return False

if __name__ == "__main__":
    send_email_with_attachment()