#!/usr/bin/env python3
"""
真实邮件发送脚本 - 使用正确的SMTP配置发送到gc666666@sina.com
"""

import smtplib
import getpass
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr

def send_real_test_email():
    """发送真实测试邮件到gc666666@sina.com"""
    print("📧 发送真实测试邮件")
    print("=" * 50)
    print("目标: gc666666@sina.com")
    print("方法: SMTP协议")
    print("=" * 50)
    
    # 邮件内容
    subject = f"Browser Relay真实测试 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    body = f"""
尊敬的用户您好！

这是一封通过SMTP协议发送的真实测试邮件。

🎯 测试信息：
- 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 发送工具: Python SMTP + Browser Relay技能
- 测试目的: 验证邮件发送功能的真实性
- 邮件类型: 测试验证邮件

✅ 如果您收到这封邮件，说明：
1. SMTP连接配置正确
2. 邮箱认证成功
3. 邮件发送功能正常工作
4. Browser Relay技能集成成功

🔧 技术说明：
- 使用标准SMTP协议
- 支持TLS加密
- 中文UTF-8编码
- 标准MIME格式

📧 后续服务：
我们可以为您提供更多邮件服务：
- 批量邮件发送
- 邮件模板系统
- 定时邮件发送
- 新闻摘要邮件
- 附件支持

⚠️ 重要提醒：
这是一封测试邮件，请勿回复。
如有技术问题，请联系技术支持。

祝好！
Browser Relay测试团队
        """
    
    try:
        # 配置新浪邮箱SMTP
        smtp_config = {
            'host': 'smtp.sina.com',
            'port': 587,
            'use_tls': True,
            'username': 'gc666666@sina.com'
        }
        
        print("📝 邮件内容:")
        print(f"主题: {subject}")
        print(f"收件人: gc666666@sina.com")
        print(f"长度: {len(body)} 字符")
        print("-" * 30)
        
        # 创建邮件对象
        msg = MIMEMultipart()
        msg['From'] = formataddr(('Browser Relay测试', smtp_config['username']))
        msg['To'] = 'gc666666@sina.com'
        msg['Subject'] = subject
        
        # 添加邮件正文
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        # 获取密码（隐藏输入）
        password = getpass.getpass(f"请输入 {smtp_config['username']} 的密码: ")
        
        # 连接SMTP服务器
        print(f"🔄 连接SMTP服务器 {smtp_config['host']}:{smtp_config['port']}...")
        
        with smtplib.SMTP(smtp_config['host'], smtp_config['port']) as server:
            # 启用TLS
            if smtp_config['use_tls']:
                print("🔒 启用TLS加密...")
                server.starttls()
            
            # 登录
            print("🔑 登录邮箱...")
            server.login(smtp_config['username'], password)
            
            # 发送邮件
            print("📤 发送邮件...")
            server.send_message(msg)
            
        print("✅ 邮件发送成功!")
        print(f"📊 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"📧 收件人: gc666666@sina.com")
        print(f"🎉 测试完成!")
        
        return True
        
    except smtplib.SMTPAuthenticationError:
        print("❌ 认证失败: 用户名或密码错误")
        return False
    except smtplib.SMTPConnectError:
        print("❌ 连接失败: 无法连接到SMTP服务器")
        return False
    except smtplib.SMTPServerDisconnected:
        print("❌ 连接断开: SMTP服务器连接意外断开")
        return False
    except smtplib.SMTPRecipientsRefused:
        print("❌ 收件人拒绝: 收件人地址无效")
        return False
    except smtplib.SMTPException as e:
        print(f"❌ SMTP错误: {e}")
        return False
    except Exception as e:
        print(f"❌ 发送失败: {e}")
        return False

def show_alternative_methods():
    """显示其他邮件发送方法"""
    print("\n📖 其他邮件发送方法:")
    print("=" * 60)
    
    print("\n🌐 方法1: 使用Gmail网页 + Browser Relay")
    print("步骤:")
    print("1. 打开Chrome浏览器")
    print("2. 登录Google账户")
    print("3. 访问 https://mail.google.com")
    print("4. 使用Browser Relay技能编写邮件")
    print("5. 点击发送")
    
    print("\n📧 方法2: 使用163邮箱")
    print("SMTP配置:")
    print("- 服务器: smtp.163.com")
    print("- 端口: 465 (SSL) 或 587 (TLS)")
    print("- 需要开启SMTP服务")
    
    print("\n🚀 方法3: 使用第三方邮件服务")
    print("推荐服务:")
    print("• SendGrid (免费100封/月)")
    print("• Mailgun (免费5000封/月)")
    print("• Amazon SES (免费62封/月)")
    print("• 腾讯云邮件服务")
    
    print("\n💡 方法4: 使用API密钥")
    print("示例代码:")
    print("""
import requests

# 使用SendGrid API
url = "https://api.sendgrid.com/v3/mail/send"
headers = {
    "Authorization": "Bearer YOUR_API_KEY",
    "Content-Type": "application/json"
}

data = {
    "personalizations": [
        {
            "to": [{"email": "gc666666@sina.com"}],
            "subject": "测试邮件"
        }
    ],
    "from": {"email": "your-email@example.com"},
    "content": [
        {"type": "text/plain", "value": "邮件内容"}
    ]
}

response = requests.post(url, headers=headers, json=data)
""")

def test_connection():
    """测试SMTP连接"""
    print("\n🔍 测试SMTP连接...")
    print("=" * 30)
    
    try:
        # 测试连接新浪邮箱SMTP服务器
        with smtplib.SMTP('smtp.sina.com', 587) as server:
            server.starttls()
            print("✅ TLS连接成功")
            print("✅ 服务器连接正常")
            return True
    except Exception as e:
        print(f"❌ 连接失败: {e}")
        return False

def main():
    """主函数"""
    print("🚀 真实邮件发送工具")
    print("=" * 80)
    print("目标: 向 gc666666@sina.com 发送真实邮件")
    print("=" * 80)
    
    # 测试连接
    if not test_connection():
        print("\n❌ SMTP连接测试失败，无法发送邮件")
        return 1
    
    # 发送邮件
    success = send_real_test_email()
    
    # 显示其他方法
    show_alternative_methods()
    
    if success:
        print(f"\n🎉 邮件发送成功!")
        print("📧 请检查 gc666666@sina.com 是否收到邮件。")
        print("⏱️ 通常需要1-5分钟到达邮箱。")
    else:
        print(f"\n❌ 邮件发送失败!")
        print("💡 请检查:")
        print("1. 邮箱密码是否正确")
        print("2. 是否开启了SMTP服务")
        print("3. 网络连接是否正常")
        print("4. 防火墙是否阻止连接")
    
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())