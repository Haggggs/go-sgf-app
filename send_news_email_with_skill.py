#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
新闻邮件发送器 - 使用新闻搜索技能生成并发送邮件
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
        
        # 新闻搜索技能路径
        self.news_skill_path = "/Users/galthran2027/.openclaw/workspace/skills/news-search-aggregator-skill"
    
    def generate_latest_news(self):
        """生成最新新闻"""
        print("📰 正在使用新闻搜索技能生成最新新闻...")
        
        try:
            # 添加技能路径
            sys.path.insert(0, self.news_skill_path)
            
            # 导入新闻搜索技能
            sys.path.insert(0, self.news_skill_path)
            import importlib.util
            spec = importlib.util.spec_from_file_location("news_search_aggregator_skill", f"{self.news_skill_path}/__init__.py")
            news_search_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(news_search_module)
            
            # 创建技能实例
            skill = news_search_module.NewsSearchAggregatorSkill()
            
            # 创建技能实例
            skill = NewsSearchAggregatorSkill()
            
            # 搜索新闻
            print("🔍 搜索最新新闻...")
            news_data = skill.search_news("最新新闻", max_results=15)
            
            # 生成报告
            print("📄 生成新闻报告...")
            html_report = skill.generate_report(news_data, "html")
            json_report = skill.generate_report(news_data, "json")
            
            print(f"✅ 新闻生成完成")
            print(f"   HTML报告: {html_report}")
            print(f"   JSON报告: {json_report}")
            
            return news_data, html_report, json_report
            
        except Exception as e:
            print(f"❌ 新闻生成失败: {e}")
            return None, None, None
    
    def create_email_content(self, news_data, html_report):
        """创建邮件内容"""
        if not news_data:
            return None
        
        # 统计新闻数量
        total_news = sum(len(news) for news in news_data.values())
        
        # 提取重要新闻
        important_news = []
        for category, news_list in news_data.items():
            for news in news_list[:3]:  # 每个类别最多3条
                important_news.append({
                    "category": category,
                    "title": news.get("title", "N/A"),
                    "source": news.get("source", "未知"),
                    "api": news.get("api", "N/A")
                })
        
        # 生成邮件HTML
        email_html = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>📰 实时新闻汇总 - {datetime.now().strftime('%Y-%m-%d %H:%M')}</title>
    <style>
        body {{ font-family: 'Microsoft YaHei', sans-serif; margin: 0; padding: 20px; background-color: #f8f9fa; }}
        .container {{ max-width: 800px; margin: 0 auto; background: white; padding: 25px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #2c3e50; text-align: center; margin-bottom: 30px; }}
        .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; margin-bottom: 25px; text-align: center; }}
        .summary {{ background: #e8f4f8; padding: 20px; border-radius: 8px; margin-bottom: 25px; border-left: 4px solid #3498db; }}
        .stats {{ display: flex; justify-content: space-around; margin-bottom: 30px; flex-wrap: wrap; }}
        .stat-item {{ text-align: center; padding: 15px; background: #f8f9fa; border-radius: 8px; min-width: 120px; margin: 5px; }}
        .stat-number {{ font-size: 2.5em; font-weight: bold; color: #3498db; }}
        .stat-label {{ color: #7f8c8d; font-size: 0.9em; }}
        .news-section {{ margin-bottom: 25px; }}
        .news-item {{ background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; padding: 15px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }}
        .news-item h3 {{ color: #2c3e50; margin-bottom: 10px; font-size: 1.1em; }}
        .news-meta {{ color: #7f8c8d; font-size: 0.85em; margin-bottom: 10px; }}
        .news-content {{ color: #2c3e50; line-height: 1.6; }}
        .category-tag {{ display: inline-block; padding: 3px 10px; background: #3498db; color: white; border-radius: 15px; font-size: 0.8em; margin-right: 8px; }}
        .api-badge {{ display: inline-block; padding: 2px 6px; border-radius: 3px; font-size: 0.75em; margin-left: 5px; }}
        .api-newsapi {{ background: #f39c12; color: white; }}
        .api-tavily {{ background: #9b59b6; color: white; }}
        .api-exa {{ background: #27ae60; color: white; }}
        .important-news {{ background: #fff3cd; border: 1px solid #ffeaa7; border-radius: 8px; padding: 20px; margin-bottom: 25px; }}
        .footer {{ text-align: center; margin-top: 30px; padding-top: 20px; border-top: 1px solid #ddd; color: #7f8c8d; }}
        .download-link {{ display: inline-block; background: #3498db; color: white; padding: 8px 15px; text-decoration: none; border-radius: 5px; margin: 5px; }}
        .download-link:hover {{ background: #2980b9; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📰 实时新闻汇总</h1>
            <p>由多源新闻搜索聚合技能生成</p>
        </div>
        
        <div class="summary">
            <h2>📊 汇总概览</h2>
            <p><strong>发送时间:</strong> {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}</p>
            <p><strong>新闻总数:</strong> {total_news} 条</p>
            <p><strong>数据源:</strong> NewsAPI + Tavily + exa-search</p>
            <p><strong>技能版本:</strong> news-search-aggregator-skill v1.0.0</p>
        </div>
        
        <div class="stats">
            <div class="stat-item">
                <div class="stat-number">{len(news_data.get('international', []))}</div>
                <div class="stat-label">国际新闻</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{len(news_data.get('politics', []))}</div>
                <div class="stat-label">政治新闻</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{len(news_data.get('tech', []))}</div>
                <div class="stat-label">科技新闻</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{len(news_data.get('business', []))}</div>
                <div class="stat-label">商业财经</div>
            </div>
        </div>
        
        <div class="important-news">
            <h2>🎯 重要新闻摘要</h2>
            <p>以下是本次搜索中的重要新闻：</p>
            <div style="margin-top: 15px;">
"""
        
        for i, news in enumerate(important_news[:10], 1):
            category_name = {
                "international": "🌍 国际",
                "tech": "💻 科技", 
                "business": "💼 商业",
                "politics": "📰 政治",
                "sports": "⚽ 体育",
                "entertainment": "🎬 娱乐",
                "health": "🏥 健康",
                "science": "🔬 科学",
                "domestic": "🏠 国内"
            }.get(news["category"], news["category"])
            
            email_html += f"""
                <div style="margin-bottom: 10px; padding: 8px; background: white; border-radius: 5px;">
                    <strong>{i}. {news['title']}</strong><br>
                    <span class="category-tag">{category_name}</span>
                    <span style="color: #7f8c8d; font-size: 0.85em;">来源: {news['source']}</span>
                    <span class="api-badge api-{news['api'].lower()}">{news['api']}</span>
                </div>
"""
        
        email_html += """
            </div>
        </div>
        
        <div class="news-section">
            <h2>📋 新闻分类详情</h2>
"""
        
        # 添加分类新闻
        categories_info = {
            "international": {"name": "🌍 国际新闻", "desc": "全球重要新闻"},
            "politics": {"name": "📰 政治新闻", "desc": "政治和政策动态"},
            "tech": {"name": "💻 科技新闻", "desc": "科技和创新资讯"},
            "business": {"name": "💼 商业财经", "desc": "商业和经济动态"},
            "sports": {"name": "⚽ 体育新闻", "desc": "体育赛事和动态"},
            "entertainment": {"name": "🎬 娱乐新闻", "desc": "娱乐和影视资讯"},
            "health": {"name": "🏥 健康医疗", "desc": "健康和医疗资讯"},
            "science": {"name": "🔬 科学研究", "desc": "科学和研究动态"},
            "domestic": {"name": "🏠 国内新闻", "desc": "国内重要新闻"}
        }
        
        for category_key, news_list in news_data.items():
            if news_list:
                category_info = categories_info.get(category_key, {"name": category_key, "desc": "其他新闻"})
                
                email_html += f"""
            <div class="news-category">
                <h3>{category_info['name']}</h3>
                <p style="color: #7f8c8d; font-size: 0.9em; margin-bottom: 15px;">{category_info['desc']}</p>
"""
                
                for news in news_list[:2]:  # 每个类别最多显示2条
                    api_badge = f'<span class="api-badge api-{news["api"].lower()}">{news["api"]}</span>'
                    email_html += f"""
                <div class="news-item">
                    <h3>{api_badge} {news.get("title", "N/A")}</h3>
                    <div class="news-meta">
                        📅 来源: {news.get("source", "未知")} | 🕐 发布: {news.get("published_at", "N/A")}
                    </div>
                    <div class="news-content">
                        {news.get("content", "N/A")}
                    </div>
                </div>
"""
                
                email_html += """
            </div>
"""
        
        email_html += """
        </div>
        
        <div style="text-align: center; margin: 25px 0;">
            <h3>📥 下载完整报告</h3>
            <a href="file://{html_report}" class="download-link">🌐 查看HTML报告</a>
            <a href="file://{json_report}" class="download-link">📊 查看JSON数据</a>
        </div>
        
        <div class="footer">
            <p>🚀 由 news-search-aggregator-skill v1.0.0 生成</p>
            <p>📧 如有建议请联系开发者</p>
            <p>🔄 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
    </div>
</body>
</html>
        """
        
        return email_html
    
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
        print(f"📅 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 1. 生成最新新闻
        news_data, html_report, json_report = self.generate_latest_news()
        
        if not news_data:
            print("❌ 无法生成新闻")
            return False
        
        # 2. 创建邮件内容
        email_content = self.create_email_content(news_data, html_report)
        if not email_content:
            print("❌ 无法创建邮件内容")
            return False
        
        # 3. 发送邮件
        subject = f"📰 实时新闻汇总 - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        
        if self.send_email(subject, email_content):
            print("🎉 新闻邮件发送完成！")
            print(f"📄 HTML报告: {html_report}")
            print(f"📊 JSON报告: {json_report}")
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