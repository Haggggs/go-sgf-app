#!/usr/bin/env python3
"""
使用正确的配置发送真实邮件测试
"""

import smtplib
import json
import getpass
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr

def send_test_email():
    """发送测试邮件"""
    print("📧 真实邮件发送测试")
    print("=" * 50)
    print("目标邮箱: gc666666@sina.com")
    print("=" * 50)
    
    # 配置SMTP设置
    smtp_config = {
        "smtp_server": "smtp.sina.com",
        "smtp_port": 587,
        "username": "gc666666@sina.com",
        "use_tls": True
    }
    
    # 邮件内容
    subject = f"Browser Relay真实测试邮件 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    body = f"""
您好！

这是一封通过SMTP协议发送的真实测试邮件。

邮件信息：
- 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 发送工具: Python SMTP + Browser Relay
- 测试目的: 验证真实邮件发送功能

如果收到这封邮件，说明邮件发送功能工作正常。

此邮件为测试邮件，请勿回复。

祝好！
Browser Relay测试发送器
        """
    
    try:
        # 创建邮件对象
        msg = MIMEMultipart()
        msg['From'] = formataddr(('Browser Relay测试', smtp_config['username']))
        msg['To'] = 'gc666666@sina.com'
        msg['Subject'] = subject
        
        # 添加邮件正文
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        # 获取密码
        password = getpass.getpass("请输入 gc666666@sina.com 的邮箱密码: ")
        
        # 连接SMTP服务器
        print(f"🔄 连接SMTP服务器 {smtp_config['smtp_server']}:{smtp_config['smtp_port']}...")
        
        server = smtplib.SMTP(smtp_config['smtp_server'], smtp_config['smtp_port'])
        
        if smtp_config['use_tls']:
            print(f"🔒 启用TLS加密...")
            server.starttls()
        
        print(f"🔑 登录SMTP服务器...")
        server.login(smtp_config['username'], password)
        
        print(f"📤 发送邮件...")
        server.send_message(msg)
        server.quit()
        
        print(f"✅ 邮件发送成功!")
        print(f"📊 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"📧 收件人: gc666666@sina.com")
        print(f"📝 主题: {subject}")
        
        return True
        
    except Exception as e:
        print(f"❌ 邮件发送失败: {e}")
        return False

if __name__ == "__main__":
    success = send_test_email()
    if success:
        print("\n🎉 测试邮件发送成功！")
        print("请检查邮箱 gc666666@sina.com 是否收到邮件。")
    else:
        print("\n❌ 测试邮件发送失败！")
        print("可能的原因：")
        print("1. 邮箱密码错误")
        print("2. SMTP服务器连接失败")
        print("3. 网络连接问题")
        print("4. 邮箱账户配置问题")