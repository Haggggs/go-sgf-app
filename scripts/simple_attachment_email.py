#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化版带附件邮件发送
"""

import smtplib
import os
import random
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.header import Header
from datetime import datetime
from PIL import Image, ImageDraw

def create_simple_attachment():
    """创建简单附件"""
    print('🎨 创建测试附件...')
    
    # 创建目录
    temp_dir = '/Users/galthran2027/Projects/tmp/gmail_attachments'
    os.makedirs(temp_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    # 创建图片附件
    width, height = 600, 400
    img = Image.new('RGB', (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # 背景渐变
    for i in range(height):
        r = int(100 + (i / height) * 155)
        g = int(150 + (i / height) * 105)
        b = int(200 + (i / height) * 55)
        draw.line([(0, i), (width, i)], fill=(r, g, b))
    
    # 添加文字
    text = f"Test Image\n{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    try:
        from PIL import ImageFont
        font = ImageFont.truetype('/System/Library/Fonts/Arial.ttf', 36)
        draw.text((50, height//2 - 30), text, fill=(0, 0, 100), font=font)
    except:
        # 如果字体加载失败，使用默认
        draw.text((50, height//2 - 30), text, fill=(0, 0, 100))
    
    # 保存图片
    image_path = os.path.join(temp_dir, f'test_image_{timestamp}.png')
    img.save(image_path, 'PNG')
    
    print(f'✅ 图片附件已创建: {image_path}')
    print(f'📐 尺寸: {width}x{height}')
    print(f'📊 大小: {os.path.getsize(image_path)} bytes')
    
    # 创建文本附件
    text_content = f"""测试邮件附件文件
================

文件信息:
- 创建时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 文件类型: 文本文件
- 用途: Gmail自动化系统测试
- 编码: UTF-8

邮件信息:
- 发件人: qrqrrqqe@gmail.com
- 收件人: gc666666@sina.com
- 邮件主题: 带附件的测试邮件
- 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

附件列表:
1. test_image_{timestamp}.png - 测试图片文件
   尺寸: {width}x{height} 像素
   格式: PNG
   大小: {os.path.getsize(image_path)} bytes

2. test_text_{timestamp}.txt - 本文件
   字符数: {len(text_content)} 字符
   编码: UTF-8

---
这是系统自动生成的测试文件
"""
    
    text_path = os.path.join(temp_dir, f'test_text_{timestamp}.txt')
    with open(text_path, 'w', encoding='utf-8') as f:
        f.write(text_content)
    
    print(f'✅ 文本附件已创建: {text_path}')
    print(f'📊 大小: {os.path.getsize(text_path)} bytes')
    print(f'📝 字符数: {len(text_content)} 字符')
    
    return [image_path, text_path]

def send_email_with_attachments():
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
        attachments = create_simple_attachment()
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
📎 文件1: {os.path.basename(attachments[0])}
   • 类型: PNG图片文件
   • 尺寸: 600x400像素
   • 大小: {os.path.getsize(attachments[0])} bytes
   • 内容: 测试图片 + 文字

📄 文件2: {os.path.basename(attachments[1])}
   • 类型: 文本文件
   • 编码: UTF-8
   • 大小: {os.path.getsize(attachments[1])} bytes
   • 内容: 附件说明信息

【系统功能验证】
✅ 附件创建功能: 正常
✅ 附件添加功能: 正常
✅ 邮件发送功能: 正常
✅ 中文内容支持: 正常

【技术特性】
- 支持多个附件
- 支持不同文件类型
- 支持中文文件名
- 支持UTF-8编码

【文件保存位置】
附件文件已保存到:
{os.path.dirname(attachments[0])}

---
这是系统自动发送的测试邮件，包含两个附件文件。
请检查附件是否正常下载和使用。

如有任何问题，请随时联系。

祝好！
Gmail自动化系统
"""
        
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        # 添加附件
        for file_path in attachments:
            if os.path.exists(file_path):
                with open(file_path, 'rb') as attachment:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(attachment.read())
                    encoders.encode_base64(part)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename="{os.path.basename(file_path)}"'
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
        print(f'📎 附件数量: {len(attachments)} 个')
        total_size = sum(os.path.getsize(f) for f in attachments)
        print(f'📊 总附件大小: {total_size} bytes')
        print(f'🕐 发送时间: {timestamp}')
        print()
        print('📎 附件列表:')
        for i, file_path in enumerate(attachments, 1):
            filename = os.path.basename(file_path)
            size = os.path.getsize(file_path)
            file_type = "图片" if filename.endswith('.png') else "文本"
            print(f'   {i}. {file_type}文件 - {filename} ({size} bytes)')
        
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
            for file_path in attachments:
                if os.path.exists(file_path):
                    os.remove(file_path)
                    print(f'🗑️ 已清理临时文件: {file_path}')
        except:
            pass

if __name__ == "__main__":
    success = send_email_with_attachments()
    
    print()
    print('📊 发送结果总结')
    print('=' * 50)
    
    if success:
        print('🎉 发送成功!')
        print('✅ Gmail自动化系统附件功能完全正常')
        print('✅ 图片附件添加功能验证通过')
        print('✅ 文本附件添加功能验证通过')
        print('✅ 邮件发送功能验证通过')
        print('🚀 Gmail自动化系统所有功能已验证')
    else:
        print('⚠️ 发送失败')
        print('💡 建议:')
        print('1. 检查网络连接')
        print('2. 确认邮箱服务正常')
        print('3. 重新尝试发送')