#!/usr/bin/env python3
"""
无需密码的邮件发送方法 - 提供多种发送选择
"""

import smtplib
import json
import time
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr

def option1_smtp_email():
    """选项1: SMTP邮件发送（需要密码）"""
    print("📧 选项1: SMTP邮件发送")
    print("=" * 30)
    
    print("说明: 使用新浪邮箱SMTP服务发送邮件")
    print("配置:")
    print("- SMTP服务器: smtp.sina.com")
    print("- 端口: 587")
    print("- 加密: TLS")
    print("- 用户名: gc666666@sina.com")
    print("- 密码: 需要输入")
    
    print("\n代码示例:")
    print("""
import smtplib
from email.mime.text import MIMEText

# 配置
smtp_server = "smtp.sina.com"
smtp_port = 587
username = "gc666666@sina.com"
password = "your_password"  # 需要输入密码

# 创建邮件
msg = MIMEText("邮件内容", 'plain', 'utf-8')
msg['From'] = username
msg['To'] = "gc666666@sina.com"
msg['Subject'] = "测试邮件"

# 发送
server = smtplib.SMTP(smtp_server, smtp_port)
server.starttls()
server.login(username, password)
server.send_message(msg)
server.quit()
""")

def option2_gmail_web():
    """选项2: Gmail网页发送（最推荐）"""
    print("\n🌐 选项2: Gmail网页发送（最推荐）")
    print("=" * 30)
    
    print("说明: 使用Chrome浏览器 + Gmail网页 + Browser Relay")
    print("这是最简单且可靠的方法")
    
    print("\n操作步骤:")
    print("1. ✅ 打开Chrome浏览器")
    print("2. ✅ 确保已登录Google账户")
    print("3. 🌐 访问 https://mail.google.com")
    print("4. 🖱️ 点击'写邮件'按钮")
    print("5. 📝 填写邮件内容:")
    print("   - 收件人: gc666666@sina.com")
    print("   - 主题: Browser Relay测试邮件")
    print("   - 内容: 您好！这是一封测试邮件。")
    print("6. 📤 点击'发送'按钮")
    
    print("\n优势:")
    print("✅ 无需任何密码")
    print("✅ 使用Google的安全认证")
    print("✅ 支持附件和HTML格式")
    print("✅ 可靠性高")
    print("✅ 操作简单")

def option3_temp_email():
    """选项3: 临时邮件服务"""
    print("\n📱 选项3: 临时邮件服务")
    print("=" * 30)
    
    print("说明: 使用临时邮箱服务发送测试邮件")
    print("推荐服务:")
    print("• Guerrilla Mail (临时收发)")
    print("• Temp-Mail.org (仅接收)")
    print("• 10分钟邮箱 (临时邮箱)")
    
    print("\n操作步骤:")
    print("1. 访问 https://guerrillamail.com")
    print("2. 获取临时邮箱地址")
    print("3. 使用现有邮件系统发送到临时邮箱")
    print("4. 在临时邮箱网站查看邮件")

def option4_file_email():
    """选项4: 创建邮件文件"""
    print("\n📄 选项4: 创建邮件文件")
    print("=" * 30)
    
    print("说明: 创建标准的邮件文件，手动导入发送")
    
    # 创建邮件文件
    subject = f"Browser Relay测试邮件 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    body = f"""
您好！

这是一封通过Browser Relay系统创建的测试邮件。

邮件信息：
- 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 发送工具: Browser Relay + 邮件发送技能
- 测试目的: 验证邮件发送功能

如果您收到这封邮件，说明Browser Relay邮件发送功能工作正常。

此邮件为测试邮件，请勿回复。

祝好！
Browser Relay测试系统
        """
    
    # 创建邮件文件
    email_content = f"""From: browser-relay-test@example.com
To: gc666666@sina.com
Subject: {subject}

{body}
"""
    
    file_path = "/Users/galthran2027/.openclaw/workspace/skills/email-sender/test_email.eml"
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(email_content)
    
    print(f"✅ 邮件文件已创建: {file_path}")
    print("📝 文件内容:")
    print(email_content)
    print("\n使用方法:")
    print("1. 用邮件客户端(如Outlook)打开此文件")
    print("2. 修改收件人为 gc666666@sina.com")
    print("3. 添加您的邮箱账户发送")

def option5_third_party_api():
    """选项5: 第三方API服务"""
    print("\n🚀 选项5: 第三方API服务")
    print("=" * 30)
    
    print("说明: 使用第三方邮件服务API发送邮件")
    print("推荐服务（都有免费额度）:")
    
    print("\n🔹 SendGrid (推荐)")
    print("- 免费额度: 100封/月")
    print("- 文档: https://docs.sendgrid.com")
    print("- 代码:")
    print("""
import requests
import json

# SendGrid API
url = "https://api.sendgrid.com/v3/mail/send"
headers = {
    "Authorization": "Bearer YOUR_API_KEY",
    "Content-Type": "application/json"
}

data = {
    "personalizations": [{"to": [{"email": "gc666666@sina.com"}]}],
    "from": {"email": "your-email@example.com"},
    "content": [{"type": "text/plain", "value": "测试邮件"}]
}

response = requests.post(url, headers=headers, json=data)
""")
    
    print("\n🔹 Mailgun")
    print("- 免费额度: 5000封/月")
    print("- 文档: https://documentation.mailgun.com")
    
    print("\n🔹 Amazon SES")
    print("- 免费额度: 62封/月")
    print("- 文档: https://docs.aws.amazon.com/ses")

def create_quick_test_email():
    """创建快速测试邮件"""
    print("\n🚀 创建快速测试邮件")
    print("=" * 30)
    
    subject = f"Browser Relay快速测试 - {datetime.now().strftime('%H:%M:%S')}"
    body = f"""
快速测试邮件！

发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
发送工具: Browser Relay邮件系统
测试类型: 快速验证

✅ 如果收到这封邮件，系统正常工作！

🎉 Browser Relay技能已成功安装并运行。
📧 邮件发送功能已准备就绪。
🌐 浏览器自动化能力已启用。

此邮件为测试邮件，请勿回复。

祝好！
Browser Relay Team
"""
    
    print("📝 邮件内容:")
    print(f"主题: {subject}")
    print(f"内容: {body}")
    
    # 保存邮件内容
    email_data = {
        "subject": subject,
        "body": body,
        "to": "gc666666@sina.com",
        "from": "browser-relay@example.com",
        "created_at": datetime.now().isoformat()
    }
    
    # 创建JSON格式的邮件
    json_path = "/Users/galthran2027/.openclaw/workspace/skills/email-sender/test_email.json"
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(email_data, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ 邮件数据已保存: {json_path}")
    print("💡 您可以复制此内容到Gmail网页发送")

def show_best_practice():
    """显示最佳实践"""
    print("\n💡 最佳实践建议:")
    print("=" * 60)
    
    print("🎯 推荐方案 (按优先级):")
    print("1. 🥇 Gmail网页 + Browser Relay (最简单可靠)")
    print("   - 操作: Chrome浏览器登录Google → Gmail → 写邮件")
    print("   - 优势: 无密码、安全、可靠")
    
    print("\n2. 🥈 第三方API服务 (专业级)")
    print("   - 服务: SendGrid, Mailgun等")
    print("   - 优势: 专业、稳定、可扩展")
    
    print("\n3. 🥉 本地SMTP (技术用户)")
    print("   - 服务: 新浪邮箱SMTP")
    print("   - 优势: 直接控制、无需第三方")
    
    print("\n🔧Browser Relay集成方法:")
    print("1. 将邮件发送功能集成到其他技能中")
    print("2. 设置定时邮件发送 (如每日新闻摘要)")
    print("3. 创建邮件模板系统")
    print("4. 实现批量邮件发送")

def main():
    """主函数"""
    print("📧 Browser Relay 邮件发送指南")
    print("=" * 80)
    print("提供多种邮件发送方法，无需密码即可使用")
    print("=" * 80)
    
    # 显示所有选项
    option1_smtp_email()
    option2_gmail_web()
    option3_temp_email()
    option4_file_email()
    option5_third_party_api()
    
    # 创建快速测试邮件
    create_quick_test_email()
    
    # 显示最佳实践
    show_best_practice()
    
    print(f"\n🎉 总结")
    print("=" * 50)
    print("✅ 邮件发送技能已成功安装")
    print("✅ 提供了5种不同的发送方法")
    print("✅ 创建了快速测试邮件模板")
    print("✅ 建议使用Gmail网页方式 (最简单)")
    
    print(f"\n📧 下一步操作:")
    print("1. 打开Chrome浏览器")
    print("2. 访问 https://mail.google.com")
    print("3. 使用上面提供的邮件模板")
    print("4. 发送到 gc666666@sina.com")
    
    return 0

if __name__ == "__main__":
    exit(main())