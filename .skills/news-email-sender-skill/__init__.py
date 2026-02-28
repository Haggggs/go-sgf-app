"""
news-email-sender-skill - 新闻邮件发送技能
基于已验证的邮件发送功能，提供完整的新闻邮件发送服务

作者: VoiceBot
创建时间: 2026年2月11日
版本: 1.0.0
"""

import json
import os
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from pathlib import Path
import requests
from typing import List, Dict, Any, Optional, Union

class NewsEmailSenderSkill:
    """新闻邮件发送技能"""
    
    def __init__(self, config_path: Optional[str] = None):
        """
        初始化新闻邮件发送技能
        
        Args:
            config_path: 配置文件路径，默认为技能目录下的config.json
        """
        self.skill_dir = Path(__file__).parent
        self.workspace = Path("/Users/galthran2027/.openclaw/workspace")
        self.reports_dir = self.workspace / "reports"
        
        # 确保目录存在
        self.reports_dir.mkdir(exist_ok=True)
        
        # 加载配置
        self.config_path = config_path or (self.skill_dir / "config.json")
        self.config = self._load_config()
        
        # 初始化API配置
        self.smtp_config = self.config.get("smtp_settings", {})
        self.news_configs = self.config.get("news_settings", {})
        self.api_configs = self.config.get("api_settings", {})
        
    def _load_config(self) -> Dict[str, Any]:
        """加载配置文件"""
        try:
            if self.config_path.exists():
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"配置文件加载失败: {e}")
        
        # 返回默认配置
        return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """获取默认配置"""
        return {
            "smtp_settings": {
                "smtp_server": "smtp.gmail.com",
                "smtp_port": 587,
                "sender_email": "qrqrrqqe@gmail.com",
                "sender_password": "btyk xful jmmd olzk",
                "use_tls": True,
                "connection_timeout": 30,
                "retry_count": 3
            },
            "news_settings": {
                "max_news_per_category": 20,
                "deduplication": True,
                "language_filter": ["zh", "en"],
                "time_filter": "24h",
                "output_format": "html"
            },
            "api_settings": {
                "newsapi": {
                    "enabled": True,
                    "api_key": "509cf83cad714347a2c319ff227b16fe",
                    "base_url": "https://newsapi.org/v2",
                    "max_results": 10,
                    "timeout": 15,
                    "languages": ["zh", "en"]
                },
                "tavily": {
                    "enabled": True,
                    "api_key": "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",
                    "base_url": "https://api.tavily.ai/v1/search",
                    "max_results": 10,
                    "timeout": 15,
                    "domains": ["bbc.com", "reuters.com", "ap.org", "cnn.com", "theguardian.com"]
                }
            },
            "email_settings": {
                "default_subject": "📰 实时新闻汇总",
                "content_type": "multipart/alternative",
                "encoding": "utf-8",
                "auto_cleanup": True,
                "save_reports": True
            },
            "categories": {
                "international": {"name": "🌍 国际新闻", "keywords": ["国际", "world", "global", "international"]},
                "politics": {"name": "📰 政治新闻", "keywords": ["政治", "politics", "政府", "government", "policy"]},
                "tech": {"name": "💻 科技新闻", "keywords": ["科技", "tech", "technology", "AI", "digital", "computer"]},
                "business": {"name": "💼 商业财经", "keywords": ["商业", "business", "finance", "经济", "market", "stock"]},
                "sports": {"name": "⚽ 体育新闻", "keywords": ["体育", "sports", "足球", "篮球", "奥运", "game"]},
                "entertainment": {"name": "🎬 娱乐新闻", "keywords": ["娱乐", "entertainment", "电影", "music", "celebrity"]},
                "health": {"name": "🏥 健康医疗", "keywords": ["健康", "health", "医疗", "医学", "covid", "vaccine"]},
                "science": {"name": "🔬 科学研究", "keywords": ["科学", "science", "研究", "research", "discovery", "太空"]}
            }
        }
    
    def _save_config(self):
        """保存配置文件"""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"配置文件保存失败: {e}")
            return False
    
    def _test_smtp_connection(self) -> bool:
        """测试SMTP连接"""
        try:
            context = ssl.create_default_context()
            server = smtplib.SMTP(self.smtp_config["smtp_server"], self.smtp_config["smtp_port"])
            server.starttls(context=context)
            server.login(self.smtp_config["sender_email"], self.smtp_config["sender_password"])
            server.quit()
            return True
        except Exception as e:
            print(f"SMTP连接测试失败: {e}")
            return False
    
    def search_news_with_newsapi(self, query: str = "最新新闻", language: str = "zh", max_results: int = 10) -> List[Dict[str, Any]]:
        """使用NewsAPI搜索新闻"""
        print(f"🔍 使用NewsAPI搜索: {query}")
        
        config = self.api_configs["newsapi"]
        params = {
            "q": query,
            "language": language,
            "sortBy": "publishedAt",
            "pageSize": min(max_results, config.get("max_results", 10)),
            "apiKey": config["api_key"]
        }
        
        try:
            response = requests.get(
                f"{config['base_url']}/everything",
                params=params,
                timeout=config.get("timeout", 15)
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
    
    def search_news_with_tavily(self, query: str = "latest world news", max_results: int = 10) -> List[Dict[str, Any]]:
        """使用Tavily API搜索新闻"""
        print(f"🔍 使用Tavily搜索: {query}")
        
        config = self.api_configs["tavily"]
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {config['api_key']}"
        }
        
        data = {
            "query": query,
            "max_results": min(max_results, config.get("max_results", 10)),
            "search_depth": "advanced",
            "include_domains": config.get("domains", [])
        }
        
        try:
            response = requests.post(
                config["base_url"],
                headers=headers,
                json=data,
                timeout=config.get("timeout", 15)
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
    
    def categorize_news(self, news_items: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
        """根据标题和内容将新闻分类"""
        categories_config = self.config["categories"]
        news_data = {category: [] for category in categories_config.keys()}
        
        for news in news_items:
            title = news.get("title", "").lower()
            content = news.get("content", "").lower()
            text = title + " " + content
            
            category = "international"  # 默认分类
            
            for cat_name, cat_info in categories_config.items():
                if any(keyword in text for keyword in cat_info.get("keywords", [])):
                    category = cat_name
                    break
            
            news_data[category].append(news)
        
        return news_data
    
    def generate_email_html(self, news_data: Dict[str, List[Dict[str, Any]]], recipient_name: str = "用户") -> str:
        """生成HTML邮件内容"""
        categories_info = self.config["categories"]
        
        # 统计新闻数量
        total_news = sum(len(news) for news in news_data.values())
        
        # 提取重要新闻
        important_news = []
        for category, news_list in news_data.items():
            for news in news_list[:2]:  # 每个类别最多2条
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
        .greeting {{ font-size: 1.2em; color: #2c3e50; margin-bottom: 20px; text-align: center; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📰 实时新闻汇总</h1>
            <p>由 news-email-sender-skill 生成</p>
        </div>
        
        <div class="greeting">
            <p>亲爱的 {recipient_name}，您好！</p>
        </div>
        
        <div class="summary">
            <h2>📊 汇总概览</h2>
            <p><strong>发送时间:</strong> {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}</p>
            <p><strong>新闻总数:</strong> {total_news} 条</p>
            <p><strong>数据源:</strong> NewsAPI + Tavily</p>
            <p><strong>技能版本:</strong> news-email-sender-skill v1.0.0</p>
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
                
                email_html += f"""
            <div class="news-category">
                <h3>{category_info['name']}</h3>
                <p style="color: #7f8c8d; font-size: 0.9em; margin-bottom: 15px;">{category_info['desc']}</p>
"""
                
                for news in news_list:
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
                    <div style="margin-top: 10px;">
                        🔗 <a href="{news.get('url', '#')}" style="color: #3498db; text-decoration: none;" target="_blank">阅读原文</a>
                    </div>
                </div>
"""
                
                email_html += """
            </div>
"""
        
        email_html += """
        </div>
        
        <div class="footer">
            <p>🚀 由 news-email-sender-skill v1.0.0 自动生成</p>
            <p>📧 如有建议请联系开发者</p>
            <p>🔄 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
    </div>
</body>
</html>
        """
        
        return email_html
    
    def send_email(self, subject: str, html_content: str, to_email: str = "gc666666@sina.com", recipient_name: str = "用户") -> bool:
        """发送邮件"""
        print(f"📧 正在发送邮件到 {to_email}")
        
        # 测试SMTP连接
        if not self._test_smtp_connection():
            print("❌ SMTP连接测试失败，无法发送邮件")
            return False
        
        # 创建邮件对象
        msg = MIMEMultipart('alternative')
        msg['From'] = self.smtp_config["sender_email"]
        msg['To'] = to_email
        msg['Subject'] = subject
        
        # 添加HTML内容
        html_part = MIMEText(html_content, 'html', self.config["email_settings"]["encoding"])
        msg.attach(html_part)
        
        # 发送邮件
        for attempt in range(self.smtp_config.get("retry_count", 3)):
            try:
                # 连接SMTP服务器并发送邮件
                context = ssl.create_default_context()
                server = smtplib.SMTP(self.smtp_config["smtp_server"], self.smtp_config["smtp_port"])
                server.starttls(context=context)
                server.login(self.smtp_config["sender_email"], self.smtp_config["sender_password"])
                
                text = msg.as_string()
                server.sendmail(self.smtp_config["sender_email"], to_email, text)
                
                server.quit()
                print(f"✅ 邮件发送成功！")
                return True
                
            except Exception as e:
                print(f"❌ 邮件发送失败 (尝试 {attempt + 1}/{self.smtp_config.get('retry_count', 3)}): {e}")
                if attempt < self.smtp_config.get("retry_count", 3) - 1:
                    time.sleep(2)  # 等待2秒后重试
        
        return False
    
    def quick_send_news_email(self, query: str = "最新新闻", to_email: str = "gc666666@sina.com", recipient_name: str = "用户") -> bool:
        """快速发送新闻邮件"""
        print(f"🚀 快速发送新闻邮件...")
        
        try:
            # 1. 搜索新闻
            print("🔍 搜索新闻...")
            chinese_news = self.search_news_with_newsapi(query, "zh", 10)
            english_news = self.search_news_with_tavily("latest world news", 10)
            
            # 合并新闻
            all_news = chinese_news + english_news
            
            if not all_news:
                print("❌ 未找到新闻")
                return False
            
            # 2. 分类新闻
            print("📊 分类新闻...")
            news_data = self.categorize_news(all_news)
            
            # 3. 生成邮件内容
            print("📄 生成邮件内容...")
            html_content = self.generate_email_html(news_data, recipient_name)
            
            # 4. 发送邮件
            subject = f"📰 {self.config['email_settings']['default_subject']} - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
            
            if self.send_email(subject, html_content, to_email, recipient_name):
                print("🎉 新闻邮件发送完成！")
                return True
            else:
                print("❌ 邮件发送失败")
                return False
                
        except Exception as e:
            print(f"❌ 处理过程中发生错误: {e}")
            return False
    
    def get_skill_status(self) -> Dict[str, Any]:
        """获取技能状态"""
        return {
            "skill_name": "news-email-sender-skill",
            "version": "1.0.0",
            "smtp_connected": self._test_smtp_connection(),
            "newsapi_enabled": self.api_configs.get("newsapi", {}).get("enabled", False),
            "tavily_enabled": self.api_configs.get("tavily", {}).get("enabled", False),
            "config_loaded": bool(self.config),
            "skill_directory": str(self.skill_dir)
        }

# 使用示例
if __name__ == "__main__":
    # 创建技能实例
    skill = NewsEmailSenderSkill()
    
    # 显示技能状态
    print("=== 技能状态 ===")
    status = skill.get_skill_status()
    for key, value in status.items():
        print(f"{key}: {value}")
    
    # 快速发送新闻邮件
    print("\n=== 快速发送示例 ===")
    success = skill.quick_send_news_email("最新科技", "gc666666@sina.com", "用户")
    if success:
        print("✅ 邮件发送成功")
    else:
        print("❌ 邮件发送失败")