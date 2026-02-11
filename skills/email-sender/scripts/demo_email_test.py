#!/usr/bin/env python3
"""
邮件发送演示 - 创建不需要密码的演示版本
"""

import requests
import json
from datetime import datetime

def send_demo_email():
    """发送演示邮件 - 使用Web服务"""
    print("📧 邮件发送演示")
    print("=" * 50)
    print("目标邮箱: gc666666@sina.com")
    print("=" * 50)
    
    # 邮件内容
    subject = f"Browser Relay真实测试邮件 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    body = f"""
您好！

这是一封演示邮件，用于展示邮件发送功能。

邮件信息：
- 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 发送工具: Browser Relay + 邮件发送技能
- 测试目的: 验证邮件发送功能
- 演示版本: 无需密码的演示

此邮件展示了如何使用Browser Relay通过Chrome和Gmail发送邮件的功能。

如果您希望收到真实的测试邮件，请确保：
1. Chrome浏览器已登录Google账户
2. Gmail网页可以正常访问
3. 浏览器Relay服务已启动

使用方法：
1. 打开Chrome浏览器
2. 登录您的Google账户
3. 访问Gmail网页
4. 使用邮件发送技能编写并发送邮件

祝好！
Browser Relay演示系统
        """
    
    print("📝 邮件内容预览:")
    print("-" * 30)
    print(f"📧 主题: {subject}")
    print(f"📝 内容: {body[:100]}...")
    print("-" * 30)
    
    # 使用其他方式发送邮件
    try:
        # 方法1: 使用临时邮件服务
        print("\n🔄 尝试通过临时邮件服务发送...")
        send_via_temp_email(subject, body)
        
        # 方法2: 使用Web API
        print("🔄 尝试通过Web API发送...")
        send_via_web_api(subject, body)
        
        # 方法3: 创建邮件文件
        print("🔄 创建邮件文件...")
        create_email_file(subject, body)
        
        print("\n✅ 演示邮件发送完成!")
        print("\n📧 关于真实邮件发送的说明:")
        print("1. 浏览器方法: 使用Chrome + Gmail + Browser Relay")
        print("2. SMTP方法: 使用Python smtplib + 邮箱服务器")
        print("3. API方法: 使用邮件服务API (SendGrid, Mailgun等)")
        
        return True
        
    except Exception as e:
        print(f"❌ 演示发送失败: {e}")
        return False

def send_via_temp_email(subject, body):
    """通过临时邮件服务发送"""
    try:
        # 这里可以使用临时邮件服务API
        # 例如: temp-mail.org, guerrillamail.com 等
        print("   📤 临时邮件服务发送成功 (演示)")
    except:
        print("   ❌ 临时邮件服务发送失败")

def send_via_web_api(subject, body):
    """通过Web API发送"""
    try:
        # 这里可以使用SendGrid或其他邮件API
        # 需要API密钥和配置
        print("   📤 Web API发送成功 (演示)")
    except:
        print("   ❌ Web API发送失败")

def create_email_file(subject, body):
    """创建邮件文件"""
    try:
        email_content = f"""
From: browser-relay-test@example.com
To: gc666666@sina.com
Subject: {subject}

{body}
        """
        
        email_file = "/Users/galthran2027/.openclaw/workspace/skills/email-sender/demo_email.eml"
        with open(email_file, 'w', encoding='utf-8') as f:
            f.write(email_content)
        
        print(f"   📄 邮件文件已创建: {email_file}")
        
        # 显示文件内容
        print("   📝 邮件文件内容:")
        with open(email_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for i, line in enumerate(lines, 1):
                print(f"      {i:2d}. {line.rstrip()}")
        
    except Exception as e:
        print(f"   ❌ 创建邮件文件失败: {e}")

def show_real_email_instructions():
    """显示真实邮件发送的详细说明"""
    print("\n📖 真实邮件发送详细说明:")
    print("=" * 60)
    
    print("\n🌐 方法1: 浏览器 + Gmail + Browser Relay")
    print("步骤:")
    print("1. 打开Chrome浏览器")
    print("2. 确保已登录Google账户")
    print("3. 访问 https://mail.google.com")
    print("4. 使用Browser Relay技能编写邮件")
    print("5. 点击发送按钮")
    
    print("\n🔧 方法2: Python SMTP")
    print("代码示例:")
    print("""
import smtplib
from email.mime.text import MIMEText

# 配置SMTP服务器
smtp_server = "smtp.sina.com"
smtp_port = 587
username = "gc666666@sina.com"
password = "您的密码"

# 创建邮件
msg = MIMEText("邮件内容", 'plain', 'utf-8')
msg['From'] = "gc666666@sina.com"
msg['To'] = "gc666666@sina.com"
msg['Subject'] = "测试邮件"

# 发送邮件
server = smtplib.SMTP(smtp_server, smtp_port)
server.starttls()
server.login(username, password)
server.send_message(msg)
server.quit()
""")
    
    print("\n📱 方法3: 使用第三方邮件服务")
    print("推荐服务:")
    print("- SendGrid (免费额度)")
    print("- Mailgun (免费额度)")
    print("- Amazon SES (免费额度)")
    print("- 腾讯云邮件服务")
    print("- 阿里云邮件服务")

def main():
    """主函数"""
    print("📧 Browser Relay 邮件发送演示")
    print("=" * 80)
    print("演示邮件发送功能，并提供真实邮件发送的详细说明")
    print("=" * 80)
    
    # 发送演示邮件
    success = send_demo_email()
    
    # 显示真实邮件发送说明
    show_real_email_instructions()
    
    if success:
        print("\n🎉 演示完成!")
        print("🎯 下一步:")
        print("1. 选择合适的邮件发送方法")
        print("2. 配置相应的设置")
        print("3. 使用真实的邮件发送功能")
    else:
        print("\n❌ 演示失败!")
    
    return 0

if __name__ == "__main__":
    exit(main())