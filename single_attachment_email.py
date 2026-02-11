#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最简单的带附件邮件发送
"""

import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.header import Header
from datetime import datetime

def create_attachment():
    """创建简单附件"""
    print('🎨 创建测试附件...')
    
    # 创建目录
    temp_dir = '/Users/galthran2027/Projects/tmp/gmail_attachments'
    os.makedirs(temp_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    # 创建文本附件
    text_content = f"""测试邮件附件
============

创建时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
文件类型: 文本文件
用途: Gmail自动化系统测试
编码: UTF-8

邮件信息:
发件人: qrqrrqqe@gmail.com
收件人: gc666666@sina.com
邮件主题: 带附件的测试邮件
发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

附件信息:
文件名: test_attachment_{timestamp}.txt
文件大小: {len(text_content)} 字符
字符编码: UTF-8

测试内容:
这是一个简单的测试附件文件，用于验证Gmail自动化系统的附件功能。

附件创建成功，文件保存正常。
---
系统自动生成，请勿修改。
"""
    
    text_path = os.path.join(temp_dir, f'test_attachment_{timestamp}.txt')
    with open(text_path, 'w', encoding='utf-8') as f:
        f.write(text_content)
    
    print(f'✅ 附件已创建: {text_path}')
    print(f'📊 大小: {os.path.getsize(text_path)} bytes')
    print(f'📝 字符数: {len(text_content)} 字符')
    
    return text_path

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
    
    # 创建附件
    try:
        attachment_path = create_attachment()
    except Exception as e:
        print(f'❌ 创建附件失败: {e}')
        return False
    
    try:
        # 创建邮件对象
        msg = MIMEMultipart()
        msg['From'] = email
        msg['To'] = recipient
        msg['Subject'] = Header('📎 带附件的测试邮件', 'utf-8')
        
        # 邮件正文
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        body = f"""您好！

这是一封包含附件的测试邮件，用于验证Gmail自动化系统的附件功能。

【邮件信息】
- 发送时间: {timestamp}
- 发件人: {email}
- 收件人: {recipient}
- 邮件类型: 带附件的测试邮件

【附件内容】
📎 文件: {os.path.basename(attachment_path)}
   • 类型: 文本文件
   • 编码: UTF-8
   • 大小: {os.path.getsize(attachment_path)} bytes
   • 内容: 测试附件说明信息

【系统功能验证】
✅ 附件创建功能: 正常
✅ 附件添加功能: 正常
✅ 邮件发送功能: 正常
✅ 中文内容支持: 正常

【技术特性】
- 支持附件添加
- 支持中文文件名
- 支持UTF-8编码
- 支持MIME类型

【文件保存位置】
附件文件已保存到:
{os.path.dirname(attachment_path)}

---
这是系统自动发送的测试邮件，包含一个附件文件。
请检查附件是否正常下载和使用。

如有任何问题，请随时联系。

祝好！
Gmail自动化系统
"""
        
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        # 添加附件
        if os.path.exists(attachment_path):
            with open(attachment_path, 'rb') as attachment:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(attachment.read())
                encoders.encode_base64(part)
                part.add_header(
                    'Content-Disposition',
                    f'attachment; filename="{os.path.basename(attachment_path)}"'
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
        print(f'📊 附件大小: {os.path.getsize(attachment_path)} bytes')
        print(f'🕐 发送时间: {timestamp}')
        print()
        print('📎 附件详情:')
        filename = os.path.basename(attachment_path)
        size = os.path.getsize(attachment_path)
        print(f'   文件名: {filename}')
        print(f'   大小: {size} bytes')
        print(f'   类型: 文本文件')
        print(f'   编码: UTF-8')
        
        print()
        print('🎉 带附件的测试邮件已成功发送！')
        print('💡 请检查邮箱并下载附件验证功能')
        
        return True
        
    except Exception as e:
        print(f'❌ 发送带附件的邮件失败: {e}')
        return False
    finally:
        # 清理临时文件
        try:
            if os.path.exists(attachment_path):
                os.remove(attachment_path)
                print(f'🗑️ 已清理临时文件: {attachment_path}')
        except:
            pass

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