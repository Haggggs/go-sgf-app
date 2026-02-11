#!/usr/bin/env python3
"""
发送OpenClaw YouTube视频总结报告邮件

作者: VoiceBot
创建时间: 2026年2月11日
版本: 1.0.0
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
from pathlib import Path
from datetime import datetime

def load_gmail_config():
    """加载Gmail配置"""
    try:
        # 从配置文件读取Gmail设置
        config_file = Path("/Users/galthran2027/.openclaw/workspace/gmail_complete_config.json")
        if config_file.exists():
            import json
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
                return config.get('gmail_email'), config.get('gmail_password')
        
        # 或者从环境变量读取
        email = os.getenv('GMAIL_EMAIL')
        password = os.getenv('GMAIL_APP_PASSWORD')
        
        if email and password:
            return email, password
        
        print("❌ Gmail配置未找到")
        return None, None
        
    except Exception as e:
        print(f"❌ 配置加载失败: {e}")
        return None, None

def create_email_content():
    """创建邮件内容"""
    report_file = Path("/Users/galthran2027/.openclaw/workspace/openclaw_youtube_videos_summary.md")
    
    if not report_file.exists():
        print("❌ 报告文件不存在")
        return None
    
    with open(report_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 创建HTML格式邮件
    html_content = f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>OpenClaw YouTube视频技术总结报告</title>
        <style>
            body {{ font-family: Arial, sans-serif; line-height: 1.6; margin: 20px; }}
            h1 {{ color: #2563eb; border-bottom: 2px solid #2563eb; padding-bottom: 10px; }}
            h2 {{ color: #1e40af; margin-top: 30px; }}
            h3 {{ color: #1e3a8a; }}
            .video-item {{ margin-bottom: 20px; padding: 15px; background: #f8fafc; border-radius: 8px; }}
            .video-title {{ font-weight: bold; color: #dc2626; font-size: 16px; }}
            .video-info {{ color: #64748b; font-size: 14px; margin: 5px 0; }}
            .video-link {{ color: #2563eb; text-decoration: none; }}
            .video-link:hover {{ text-decoration: underline; }}
            .tech-category {{ background: #e0f2fe; padding: 8px; border-radius: 4px; margin: 10px 0; }}
            .highlight {{ background: #fef3c7; padding: 3px 6px; border-radius: 3px; }}
            .footer {{ margin-top: 40px; padding-top: 20px; border-top: 1px solid #e5e7eb; 
                       color: #6b7280; font-size: 12px; text-align: center; }}
        </style>
    </head>
    <body>
        <h1>📺 YouTube OpenClaw最新技术和分享视频总结报告</h1>
        
        <div style="background: #dbeafe; padding: 15px; border-radius: 8px; margin-bottom: 30px;">
            <h3>📊 报告概览</h3>
            <p><strong>🕒 生成时间:</strong> {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}</p>
            <p><strong>🔍 搜索工具:</strong> Tavily + Exa 双源API</p>
            <p><strong>📱 视频总数:</strong> 8个精选技术视频</p>
            <p><strong>🎯 内容范围:</strong> 入门教程、进阶技巧、企业应用、开发工具</p>
        </div>
        
        {convert_markdown_to_html(content)}
        
        <div class="footer">
            <p>🤖 本报告由VoiceBot自动生成</p>
            <p>📧 如需技术支持或有任何问题，请随时联系</p>
            <p>🔗 报告来源: OpenClaw YouTube视频技术分析</p>
        </div>
    </body>
    </html>
    """
    
    return html_content

def convert_markdown_to_html(markdown_content):
    """将Markdown转换为HTML"""
    html = ""
    lines = markdown_content.split('\n')
    
    for line in lines:
        line = line.strip()
        
        # 标题
        if line.startswith('###'):
            title = line[3:].strip()
            html += f'<h3>{title}</h3>\n'
        elif line.startswith('##'):
            title = line[2:].strip()
            html += f'<h2>{title}</h2>\n'
        elif line.startswith('# 🎥') or line.startswith('# 📊'):
            title = line[1:].strip()
            html += f'<h2>{title}</h2>\n'
        # 视频列表
        elif line.startswith('**') and '•' in line:
            video_info = line.strip('**').strip()
            html += f'<div class="video-item"><div class="video-title">{line.strip("*").strip()}</div></div>\n'
        elif line.startswith('**'):
            content = line.strip('**').strip()
            html += f'<p>{content}</p>\n'
        elif line.startswith('- **'):
            key, value = line[3:].split(':', 1)
            html += f'<p><strong>{key}:</strong> {value}</p>\n'
        elif line.startswith('- '):
            html += f'<p>• {line[2:]}</p>\n'
        elif line == '':
            html += '<br>\n'
        elif not line.startswith('*'):
            html += f'<p>{line}</p>\n'
    
    return html

def send_email():
    """发送邮件"""
    print("🚀 开始发送邮件...")
    
    # 加载配置
    sender_email, sender_password = load_gmail_config()
    
    if not sender_email or not sender_password:
        print("❌ Gmail配置未找到，无法发送邮件")
        return False
    
    # 邮件设置
    receiver_email = "galthran2027@gmail.com"  # 这里需要根据实际情况设置
    
    # 创建邮件对象
    message = MIMEMultipart("alternative")
    message["Subject"] = "📺 OpenClaw YouTube视频技术总结报告 - 2026年2月11日"
    message["From"] = sender_email
    message["To"] = receiver_email
    
    # 创建HTML内容
    html_content = create_email_content()
    
    if not html_content:
        print("❌ 邮件内容创建失败")
        return False
    
    # 添加HTML到邮件
    part = MIMEText(html_content, "html")
    message.attach(part)
    
    try:
        # 创建SSL上下文
        context = ssl.create_default_context()
        
        # 连接到Gmail服务器
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(sender_email, sender_password)
            
            # 发送邮件
            text = message.as_string()
            server.sendmail(sender_email, receiver_email, text)
        
        print(f"✅ 邮件发送成功!")
        print(f"📧 收件人: {receiver_email}")
        print(f"📱 主题: {message['Subject']}")
        print(f"📄 内容: OpenClaw YouTube视频总结报告")
        
        return True
        
    except Exception as e:
        print(f"❌ 邮件发送失败: {e}")
        return False

if __name__ == "__main__":
    print("📧 发送OpenClaw YouTube视频总结报告邮件")
    print("=" * 60)
    
    success = send_email()
    
    if success:
        print("\n🎉 邮件发送成功! 您应该已经收到了OpenClaw技术总结报告。")
        print("📊 报告包含:")
        print("   • 8个精选OpenClaw技术视频详情")
        print("   • 技术分类分析和趋势展望")  
        print("   • 学习路径和重点推荐")
    else:
        print("\n❌ 邮件发送失败。请检查Gmail配置。")
    
    exit(0 if success else 1)