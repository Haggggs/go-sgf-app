#!/usr/bin/env python3
"""
真实邮件发送测试 - 使用SMTP协议发送实际邮件
"""

import smtplib
import json
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr

class RealEmailSender:
    """真实的邮件发送器"""
    
    def __init__(self):
        self.config_path = "/Users/galthran2027/.openclaw/workspace/skills/email-sender/config/email_settings.json"
        self.load_config()
    
    def load_config(self):
        """加载配置"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
        except:
            self.config = {
                "smtp_server": "smtp.sina.com",
                "smtp_port": 587,
                "username": "gc666666@sina.com",
                "password": "",  # 需要密码
                "use_tls": True
            }
    
    def send_test_email(self, to_email="gc666666@sina.com"):
        """发送测试邮件"""
        print(f"📧 发送测试邮件到: {to_email}")
        print("=" * 50)
        
        # 邮件内容
        subject = f"Browser Relay真实测试邮件 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        body = f"""
您好！

这是一封通过SMTP协议发送的真实测试邮件。

邮件信息：
- 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 发送工具: Python SMTP
- 测试目的: 验证真实邮件发送功能

如果收到这封邮件，说明邮件发送功能工作正常。

此邮件为测试邮件，请勿回复。

祝好！
测试发送器
        """
        
        try:
            # 创建邮件对象
            msg = MIMEMultipart()
            msg['From'] = formataddr(('测试发送器', 'gc666666@sina.com'))
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # 添加邮件正文
            msg.attach(MIMEText(body, 'plain', 'utf-8'))
            
            # 连接SMTP服务器并发送邮件
            print(f"🔄 连接SMTP服务器...")
            server = smtplib.SMTP(self.config['smtp_server'], self.config['smtp_port'])
            
            if self.config['use_tls']:
                print(f"🔒 启用TLS加密...")
                server.starttls()
            
            # 注意：这里需要实际的密码
            # 在生产环境中，应该使用更安全的方式存储密码
            password = input("请输入邮箱密码: ")
            
            print(f"🔑 登录SMTP服务器...")
            server.login(self.config['username'], password)
            
            print(f"📤 发送邮件...")
            server.send_message(msg)
            server.quit()
            
            print(f"✅ 邮件发送成功!")
            print(f"📊 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            return True
            
        except Exception as e:
            print(f"❌ 邮件发送失败: {e}")
            return False

def main():
    """主函数"""
    print("📧 真实邮件发送测试")
    print("=" * 80)
    print("使用SMTP协议发送真实邮件到gc666666@sina.com")
    print("=" * 80)
    
    sender = RealEmailSender()
    
    # 发送测试邮件
    success = sender.send_test_email("gc666666@sina.com")
    
    if success:
        print("\n🎉 测试邮件发送成功！")
        print("请检查邮箱 gc666666@sina.com 是否收到邮件。")
    else:
        print("\n❌ 测试邮件发送失败！")
        print("请检查邮箱配置和网络连接。")
    
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())