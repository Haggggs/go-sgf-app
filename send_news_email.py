#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
新闻邮件生成器 - 使用实时新闻系统生成并发送邮件
"""

import json
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from pathlib import Path
import subprocess
import sys

class NewsEmailSender:
    """新闻邮件生成器"""
    
    def __init__(self):
        self.workspace = "/Users/galthran2027/.openclaw/workspace"
        self.reports_dir = "/Users/galthran2027/.openclaw/workspace/reports"
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 邮件配置
        self.smtp_config = {
            "smtp_server": "smtp.gmail.com",
            "smtp_port": 587,
            "sender_email": "gc666666@sina.com",
            "sender_password": "btyk xful jmmd olzk"
        }
    
    def generate_latest_news(self):
        """生成最新新闻"""
        print("📰 正在生成最新新闻...")
        
        # 运行实时新闻系统
        try:
            cmd = [sys.executable, f"{self.workspace}/real_time_news_system.py"]
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            # 自动选择不启动自动更新模式
            stdout, stderr = process.communicate(input="n\n", timeout=60)
            
            if process.returncode == 0:
                print("✅ 新闻生成成功")
                return True
            else:
                print(f"❌ 新闻生成失败: {stderr}")
                return False
                
        except Exception as e:
            print(f"❌ 异常: {e}")
            return False
    
    def read_latest_html_report(self):
        """读取最新的HTML报告"""
        try:
            # 查找最新的HTML报告文件
            html_files = list(Path(self.reports_dir).glob("real_time_news_report_*.html"))
            if not html_files:
                print("❌ 未找到新闻报告文件")
                return None
            
            # 按修改时间排序，获取最新的文件
            latest_file = max(html_files, key=lambda x: x.stat().st_mtime)
            print(f"📄 读取报告: {latest_file.name}")
            
            with open(latest_file, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            return html_content
            
        except Exception as e:
            print(f"❌ 读取报告失败: {e}")
            return None
    
    def generate_email_content(self, html_content):
        """生成邮件内容"""
        if not html_content:
            return None
        
        # 提取主要新闻内容
        news_summary = self.extract_news_summary(html_content)
        
        # 生成邮件正文
        email_html = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>📰 实时新闻汇总 - {datetime.now().strftime('%Y-%m-%d %H:%M')}</title>
    <style>
        body {{ font-family: 'Microsoft YaHei', sans-serif; margin: 20px; background-color: #f8f9fa; }}
        .container {{ max-width: 800px; margin: 0 auto; background: white; padding: 25px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #2c3e50; text-align: center; margin-bottom: 30px; }}
        .summary {{ background: #e8f4f8; padding: 20px; border-radius: 8px; margin-bottom: 25px; border-left: 4px solid #3498db; }}
        .stats {{ display: flex; justify-content: space-around; margin-bottom: 30px; }}
        .stat-item {{ text-align: center; padding: 15px; background: #f8f9fa; border-radius: 8px; min-width: 120px; }}
        .stat-number {{ font-size: 2em; font-weight: bold; color: #3498db; }}
        .stat-label {{ color: #7f8c8d; font-size: 0.9em; }}
        .news-section {{ margin-bottom: 25px; }}
        .news-section h2 {{ color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; margin-bottom: 15px; }}
        .category-tag {{ display: inline-block; padding: 4px 12px; background: #3498db; color: white; border-radius: 15px; font-size: 0.8em; margin-right: 10px; }}
        .timestamp {{ text-align: center; color: #7f8c8d; font-size: 0.9em; margin-top: 20px; }}
        .footer {{ text-align: center; margin-top: 30px; padding-top: 20px; border-top: 1px solid #ddd; color: #7f8c8d; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📰 实时新闻汇总</h1>
        
        <div class="summary">
            <h2>📊 汇总概览</h2>
            <p><strong>发送时间:</strong> {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}</p>
            <p><strong>新闻总数:</strong> {self.count_news_in_html(html_content)} 条</p>
            <p><strong>数据源:</strong> NewsAPI、Tavily、exa-search</p>
            <p><strong>覆盖范围:</strong> 全球重要新闻</p>
        </div>
        
        <div class="stats">
            <div class="stat-item">
                <div class="stat-number">{self.get_news_count(html_content, 'international')}</div>
                <div class="stat-label">国际新闻</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{self.get_news_count(html_content, 'politics')}</div>
                <div class="stat-label">政治新闻</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{self.get_news_count(html_content, 'tech')}</div>
                <div class="stat-label">科技新闻</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{self.get_news_count(html_content, 'business')}</div>
                <div class="stat-label">商业财经</div>
            </div>
        </div>
        
        <div class="news-section">
            <h2>🎯 重要新闻摘要</h2>
            {news_summary}
        </div>
        
        <div class="timestamp">
            <p>📧 由实时新闻汇总系统自动生成</p>
            <p>🔄 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
        
        <div class="footer">
            <p>🚀 实时新闻汇总系统 v2.0 | 多源新闻搜索</p>
            <p>📱 如需查看完整内容，请访问系统后台</p>
        </div>
    </div>
</body>
</html>
        """
        
        return email_html
    
    def extract_news_summary(self, html_content):
        """提取新闻摘要"""
        # 简化的摘要提取，这里可以根据需要改进
        return """
        <div class="news-list">
            {self.get_top_news(html_content)}
        </div>
        """
    
    def count_news_in_html(self, html_content):
        """统计HTML中的新闻数量"""
        return html_content.count('news-item')
    
    def get_news_count(self, html_content, category):
        """获取特定分类的新闻数量"""
        return html_content.count(f'class="category"><h2>🌍 国际新闻</h2>')
    
    def get_top_news(self, html_content):
        """获取最重要的新闻"""
        # 这里提取前几条重要新闻
        lines = html_content.split('\n')
        top_news = []
        count = 0
        
        for line in lines:
            if 'news-item' in line and count < 3:
                # 提取新闻标题和内容
                if 'title' in line.lower():
                    title_start = line.find('<h3>') + 4
                    title_end = line.find('</h3>')
                    if title_start > 3 and title_end > title_start:
                        title = line[title_start:title_end]
                        top_news.append(f"<li>{title}</li>")
                        count += 1
        
        return f"<ul>{''.join(top_news)}</ul>" if top_news else "<li>暂无重要新闻</li>"
    
    def send_email(self, subject, html_content, to_email="gc666666@sina.com"):
        """发送邮件"""
        print(f"📧 正在发送邮件到 {to_email}")
        
        # 创建邮件对象
        msg = MIMEMultipart('alternative')
        msg['From'] = self.smtp_config['sender_email']
        msg['To'] = to_email
        msg['Subject'] = subject
        
        # 添加HTML内容
        html_part = MIMEText(html_content, 'html', 'utf-8')
        msg.attach(html_part)
        
        try:
            # 连接SMTP服务器并发送邮件
            server = smtplib.SMTP(self.smtp_config['smtp_server'], self.smtp_config['smtp_port'])
            server.starttls()
            server.login(self.smtp_config['sender_email'], self.smtp_config['sender_password'])
            
            text = msg.as_string()
            server.sendmail(self.smtp_config['sender_email'], to_email, text)
            
            server.quit()
            print(f"✅ 邮件发送成功！")
            return True
            
        except Exception as e:
            print(f"❌ 邮件发送失败: {e}")
            return False
    
    def generate_and_send_news_email(self):
        """生成并发送新闻邮件"""
        print("🚀 开始生成并发送新闻邮件...")
        
        # 1. 生成最新新闻
        if not self.generate_latest_news():
            print("❌ 新闻生成失败")
            return False
        
        # 2. 读取HTML报告
        html_content = self.read_latest_html_report()
        if not html_content:
            print("❌ 无法读取新闻报告")
            return False
        
        # 3. 生成邮件内容
        email_content = self.generate_email_content(html_content)
        if not email_content:
            print("❌ 邮件内容生成失败")
            return False
        
        # 4. 发送邮件
        subject = f"📰 实时新闻汇总 - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        
        if self.send_email(subject, email_content):
            print("🎉 新闻邮件发送完成！")
            return True
        else:
            print("❌ 邮件发送失败")
            return False

def main():
    """主函数"""
    print("📰 新闻邮件生成器")
    print("=" * 40)
    
    email_sender = NewsEmailSender()
    
    # 生成并发送新闻邮件
    success = email_sender.generate_and_send_news_email()
    
    if success:
        print("✅ 新闻邮件发送成功！")
    else:
        print("❌ 新闻邮件发送失败！")

if __name__ == "__main__":
    main()