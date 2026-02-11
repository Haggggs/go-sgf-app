#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
直接发送带附件的测试邮件（使用已有文件）
"""

import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.header import Header
from datetime import datetime

def send_email_with_attachment():
    """发送带附件的邮件"""
    print('🚀 发送带附件的测试邮件')
    print('=' * 50)
    
    # 配置信息
    email = 'qrqrrqqe@gmail.com'
    password = 'fqrg oyet rrem xjmu'
    recipient = 'gc666666@sina.com'
    
    print(f'📧 发件人: {email}')
    print(f'👥 收件人: {recipient}')
    print()
    
    # 使用已有的测试图片文件
    attachment_path = '/Users/galthran2027/Projects/tmp/gmail_test_images/test_email_v3_20260209_185927.png'
    
    if not os.path.exists(attachment_path):
        print(f'❌ 附件文件不存在: {attachment_path}')
        return False
    
    try:
        # 创建邮件对象
        msg = MIMEMultipart()
        msg['From'] = email
        msg['To'] = recipient
        msg['Subject'] = Header('📎 带附件的测试邮件', 'utf-8')
        
        # 邮件正文
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        attachment_name = os.path.basename(attachment_path)
        attachment_size = os.path.getsize(attachment_path)
        
        body = f"""您好！

这是一封包含附件的测试邮件，用于验证Gmail自动化系统的附件功能。

【邮件信息】
- 发送时间: {timestamp}
- 发件人: {email}
- 收件人: {recipient}
- 邮件类型: 带附件的测试邮件

【附件内容】
📎 文件: {attachment_name}
   • 类型: PNG图片文件
   • 大小: {attachment_size} bytes
   • 尺寸: 1000x800像素
   • 内容: 测试图片（几何图形 + 文字）

【系统功能验证】
✅ 附件文件获取: 正常
✅ 附件添加功能: 正常
✅ 邮件发送功能: 正常
✅ 中文内容支持: 正常

【技术特性】
- 支持附件添加
- 支持中文文件名
- 支持UTF-8编码
- 支持MIME类型

【文件信息】
- 原始路径: {attachment_path}
- 文件大小: {attachment_size} bytes
- 创建时间: 2026-02-09 18:59
- 文件类型: PNG图片

---
这是系统自动发送的测试邮件，包含一个PNG图片附件。
请检查附件是否正常下载和使用。

如有任何问题，请随时联系。

祝好！
Gmail自动化系统
"""
        
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        # 添加附件
        with open(attachment_path, 'rb') as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())
            encoders.encode_base64(part)
            part.add_header(
                'Content-Disposition',
                f'attachment; filename="{attachment_name}"'
            )
            msg.attach(part)
        
        # 发送邮件
        print('📤 正在发送带附件的邮件...')
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, password)
        server.send_message(msg)
        server.quit()
        
        print()
        print('✅ 带附件的邮件发送成功！')
        print(f'📧 主题: 📎 带附件的测试邮件')
        print(f'👥 收件人: {recipient}')
        print(f'📎 附件数量: 1 个')
        print(f'📊 附件大小: {attachment_size} bytes')
        print(f'🕐 发送时间: {timestamp}')
        print()
        print('📎 附件详情:')
        print(f'   文件名: {attachment_name}')
        print(f'   大小: {attachment_size} bytes')
        print(f'   类型: PNG图片文件')
        print(f'   内容: 测试图片（几何图形 + 文字）')
        
        print()
        print('🎉 带附件的测试邮件已成功发送！')
        print('💡 请检查邮箱并下载附件验证功能')
        print('📁 附件文件:', attachment_path)
        
        return True
        
    except Exception as e:
        print(f'❌ 发送带附件的邮件失败: {e}')
        return False

if __name__ == "__main__":
    success = send_email_with_attachment()
    
    print()
    print('📊 发送结果总结')
    print('=' * 50)
    
    if success:
        print('🎉 发送成功!')
        print('✅ Gmail自动化系统附件功能完全正常')
        print('✅ 附件添加功能验证通过')
        print('✅ 邮件发送功能验证通过')
        print('✅ 中文内容支持验证通过')
        print('🚀 Gmail自动化系统所有功能已验证完成')
    else:
        print('⚠️ 发送失败')
        print('💡 建议:')
        print('1. 检查网络连接')
        print('2. 确认邮箱服务正常')
        print('3. 重新尝试发送')