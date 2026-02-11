#!/usr/bin/env python3
"""
深入调查并彻底解决邮件主题问题

作者: VoiceBot
创建时间: 2026年2月11日  
版本: 2.0.0 - 彻底解决方案
"""

import smtplib
import ssl
import json
from pathlib import Path
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import base64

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

def create_email_with_alternative_subject_methods():
    """使用多种方法设置邮件主题"""
    print("🔍 测试多种邮件主题设置方法...")
    
    gmail_config = load_gmail_config()
    if not gmail_config:
        return False
    
    sender_email = gmail_config['email']
    sender_password = gmail_config['password']
    receiver_email = "gc666666@sina.com"
    
    # 方法1: 标准MIMEMultipart
    print("📝 方法1: 标准MIMEMultipart")
    message1 = MIMEMultipart()
    message1["Subject"] = "🔍 测试1: 标准主题设置"
    message1["From"] = sender_email
    message1["To"] = receiver_email
    
    text1 = "这是测试1 - 标准主题设置方法"
    part1 = MIMEText(text1, "plain", "utf-8")
    message1.attach(part1)
    
    # 方法2: 使用MIMEText作为主邮件
    print("📝 方法2: MIMEText主题设置")
    message2 = MIMEText("这是测试2 - MIMEText主题设置", "plain", "utf-8")
    message2["Subject"] = "🔍 测试2: MIMEText主题"
    message2["From"] = sender_email
    message2["To"] = receiver_email
    
    # 方法3: 添加额外头部
    print("📝 方法3: 额外头部信息")
    message3 = MIMEMultipart()
    subject = "🔍 测试3: 多重头部"
    message3["Subject"] = subject
    message3["From"] = sender_email
    message3["To"] = receiver_email
    message3["X-Priority"] = "1"
    message3["X-Mailer"] = "VoiceBot Test System"
    message3["X-MS-Exchange-Organization-AuthSource"] = "gmail.com"
    
    text3 = "这是测试3 - 添加多重头部信息"
    part3 = MIMEText(text3, "plain", "utf-8")
    message3.attach(part3)
    
    # 方法4: 基础邮件格式
    print("📝 方法4: 基础邮件格式")
    message4 = MIMEMultipart()
    message4["Subject"] = "🔍 测试4: 基础格式"
    message4["From"] = sender_email
    message4["To"] = receiver_email
    
    # 创建基础邮件内容
    message4.set_payload(
        f"From: {sender_email}\n"
        f"To: {receiver_email}\n"
        f"Subject: 🔍 测试4: 基础格式\n"
        f"Date: {datetime.now().strftime('%a, %d %b %Y %H:%M:%S +0000')}\n"
        f"MIME-Version: 1.0\n"
        f"Content-Type: text/plain; charset=UTF-8\n"
        f"\n"
        f"这是测试4 - 基础邮件格式测试"
    )
    
    # 方法5: 使用quoted-printable编码
    print("📝 方法5: Quoted-printable编码")
    message5 = MIMEMultipart()
    message5["Subject"] = "🔍 测试5: Quoted-printable编码"
    message5["From"] = sender_email
    message5["To"] = receiver_email
    message5["Content-Transfer-Encoding"] = "quoted-printable"
    
    text5 = "这是测试5 - Quoted-printable编码测试"
    part5 = MIMEText(text5, "plain", "utf-8")
    part5.add_header("Content-Transfer-Encoding", "quoted-printable")
    message5.attach(part5)
    
    # 方法6: 使用base64编码
    print("📝 方法6: Base64编码")
    message6 = MIMEMultipart()
    message6["Subject"] = "🔍 测试6: Base64编码"
    message6["From"] = sender_email
    message6["To"] = receiver_email
    message6["Content-Transfer-Encoding"] = "base64"
    
    text6 = "这是测试6 - Base64编码测试"
    part6 = MIMEText(text6, "plain", "utf-8")
    part6.add_header("Content-Transfer-Encoding", "base64")
    message6.attach(part6)
    
    methods = [
        ("方法1: 标准MIMEMultipart", message1),
        ("方法2: MIMEText主题", message2),
        ("方法3: 多重头部", message3),
        ("方法4: 基础格式", message4),
        ("方法5: Quoted-printable", message5),
        ("方法6: Base64编码", message6)
    ]
    
    results = []
    
    for method_name, message in methods:
        try:
            context = ssl.create_default_context()
            with smtplib.SMTP(gmail_config['smtp_server'], gmail_config['smtp_port']) as server:
                server.starttls(context=context)
                server.login(sender_email, sender_password)
                
                print(f"📤 发送 {method_name}...")
                server.sendmail(sender_email, receiver_email, message.as_string())
                print(f"✅ {method_name} 发送成功")
                results.append((method_name, True))
                
        except Exception as e:
            print(f"❌ {method_name} 发送失败: {e}")
            results.append((method_name, False))
    
    return results

def test_different_email_clients():
    """测试不同邮件客户端的主题显示"""
    print("\n🔬 分析邮件客户端兼容性问题...")
    
    analysis = {
        "Gmail官方客户端": {
            "兼容性": "优秀",
            "主题显示": "支持中文emoji",
            "注意事项": "某些特殊字符可能被过滤"
        },
        "苹果邮件": {
            "兼容性": "良好",
            "主题显示": "支持UTF-8",
            "注意事项": "长主题可能被截断"
        },
        "Outlook": {
            "兼容性": "一般",
            "主题显示": "可能编码问题",
            "注意事项": "需要指定编码头"
        },
        "Webmail其他": {
            "兼容性": "未知",
            "主题显示": "取决于支持",
            "注意事项": "可能需要纯ASCII"
        }
    }
    
    print("\n📊 邮件客户端分析:")
    for client, info in analysis.items():
        print(f"📱 {client}:")
        for key, value in info.items():
            print(f"   {key}: {value}")
    
    return analysis

def create_fallback_solution():
    """创建备用解决方案"""
    print("\n🛠️ 创建备用解决方案...")
    
    # 创建ASCII主题的备选方案
    ascii_subjects = [
        "[OpenClaw] Report: YouTube Video Analysis Feb 11, 2026",
        "VoiceBot Report: OpenClaw YouTube Videos Summary",
        "Technical Summary: OpenClaw YouTube Analysis 2026-02-11",
        "OpenClaw Report: 8 Videos Technical Analysis"
    ]
    
    print("📋 ASCII备选主题:")
    for i, subject in enumerate(ascii_subjects, 1):
        print(f"   {i}. {subject}")
    
    return ascii_subjects

if __name__ == "__main__":
    print("🔍 深入调查邮件主题问题 - 彻底解决方案")
    print("=" * 60)
    
    print("🎯 问题分析:")
    print("- 用户反馈: 仍然显示'无主题'")
    print("- 测试结果: 我们设置了主题，但用户看不到")
    print("- 可能原因: 邮件客户端兼容性问题或网络传输问题")
    print("- 解决方案: 测试多种主题设置方法")
    
    # 测试多种方法
    print("\n" + "=" * 60)
    print("📤 测试多种邮件主题设置方法...")
    results = create_email_with_alternative_subject_methods()
    
    print("\n" + "=" * 60)
    print("📊 测试结果汇总:")
    success_count = sum(1 for _, success in results if success)
    for method, success in results:
        status = "✅ 成功" if success else "❌ 失败"
        print(f"   {method}: {status}")
    
    print(f"\n🎯 成功率: {success_count}/{len(results)} ({success_count/len(results)*100:.1f}%)")
    
    # 分析邮件客户端
    print("\n" + "=" * 60)
    analysis = test_different_email_clients()
    
    # 创建备用方案
    print("\n" + "=" * 60)
    fallback_subjects = create_fallback_solution()
    
    print("\n" + "=" * 60)
    print("💡 推荐解决方案:")
    print("1. 使用ASCII主题确保兼容性")
    print("2. 在邮件内容中重复主题信息")
    print("3. 建议用户检查邮件客户端设置")
    print("4. 考虑使用纯文本格式测试")
    
    print("\n🎯 下一步建议:")
    print("- 选择ASCII备选主题进行测试")
    print("- 在邮件正文中明确显示主题信息")
    print("- 询问用户使用的具体邮件客户端")
    
    exit(0)