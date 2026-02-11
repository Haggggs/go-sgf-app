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
import json
from pathlib import Path
from datetime import datetime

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

def create_email_content():
    """创建邮件内容"""
    report_file = Path("/Users/galthran2027/.openclaw/workspace/openclaw_youtube_videos_summary.md")
    
    if not report_file.exists():
        print("❌ 报告文件不存在")
        return None
    
    with open(report_file, 'r', encoding='utf-8') as f:
        markdown_content = f.read()
    
    # 创建HTML格式邮件
    html_content = f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>OpenClaw YouTube视频技术总结报告</title>
        <style>
            body {{ font-family: 'Microsoft YaHei', Arial, sans-serif; line-height: 1.6; margin: 20px; background-color: #f5f5f5; }}
            .container {{ max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            h1 {{ color: #2563eb; border-bottom: 3px solid #2563eb; padding-bottom: 15px; margin-top: 0; font-size: 28px; }}
            h2 {{ color: #1e40af; margin-top: 30px; font-size: 24px; border-left: 4px solid #2563eb; padding-left: 15px; }}
            h3 {{ color: #1e3a8a; margin-top: 25px; font-size: 20px; }}
            .video-item {{ margin-bottom: 25px; padding: 20px; background: #f8fafc; border-radius: 10px; border-left: 4px solid #10b981; }}
            .video-title {{ font-weight: bold; color: #dc2626; font-size: 18px; margin-bottom: 10px; }}
            .video-info {{ color: #64748b; font-size: 14px; margin: 5px 0; display: flex; align-items: center; }}
            .video-link {{ color: #2563eb; text-decoration: none; font-weight: 500; }}
            .video-link:hover {{ text-decoration: underline; }}
            .tech-category {{ background: #e0f2fe; padding: 12px; border-radius: 8px; margin: 15px 0; border: 1px solid #bae6fd; }}
            .highlight {{ background: #fef3c7; padding: 3px 8px; border-radius: 4px; font-weight: 500; }}
            .stats {{ background: #dbeafe; padding: 20px; border-radius: 10px; margin-bottom: 30px; border: 1px solid #93c5fd; }}
            .footer {{ margin-top: 40px; padding-top: 20px; border-top: 2px solid #e5e7eb; color: #6b7280; font-size: 12px; text-align: center; }}
            .video-icon {{ margin-right: 8px; }}
            .info-label {{ font-weight: 600; color: #374151; min-width: 80px; }}
            .metric {{ display: inline-block; background: #f3f4f6; padding: 6px 12px; border-radius: 20px; margin: 3px; font-weight: 500; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📺 YouTube OpenClaw最新技术和分享视频总结报告</h1>
            
            <div class="stats">
                <h3>📊 报告概览</h3>
                <div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 10px;">
                    <span class="metric">🕒 {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}</span>
                    <span class="metric">🔍 Tavily+Exa双源搜索</span>
                    <span class="metric">📱 8个精选视频</span>
                    <span class="metric">🎯 4大技术分类</span>
                </div>
            </div>
            
            {convert_markdown_to_html(markdown_content)}
            
            <div class="footer">
                <p>🤖 本报告由 <strong>VoiceBot</strong> 自动生成</p>
                <p>📧 如需技术支持或有任何问题，请随时联系</p>
                <p>🔗 数据来源: YouTube Tavily Exa 多源搜索 | 2026年2月11日</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    return html_content

def convert_markdown_to_html(markdown_content):
    """将Markdown转换为HTML"""
    html = ""
    lines = markdown_content.split('\n')
    
    # 处理搜索执行部分
    in_execution_section = False
    in_videos_section = False
    
    for line in lines:
        line = line.strip()
        
        # 标题处理
        if line.startswith('## 🔍'):
            in_execution_section = True
            in_videos_section = False
            title = line[4:].strip()
            html += f'<h2>{title}</h2>\n'
            html += '<div class="tech-category">\n'
        
        elif line.startswith('## 🎥'):
            in_execution_section = False
            in_videos_section = True
            title = line[4:].strip()
            html += f'<h2>{title}</h2>\n'
        
        elif line.startswith('### 🎯'):
            title = line[4:].strip()
            html += f'<h3>{title}</h3>\n'
            html += '<div class="tech-category">\n'
            
        elif line.startswith('### 🚀') or line.startswith('### 💼') or line.startswith('### 🔧'):
            title = line[4:].strip()
            html += f'<h3>{title}</h3>\n'
            html += '<div class="tech-category">\n'
        
        elif line.startswith('## 📊'):
            title = line[4:].strip()
            html += f'<h2>{title}</h2>\n'
            in_execution_section = False
            in_videos_section = False
        
        elif line.startswith('## 🎉'):
            title = line[4:].strip()
            html += f'<h2>{title}</h2>\n'
            in_execution_section = False
            in_videos_section = False
        
        elif line.startswith('## 🔮'):
            title = line[4:].strip()
            html += f'<h2>{title}</h2>\n'
            in_execution_section = False
            in_videos_section = False
        
        elif line.startswith('## 💡'):
            title = line[4:].strip()
            html += f'<h2>{title}</h2>\n'
            in_execution_section = False
            in_videos_section = False
        
        elif line.startswith('### 📚') or line.startswith('### 🎯'):
            title = line[4:].strip()
            html += f'<h3>{title}</h3>\n'
            html += '<div class="tech-category">\n'
        
        elif line.startswith('*') and in_execution_section:
            content = line[1:].strip()
            if '时间:' in content:
                key, value = content.split(':', 1)
                html += f'<p class="video-info"><span class="info-label">{key.strip()}:</span><span class="highlight">{value.strip()}</span></p>\n'
        
        # 视频信息处理
        elif line.startswith('**') and '•' in line:
            video_info = line.strip('**').strip()
            html += f'<div class="video-item">\n'
            html += f'<div class="video-title">{line.strip("*").strip()}</div>\n'
        
        elif line.startswith('**') and ':' in line and not in_execution_section:
            content = line.strip('**').strip()
            if ':' in content:
                key, value = content.split(':', 1)
                html += f'<p class="video-info"><span class="info-label">{key.strip()}:</span><span>{value.strip()}</span></p>\n'
        
        elif line.startswith('**') and not ':' in line and not in_execution_section:
            content = line.strip('**').strip()
            html += f'<p class="video-title" style="font-size: 16px; margin-bottom: 5px;">{content}</p>\n'
        
        elif line.startswith('- **') and not in_execution_section:
            if '•' in line:
                video_info = line[3:].strip()
                html += f'<p><span class="video-icon">🎬</span><strong>{video_info}</strong></p>\n'
            else:
                key, value = line[3:].split(':', 1)
                html += f'<p><span class="info-label">{key.strip()}:</span><span>{value.strip()}</span></p>\n'
        
        elif line.startswith('- ') and not in_execution_section:
            html += f'<p>• {line[2:]}</p>\n'
        
        elif line == '' and not in_execution_section:
            html += '<br>\n'
        
        elif line.startswith('* ') and not in_execution_section:
            html += f'<p>• {line[2:]}</p>\n'
        
        # 章节结束处理
        elif line.startswith('-'):
            if in_execution_section:
                html += '</div>\n'
                in_execution_section = False
            elif in_videos_section and line.startswith('- '):
                html += '</div>\n'
                in_videos_section = False
        
        elif line.startswith('*总结时间:') and not in_execution_section:
            html += '</div>\n'
            break
        
        elif not line.startswith('-') and not line.startswith('*') and not in_execution_section:
            html += f'<p>{line}</p>\n'
    
    return html

def send_email():
    """发送邮件"""
    print("🚀 开始发送邮件...")
    
    # 加载配置
    gmail_config = load_gmail_config()
    
    if not gmail_config:
        print("❌ Gmail配置未找到，无法发送邮件")
        return False
    
    # 邮件设置
    sender_email = gmail_config['email']
    sender_password = gmail_config['password']
    receiver_email = "gc666666@sina.com"  # 从配置文件获取
    
    print(f"📧 发送者: {sender_email}")
    print(f"📱 接收者: {receiver_email}")
    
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
    
    print("📄 邮件内容创建成功")
    
    # 添加HTML到邮件
    part = MIMEText(html_content, "html")
    message.attach(part)
    
    try:
        # 创建SSL上下文
        context = ssl.create_default_context()
        
        # 连接到Gmail服务器
        print(f"🔗 连接邮件服务器...")
        with smtplib.SMTP(gmail_config['smtp_server'], gmail_config['smtp_port']) as server:
            server.starttls(context=context)
            server.login(sender_email, sender_password)
            
            # 发送邮件
            print(f"📤 发送邮件...")
            text = message.as_string()
            server.sendmail(sender_email, receiver_email, text)
            
            print("✅ 邮件发送成功!")
        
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
        print("   • 精美的HTML格式展示")
    else:
        print("\n❌ 邮件发送失败。请检查Gmail配置。")
    
    exit(0 if success else 1)