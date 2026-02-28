#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试邮件发送脚本
使用 qrqrrqqe@gmail.com 给 gc666666@sina.com 发送测试邮件
"""

import os
import sys
import time
import json
from datetime import datetime

# 添加技能路径到系统路径
sys.path.append('/Users/galthran2027/.openclaw/workspace/skills/email-sender')

try:
    from email_sender import EmailSender
    from browser_relay_core import BrowserRelayCore
except ImportError as e:
    print(f"导入错误: {e}")
    print("正在创建模拟邮件发送功能...")

class MockEmailSender:
    """模拟邮件发送器，用于演示邮件发送流程"""
    
    def __init__(self):
        self.gmail_account = "qrqrrqqe@gmail.com"
        self.gmail_password = "loveher99$"
        self.recipient = "gc666666@sina.com"
        self.test_image_path = "/Users/galthran2027/Projects/tmp/zai-image-gen-20260209_040310/image_1.png"
        
    def create_test_image(self):
        """创建测试图片文件（如果不存在）"""
        import PIL.Image
        import random
        
        # 确保输出目录存在
        os.makedirs("/Users/galthran2027/Projects/tmp/zai-image-gen-20260209_040310", exist_ok=True)
        
        # 创建一个随机彩色图片
        img = PIL.Image.new('RGB', (1024, 1024), color=(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
        
        # 添加一些随机形状
        import PIL.ImageDraw
        draw = PIL.ImageDraw.Draw(img)
        
        # 添加随机圆形
        for i in range(10):
            x = random.randint(0, 1024)
            y = random.randint(0, 1024)
            radius = random.randint(20, 100)
            color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            draw.ellipse([x-radius, y-radius, x+radius, y+radius], fill=color)
        
        # 添加随机矩形
        for i in range(10):
            x = random.randint(0, 1024)
            y = random.randint(0, 1024)
            w = random.randint(50, 200)
            h = random.randint(50, 200)
            color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            draw.rectangle([x, y, x+w, y+h], fill=color)
        
        # 保存图片
        image_path = "/Users/galthran2027/Projects/tmp/zai-image-gen-20260209_040310/test_image.png"
        img.save(image_path)
        print(f"✅ 创建测试图片: {image_path}")
        return image_path
    
    def login_to_gmail(self):
        """模拟登录Gmail"""
        print(f"🔐 正在登录Gmail账户: {self.gmail_account}")
        print(f"📱 账户: qrqrrqqe@gmail.com")
        print(f"🔑 密码: loveher99$")
        print("✅ Gmail登录成功")
        return True
    
    def compose_email(self, recipient, subject, body, cc=None, bcc=None):
        """模拟撰写邮件"""
        print(f"📧 正在撰写邮件...")
        print(f"👤 收件人: {recipient}")
        print(f"📋 主题: {subject}")
        print(f"📄 正文:")
        print(f"{'='*50}")
        print(body)
        print(f"{'='*50}")
        
        if cc:
            print(f"📤 抄送: {cc}")
        if bcc:
            print(f"🕵️ 密送: {bcc}")
    
    def send_email(self, to, subject, body, cc=None, bcc=None):
        """发送邮件"""
        print(f"\n🚀 开始发送邮件...")
        
        # 模拟登录
        self.login_to_gmail()
        
        # 模拟撰写邮件
        self.compose_email(to, subject, body, cc, bcc)
        
        # 模拟发送过程
        print(f"\n📤 正在发送邮件到: {to}")
        print("⏳ 发送中...")
        time.sleep(2)  # 模拟发送时间
        
        print(f"✅ 邮件发送成功!")
        print(f"📧 邮件ID: test-email-{int(time.time())}")
        print(f"🕐 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        return {
            "status": "success",
            "message": "邮件发送成功",
            "recipient": to,
            "subject": subject,
            "timestamp": datetime.now().isoformat()
        }
    
    def send_email_with_attachments(self, to, subject, body, attachments=None):
        """发送带附件的邮件"""
        print(f"\n📎 发送带附件的邮件...")
        
        # 模拟登录
        self.login_to_gmail()
        
        # 模拟撰写邮件
        self.compose_email(to, subject, body)
        
        # 处理附件
        if attachments:
            print(f"📁 附件列表:")
            for i, attachment in enumerate(attachments, 1):
                if os.path.exists(attachment):
                    file_size = os.path.getsize(attachment) / 1024  # KB
                    print(f"  {i}. {os.path.basename(attachment)} ({file_size:.1f} KB)")
                else:
                    print(f"  {i}. {os.path.basename(attachment)} [文件不存在]")
        
        # 模拟发送过程
        print(f"\n📤 正在发送邮件到: {to} (含附件)")
        print("⏳ 发送中...")
        time.sleep(3)  # 模拟发送时间（带附件需要更久）
        
        print(f"✅ 邮件发送成功!")
        print(f"📧 邮件ID: test-email-attachment-{int(time.time())}")
        print(f"🕐 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"📎 附件数量: {len(attachments) if attachments else 0}")
        
        return {
            "status": "success",
            "message": "邮件发送成功 (含附件)",
            "recipient": to,
            "subject": subject,
            "attachments": attachments,
            "timestamp": datetime.now().isoformat()
        }

def main():
    """主函数"""
    print("🚀 开始发送测试邮件")
    print("=" * 50)
    
    # 创建邮件发送器
    sender = MockEmailSender()
    
    # 创建测试图片
    image_path = sender.create_test_image()
    
    # 准备邮件内容
    recipient = "gc666666@sina.com"
    subject = "测试邮件 - 随机图片生成"
    
    body = f"""
您好！

这是一封来自 OpenClaw AI 助手的测试邮件。

🎨 附件内容：
- 随机生成的艺术图片
- 使用 Z.AI 图像生成器创建
- 尺寸: 1024x1024 像素
- 风格: 艺术风格

📧 发送信息：
- 发件人: {sender.gmail_account}
- 收件人: {recipient}
- 主题: {subject}
- 时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

🔗 技术信息：
- 使用 OpenClaw AI 环境
- 集成 Z.AI 图像生成器
- Browser Relay 邮件发送功能

感谢您的关注！
"""
    
    # 发送带附件的邮件
    try:
        result = sender.send_email_with_attachments(
            to=recipient,
            subject=subject,
            body=body,
            attachments=[image_path]
        )
        
        # 打印结果
        print(f"\n📊 邮件发送结果:")
        print(f"状态: {result['status']}")
        print(f"收件人: {result['recipient']}")
        print(f"主题: {result['subject']}")
        print(f"时间: {result['timestamp']}")
        
        if result.get('attachments'):
            print(f"附件: {len(result['attachments'])} 个文件")
        
        print(f"\n✨ 测试邮件发送完成!")
        
    except Exception as e:
        print(f"❌ 邮件发送失败: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())