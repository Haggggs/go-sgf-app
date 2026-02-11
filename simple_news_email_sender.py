#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
简化版新闻邮件发送器 - 直接使用新闻搜索功能
"""

import json
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from pathlib import Path
import requests
import subprocess
import sys

class SimpleNewsEmailSender:
    """简化的新闻邮件生成器"""
    
    def __init__(self):
        self.workspace = "/Users/galthran2027/.openclaw/workspace"
        self.reports_dir = "/Users/galthran2027/.openclaw/workspace/reports"
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 邮件配置
        self.smtp_config = {
            "smtp_server": "smtp.gmail.com",
            "smtp_port": 587,
            "sender_email": "qrqrrqqe@gmail.com",
            "sender_password": "btyk xful jmmd olzk"
        }
        
        # API配置
        self.api_configs = {
            "newsapi": {
                "enabled": True,
                "api_key": "509cf83cad714347a2c319ff227b16fe",
                "base_url": "https://newsapi.org/v2",
                "max_results": 10,
                "timeout": 15
            },
            "tavily": {
                "enabled": True,
                "api_key": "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",
                "base_url": "https://api.tavily.ai/v1/search",
                "max_results": 10,
                "timeout": 15
            }
        }
    
    def search_news_with_newsapi(self, query="最新新闻", language="zh"):
        """使用NewsAPI搜索新闻"""
        print(f"🔍 使用NewsAPI搜索: {query}")
        
        config = self.api_configs["newsapi"]
        params = {
            "q": query,
            "language": language,
            "sortBy": "publishedAt",
            "pageSize": config["max_results"],
            "apiKey": config["api_key"]
        }
        
        try:
            response = requests.get(
                f"{config['base_url']}/everything",
                params=params,
                timeout=config["timeout"]
            )
            
            if response.status_code == 200:
                result = response.json()
                
                news_items = []
                for article in result.get("articles", []):
                    news_items.append({
                        "title": article.get("title", "N/A"),
                        "content": article.get("description", "N/A")[:200] + "...",
                        "url": article.get("url", "N/A"),
                        "source": article.get("source", {}).get("name", "未知"),
                        "published_at": article.get("publishedAt", "N/A"),
                        "api": "NewsAPI",
                        "language": language,
                        "category": "general",
                        "score": 8.0
                    })
                
                print(f"✅ NewsAPI返回 {len(news_items)} 个结果")
                return news_items
            else:
                print(f"❌ NewsAPI错误: {response.status_code}")
                return []
                
        except Exception as e:
            print(f"❌ NewsAPI异常: {e}")
            return []
    
    def search_news_with_tavily(self, query="最新新闻"):
        """使用Tavily API搜索新闻"""
        print(f"🔍 使用Tavily搜索: {query}")
        
        config = self.api_configs["tavily"]
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {config['api_key']}"
        }
        
        data = {
            "query": query,
            "max_results": config["max_results"],
            "search_depth": "advanced",
            "include_domains": ["bbc.com", "reuters.com", "ap.org", "cnn.com", "theguardian.com"]
        }
        
        try:
            response = requests.post(
                config["base_url"],
                headers=headers,
                json=data,
                timeout=config["timeout"]
            )
            
            if response.status_code == 200:
                result = response.json()
                
                news_items = []
                for item in result.get("results", []):
                    news_items.append({
                        "title": item.get("title", "N/A"),
                        "content": item.get("content", "N/A")[:200] + "...",
                        "url": item.get("url", "N/A"),
                        "source": item.get("domain", "未知"),
                        "published_at": "N/A",
                        "api": "Tavily",
                        "language": "en",
                        "category": "general",
                        "score": item.get("score", 5.0)
                    })
                
                print(f"✅ Tavily返回 {len(news_items)} 个结果")
                return news_items
            else:
                print(f"❌ Tavily错误: {response.status_code}")
                return []
                
        except Exception as e:
            print(f"❌ Tavily异常: {e}")
            return []
    
    def categorize_news(self, news_items):
        """根据标题和内容将新闻分类"""
        categories = {
            "tech": ["tech", "technology", "科技", "AI", "digital", "computer"],
            "business": ["business", "经济", "金融", "market", "stock", "trade"],
            "politics": ["politics", "政治", "政府", "policy", "选举", "government"],
            "sports": ["sports", "体育", "足球", "篮球", "奥运", "game"],
            "entertainment": ["entertainment", "娱乐", "电影", "music", "celebrity"],
            "health": ["health", "健康", "医疗", "医学", "covid", "vaccine"],
            "science": ["science", "科学", "研究", "research", "discovery", "太空"],
            "international": ["international", "国际", "world", "global", "international"]
        }
        
        news_data = {category: [] for category in categories.keys()}
        
        for news in news_items:
            title = news.get("title", "").lower()
            content = news.get("content", "").lower()
            text = title + " " + content
            
            category = "international"  # 默认分类
            
            for cat_name, keywords in categories.items():
                if any(keyword in text for keyword in keywords):
                    category = cat_name
                    break
            
            news_data[category].append(news)
        
        return news_data
    
    def generate_news_report(self, news_data):
        """生成HTML新闻报告"""
        categories_info = {
            "international": {"name": "🌍 国际新闻", "desc": "全球重要新闻"},
            "politics": {"name": "📰 政治新闻", "desc": "政治和政策动态"},
            "tech": {"name": "💻 科技新闻", "desc": "科技和创新资讯"},
            "business": {"name": "💼 商业财经", "desc": "商业和经济动态"},
            "sports": {"name": "⚽ 体育新闻", "desc": "体育赛事和动态"},
            "entertainment": {"name": "🎬 娱乐新闻", "desc": "娱乐和影视资讯"},
            "health": {"name": "🏥 健康医疗", "desc": "健康和医疗资讯"},
            "science": {"name": "🔬 科学研究", "desc": "科学和研究动态"}
        }
        
        total_news = sum(len(news) for news in news_data.values())
        
        html_template = f"""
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
        .news-category {{ margin-bottom: 25px; }}
        .news-category h3 {{ color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; margin-bottom: 15px; }}
        .news-item {{ background: #fff; border: 1px solid #e0e0e0; border-radius: 8px; padding: 15px; margin-bottom: 15px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }}
        .news-item h3 {{ color: #2c3e50; margin-bottom: 10px; font-size: 1.1em; }}
        .news-meta {{ color: #7f8c8d; font-size: 0.85em; margin-bottom: 10px; }}
        .news-content {{ color: #2c3e50; line-height: 1.6; }}
        .api-badge {{ display: inline-block; padding: 2px 6px; border-radius: 3px; font-size: 0.75em; margin-left: 5px; }}
        .api-newsapi {{ background: #f39c12; color: white; }}
        .api-tavily {{ background: #9b59b6; color: white; }}
        .footer {{ text-align: center; margin-top: 30px; padding-top: 20px; border-top: 1px solid #ddd; color: #7f8c8d; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📰 实时新闻汇总</h1>
            <p>由多源新闻搜索系统生成</p>
        </div>
        
        <div class="summary">
            <h2>📊 汇总概览</h2>
            <p><strong>发送时间:</strong> {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}</p>
            <p><strong>新闻总数:</strong> {total_news} 条</p>
            <p><strong>数据源:</strong> NewsAPI + Tavily</p>
            <p><strong>覆盖范围:</strong> 全球重要新闻</p>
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
        
        <div class="news-section">
"""
        
        # 添加分类新闻
        for category_key, news_list in news_data.items():
            if news_list:
                category_info = categories_info.get(category_key, {"name": category_key, "desc": "其他新闻"})
                
                html_template += f"""
            <div class="news-category">
                <h3>{category_info['name']}</h3>
                <p style="color: #7f8c8d; font-size: 0.9em; margin-bottom: 15px;">{category_info['desc']}</p>
"""
                
                for news in news_list:
                    api_badge = f'<span class="api-badge api-{news["api"].lower()}">{news["api"]}</span>'
                    html_template += f"""
                <div class="news-item">
                    <h3>{api_badge} {news.get("title", "N/A")}</h3>
                    <div class="news-meta">
                        📅 来源: {news.get("source", "未知")} | 🕐 发布: {news.get("published_at", "N/A")}
                    </div>
                    <div class="news-content">
                        {news.get("content", "N/A")}
                    </div>
                    <div style="margin-top: 10px;">
                        🔗 <a href="{news.get('url', '#')}" style="color: #3498db; text-decoration: none;" target="_blank">阅读原文</a>
                    </div>
                </div>
"""
                
                html_template += """
            </div>
"""
        
        html_template += """
        </div>
        
        <div class="footer">
            <p>🚀 由多源新闻搜索系统生成</p>
            <p>📧 如有建议请联系开发者</p>
            <p>🔄 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
    </div>
</body>
</html>
"""
        
        return html_template
    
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
        
        try:
            # 1. 搜索新闻
            print("🔍 搜索最新新闻...")
            
            # 使用NewsAPI搜索中文新闻
            chinese_news = self.search_news_with_newsapi("最新新闻", "zh")
            
            # 使用Tavily搜索英文新闻
            english_news = self.search_news_with_tavily("latest world news")
            
            # 合并新闻
            all_news = chinese_news + english_news
            
            if not all_news:
                print("❌ 未找到新闻")
                return False
            
            # 2. 分类新闻
            print("📊 分类新闻...")
            news_data = self.categorize_news(all_news)
            
            # 3. 生成报告
            print("📄 生成新闻报告...")
            html_content = self.generate_news_report(news_data)
            
            # 4. 发送邮件
            subject = f"📰 实时新闻汇总 - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
            
            if self.send_email(subject, html_content):
                print("🎉 新闻邮件发送完成！")
                
                # 统计结果
                total_news = sum(len(news) for news in news_data.values())
                print(f"📊 总新闻数: {total_news}")
                
                for category, news_list in news_data.items():
                    if news_list:
                        print(f"   {category}: {len(news_list)} 条")
                
                return True
            else:
                print("❌ 邮件发送失败")
                return False
                
        except Exception as e:
            print(f"❌ 处理过程中发生错误: {e}")
            import traceback
            traceback.print_exc()
            return False

def main():
    """主函数"""
    print("📰 简化新闻邮件生成器")
    print("=" * 40)
    
    email_sender = SimpleNewsEmailSender()
    
    # 生成并发送新闻邮件
    success = email_sender.generate_and_send_news_email()
    
    if success:
        print("✅ 新闻邮件发送成功！")
    else:
        print("❌ 新闻邮件发送失败！")

if __name__ == "__main__":
    main()