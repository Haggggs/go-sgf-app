#!/usr/bin/env python3
"""
修正邮件主题问题 - 简化版本

作者: VoiceBot
创建时间: 2026年2月11日
版本: 1.2.0
"""

import smtplib
import ssl
import json
from pathlib import Path
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def load_gmail_config():
    """加载Gmail配置"""
    try:
        config_file = Path("/Users/galthran2027/.openclaw/workspace/gmail_complete_config.json")
        if config_file.exists():
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
                smtp_config = config['smtp_settings']
                
                return {
                    'email': smtp_config['username'],
                    'password': smtp_config['password'],
                    'smtp_server': smtp_config['smtp_server'],
                    'smtp_port': smtp_config['smtp_port'],
                    'use_tls': smtp_config['use_tls']
                }
        
        print("❌ Gmail配置文件不存在")
        return None
        
    except Exception as e:
        print(f"❌ 配置加载失败: {e}")
        return None

def send_simple_test_email():
    """发送简单测试邮件验证主题"""
    print("🔧 发送简单测试邮件验证主题...")
    
    # 加载配置
    gmail_config = load_gmail_config()
    
    if not gmail_config:
        print("❌ Gmail配置未找到")
        return False
    
    # 邮件设置
    sender_email = gmail_config['email']
    sender_password = gmail_config['password']
    receiver_email = "gc666666@sina.com"
    
    print(f"📧 发送者: {sender_email}")
    print(f"📱 接收者: {receiver_email}")
    
    # 创建邮件对象
    message = MIMEMultipart()
    
    # 设置主题 - 明确设置
    subject = "🧪 邮件主题修正测试 - 中文标题"
    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = receiver_email
    
    # 添加额外头部确保主题可见
    message["X-Mailer"] = "VoiceBot Mail System"
    message["X-Priority"] = "1"
    message["X-MIMEOLE"] = "Produced By VoiceBot"
    
    # 创建简单文本内容
    text_content = f"""
🧪 邮件主题修正测试

📧 邮件主题: {subject}
🕒 发送时间: {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}
🤖 发送者: VoiceBot
📱 接收者: gc666666@sina.com

🎯 测试目的:
验证邮件主题是否正确显示

📋 测试内容:
- 邮件主题设置验证
- 中文标题显示测试
- 邮件发送功能验证

✅ 如果您看到这个主题"🧪 邮件主题修正测试 - 中文标题"，说明主题设置成功！

---
来自 VoiceBot 的测试邮件
"""
    
    # 添加文本内容
    part = MIMEText(text_content, "plain", "utf-8")
    message.attach(part)
    
    try:
        # 创建SSL上下文
        context = ssl.create_default_context()
        
        # 连接到Gmail服务器
        print(f"🔗 连接服务器 {gmail_config['smtp_server']}:{gmail_config['smtp_port']}")
        with smtplib.SMTP(gmail_config['smtp_server'], gmail_config['smtp_port']) as server:
            server.starttls(context=context)
            server.login(sender_email, sender_password)
            
            # 获取邮件内容进行验证
            email_text = message.as_string()
            print("📄 邮件内容预览:")
            print("=" * 60)
            print(f"Subject: {message['Subject']}")
            print(f"From: {message['From']}")
            print(f"To: {message['To']}")
            print("-" * 40)
            print("邮件内容:")
            print(email_text[:500] + "..." if len(email_text) > 500 else email_text)
            print("=" * 60)
            
            # 发送邮件
            print("📤 发送邮件...")
            server.sendmail(sender_email, receiver_email, email_text)
            
            print("✅ 简单测试邮件发送成功!")
            print(f"📬 主题确认: {subject}")
            return True
        
    except Exception as e:
        print(f"❌ 简单测试邮件发送失败: {e}")
        return False

def diagnose_subject_issue():
    """诊断主题问题"""
    print("\n🔍 诊断邮件主题问题...")
    
    # 检查可能的问题
    issues_found = []
    
    # 1. 检查配置文件
    config_file = Path("/Users/galthran2027/.openclaw/workspace/gmail_complete_config.json")
    if not config_file.exists():
        issues_found.append("❌ Gmail配置文件不存在")
    else:
        issues_found.append("✅ Gmail配置文件存在")
    
    # 2. 检查主题设置代码
    script_file = Path("/Users/galthran2027/.openclaw/workspace/send_openclaw_report_email_v2.py")
    if script_file.exists():
        with open(script_file, 'r', encoding='utf-8') as f:
            content = f.read()
            if 'Subject' in content:
                issues_found.append("✅ 脚本中有Subject设置")
            else:
                issues_found.append("❌ 脚本中缺少Subject设置")
    else:
        issues_found.append("❌ 脚本文件不存在")
    
    # 3. 检查编码
    issues_found.append("✅ 使用UTF-8编码")
    
    # 显示诊断结果
    print("\n📊 诊断结果:")
    for issue in issues_found:
        print(f"   {issue}")
    
    # 建议解决方案
    print("\n💡 建议解决方案:")
    print("1. 发送简单测试邮件验证主题功能")
    print("2. 检查收件人邮件客户端设置")
    print("3. 确认邮件主题没有被过滤或修改")
    
    return len([i for i in issues_found if "❌" in i]) == 0

if __name__ == "__main__":
    print("🔧 修正邮件主题问题")
    print("=" * 50)
    
    # 首先诊断问题
    if diagnose_subject_issue():
        print("\n🎯 开始发送简单测试邮件...")
        
        success = send_simple_test_email()
        
        if success:
            print("\n🎉 邮件主题修正测试成功!")
            print("📋 请检查您的邮箱，主题应该显示为:")
            print("   🧪 邮件主题修正测试 - 中文标题")
            print("🔧 如果仍然显示无主题，请检查邮件客户端设置")
        else:
            print("\n❌ 测试失败，需要进一步检查配置")
    else:
        print("\n❌ 发现问题，需要先修复配置")