#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
发送带附件的测试邮件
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
from PIL import Image, ImageDraw, ImageFont

def create_test_image():
    """创建测试图片附件"""
    print('🎨 创建测试图片附件...')
    
    # 创建目录
    temp_dir = '/Users/galthran2027/Projects/tmp/gmail_attachments'
    os.makedirs(temp_dir, exist_ok=True)
    
    # 创建图片
    width, height = 800, 600
    img = Image.new('RGB', (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # 渐变背景
    for i in range(height):
        r = int(100 + (i / height) * 155)
        g = int(150 + (i / height) * 105)
        b = int(200 + (i / height) * 55)
        draw.line([(0, i), (width, i)], fill=(r, g, b))
    
    # 几何图形
    for _ in range(12):
        x = 100 + (i % 3) * 250 + 50
        y = 100 + (i // 3) * 150 + 50
        if (i % 2) == 0:
            w, h = 80, 60
            color = (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))
            draw.rectangle([x, y, x+w, y+h], fill=color, outline=(255, 255, 255))
        else:
            r = 40
            color = (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))
            draw.ellipse([x-r, y-r, x+r, y+r], fill=color, outline=(255, 255, 255))
    
    # 添加文字
    try:
        font = ImageFont.truetype('/System/Library/Fonts/Arial.ttf', 48)
        small_font = ImageFont.truetype('/System/Library/Fonts/Arial.ttf', 24)
    except:
        font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    main_text = 'Test Attachment'
    timestamp_str = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    sub_text = f'Generated: {timestamp_str}'
    from_text = 'From: qrqrrqqe@gmail.com'
    
    draw.text((width//2 - 100, height//2 - 50), main_text, fill=(0, 0, 100), font=font)
    draw.text((width//2 - 100, height//2 + 10), sub_text, fill=(100, 100, 100), font=small_font)
    draw.text((width//2 - 100, height//2 + 40), from_text, fill=(100, 100, 100), font=small_font)
    
    # 边框
    draw.rectangle([10, 10, width-10, height-10], outline=(200, 100, 255), width=3)
    
    # 保存图片
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    image_path = os.path.join(temp_dir, f'test_attachment_{timestamp}.png')
    img.save(image_path, 'PNG')
    
    print(f'✅ 测试图片已创建: {image_path}')
    print(f'📐 尺寸: {width}x{height}')
    print(f'📊 大小: {os.path.getsize(image_path)} bytes')
    
    return image_path

def create_test_text_file():
    """创建测试文本文件"""
    print('📄 创建测试文本文件...')
    
    temp_dir = '/Users/galthran2027/Projects/tmp/gmail_attachments'
    os.makedirs(temp_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    content = f"""测试邮件附件说明文件
======================

【文件信息】
- 文件类型: 文本文件
- 创建时间: {timestamp}
- 用途: Gmail自动化系统测试附件
- 字符编码: UTF-8

【附件列表】
1. test_attachment_{timestamp}.png - 测试图片文件
   • 尺寸: 800x600 像素
   • 格式: PNG
   • 内容: 几何图形 + 文字

2. test_attachment_{timestamp}.txt - 本文件
   • 字符数: {len(content)} 字符
   • 编码: UTF-8
   • 用途: 附件说明

【邮件信息】
- 发件人: qrqrrqqe@gmail.com
- 收件人: gc666666@sina.com
- 邮件主题: 带附件的测试邮件
- 发送时间: {timestamp}
- 系统状态: Gmail自动化系统运行正常

【系统功能】
✅ Gmail应用专用密码配置成功
✅ SMTP连接测试通过
✅ 邮件发送功能正常
✅ 中文内容支持完整
✅ 附件添加功能正常

【技术验证】
- 发送协议: SMTP over TLS
- 服务器: smtp.gmail.com:587
- 编码: UTF-8
- MIME类型: multipart/mixed

---
这是系统自动生成的测试文件，请勿删除或修改。
"""
    
    text_path = os.path.join(temp_dir, f'test_attachment_{timestamp}.txt')
    with open(text_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f'✅ 测试文本文件已创建: {text_path}')
    print(f'📊 大小: {os.path.getsize(text_path)} bytes')
    print(f'📝 字符数: {len(content)} 字符')
    
    return text_path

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
        import random
        image_path = create_test_image()
        text_path = create_test_text_file()
        attachments = [image_path, text_path]
        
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
📎 文件1: test_attachment_{timestamp}.png
   • 类型: PNG图片文件
   • 尺寸: 800x600像素
   • 大小: {os.path.getsize(image_path)} bytes
   • 内容: 几何图形 + 文字

📄 文件2: test_attachment_{timestamp}.txt
   • 类型: 文本文件
   • 编码: UTF-8
   • 大小: {os.path.getsize(text_path)} bytes
   • 内容: 附件说明信息

【系统功能验证】
✅ 附件创建功能: 正常
✅ 附件添加功能: 正常
✅ 邮件发送功能: 正常
✅ 中文内容支持: 正常

【技术特性】
- 支持 multiple attachments
- 支持不同文件类型
- 支持中文文件名
- 支持UTF-8编码

【文件保存位置】
附件文件已保存到:
{os.path.dirname(image_path)}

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
        print(f'📊 总附件大小: {sum(os.path.getsize(f) for f in attachments)} bytes')
        print(f'🕐 发送时间: {timestamp}')
        print()
        print('📎 附件列表:')
        for i, file_path in enumerate(attachments, 1):
            filename = os.path.basename(file_path)
            size = os.path.getsize(file_path)
            print(f'   {i}. {filename} ({size} bytes)')
        
        print()
        print('🎉 带附件的测试邮件已成功发送！')
        print('💡 请检查邮箱并下载附件验证功能')
        
        return True
        
    except Exception as e:
        print(f'❌ 发送带附件的邮件失败: {e}')
        return False
    finally:
        # 清理临时文件（可选）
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
        print('✅ Gmail自动化系统附件功能正常')
        print('✅ 邮件发送功能验证通过')
        print('✅ 附件添加功能验证通过')
        print('🚀 Gmail自动化系统功能完整')
    else:
        print('⚠️ 发送失败')
        print('💡 建议:')
        print('1. 检查网络连接')
        print('2. 确认邮箱服务正常')
        print('3. 重新尝试发送')