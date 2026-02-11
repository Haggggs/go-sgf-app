#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
实时新闻汇总系统 v2.0
整合多个API源提供实时、多源、多语言的新闻搜索和汇总功能
支持NewsAPI、exa-search、Tavily等多个新闻搜索源
"""

import json
import os
import requests
import time
from datetime import datetime, timedelta
from pathlib import Path
import subprocess
import sys

class RealTimeNewsSystem:
    """实时新闻汇总系统"""
    
    def __init__(self):
        self.date = datetime.now().strftime("%Y年%m月%d日 %H:%M")
        self.news_data = {
            "international": [],
            "domestic": [],
            "politics": [],
            "tech": [],
            "business": [],
            "sports": [],
            "entertainment": [],
            "health": [],
            "science": []
        }
        self.api_configs = self._load_api_configs()
        self.total_results = 0
        
    def _load_api_configs(self):
        """加载API配置"""
        return {
            "newsapi": {
                "enabled": True,
                "api_key": "509cf83cad714347a2c319ff227b16fe",
                "base_url": "https://newsapi.org/v2",
                "max_results": 10
            },
            "tavily": {
                "enabled": True,
                "api_key": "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",
                "base_url": "https://api.tavily.ai/v1/search",
                "max_results": 10
            },
            "exa": {
                "enabled": True,
                "script_path": "/Users/galthran2027/.agents/skills/exa-search/exa-api.cjs",
                "max_results": 10
            }
        }
    
    def search_news_with_newsapi(self, query="最新新闻", category="general", language="zh"):
        """使用NewsAPI搜索新闻"""
        if not self.api_configs["newsapi"]["enabled"]:
            return []
            
        print(f"🔍 使用NewsAPI搜索: {query}")
        
        config = self.api_configs["newsapi"]
        params = {
            "q": query,
            "language": language,
            "sortBy": "publishedAt",
            "pageSize": config["max_results"],
            "apiKey": config["api_key"]
        }
        
        # 如果指定了类别，添加到搜索条件
        if category != "general":
            params["category"] = category
        
        try:
            response = requests.get(
                f"{config['base_url']}/everything",
                params=params,
                timeout=15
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
                        "category": category,
                        "score": 8.0  # NewsAPI一般给较高分数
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
        if not self.api_configs["tavily"]["enabled"]:
            return []
            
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
            "include_domains": ["bbc.com", "reuters.com", "ap.org", " cnn.com", "theguardian.com"]
        }
        
        try:
            response = requests.post(
                config["base_url"],
                headers=headers,
                json=data,
                timeout=15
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
                        "published_at": "N/A",  # Tavily不提供发布时间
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
    
    def search_news_with_exa(self, query="最新新闻"):
        """使用exa-search API搜索新闻"""
        if not self.api_configs["exa"]["enabled"]:
            return []
            
        print(f"🔍 使用exa-search搜索: {query}")
        
        config = self.api_configs["exa"]
        
        try:
            # 使用exa-search脚本
            search_cmd = [
                "node", config["script_path"], "search",
                f'{{"query": "{query}", "numResults": {config["max_results"]}, "category": "news"}}'
            ]
            
            result = subprocess.run(
                search_cmd,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                exa_result = json.loads(result.stdout)
                news_items = []
                
                for item in exa_result.get("results", []):
                    news_items.append({
                        "title": item.get("title", "N/A"),
                        "content": item.get("content", "N/A")[:200] + "...",
                        "url": item.get("url", "N/A"),
                        "source": item.get("domain", "未知"),
                        "published_at": item.get("publishedDate", "N/A"),
                        "api": "exa-search",
                        "language": "auto",
                        "category": "news",
                        "score": 7.0  # exa-search默认分数
                    })
                
                print(f"✅ exa-search返回 {len(news_items)} 个结果")
                return news_items
            else:
                print(f"❌ exa-search错误: {result.stderr}")
                return []
                
        except Exception as e:
            print(f"❌ exa-search异常: {e}")
            return []
    
    def categorize_news(self, news_item):
        """根据标题和内容将新闻分类"""
        title = news_item.get("title", "").lower()
        content = news_item.get("content", "").lower()
        text = title + " " + content
        
        categories = {
            "tech": ["tech", "technology", "科技", "人工智能", "AI", "计算机", "digital", "software"],
            "politics": ["politics", "政治", "政府", "policy", "选举", "government", "国家"],
            "business": ["business", "经济", "金融", "market", "stock", "贸易", "economy"],
            "sports": ["sports", "体育", "足球", "篮球", "奥运", "game", "athlete"],
            "entertainment": ["entertainment", "娱乐", "电影", "音乐", "celebrity", "影视"],
            "health": ["health", "健康", "医疗", "医学", "covid", "疫苗", "hospital"],
            "science": ["science", "科学", "研究", "research", "discovery", "太空"]
        }
        
        for category, keywords in categories.items():
            if any(keyword in text for keyword in keywords):
                return category
        
        return "international"
    
    def deduplicate_news(self, all_news):
        """去除重复新闻"""
        seen_urls = set()
        unique_news = []
        
        for news in all_news:
            url = news.get("url", "")
            if url not in seen_urls:
                seen_urls.add(url)
                unique_news.append(news)
        
        return unique_news
    
    def generate_comprehensive_news_summary(self):
        """生成全面的新闻汇总"""
        print("🚀 开始生成实时新闻汇总...")
        print(f"🕒 执行时间: {self.date}")
        print("=" * 80)
        
        all_news = []
        
        # 1. 使用NewsAPI搜索中文新闻
        print("\n🇨🇳 中文新闻搜索 (NewsAPI)")
        chinese_news = self.search_news_with_newsapi("最新新闻", "general", "zh")
        for news in chinese_news:
            category = self.categorize_news(news)
            news["category"] = category
            self.news_data[category].append(news)
            all_news.append(news)
        
        # 2. 使用NewsAPI搜索英文新闻
        print("\n🇺🇸 英文新闻搜索 (NewsAPI)")
        english_news = self.search_news_with_newsapi("latest news", "general", "en")
        for news in english_news:
            category = self.categorize_news(news)
            news["category"] = category
            self.news_data[category].append(news)
            all_news.append(news)
        
        # 3. 使用Tavily搜索新闻
        print("\n🔍 深度新闻搜索 (Tavily)")
        tavily_news = self.search_news_with_tavily("latest world news technology politics")
        for news in tavily_news:
            category = self.categorize_news(news)
            news["category"] = category
            self.news_data[category].append(news)
            all_news.append(news)
        
        # 4. 使用exa-search搜索
        print("\n🌐 语义新闻搜索 (exa-search)")
        exa_news = self.search_news_with_exa("current events breaking news")
        for news in exa_news:
            category = self.categorize_news(news)
            news["category"] = category
            self.news_data[category].append(news)
            all_news.append(news)
        
        # 5. 去重
        print(f"\n🔄 新闻去重...")
        all_news = self.deduplicate_news(all_news)
        self.total_results = len(all_news)
        
        # 6. 统计各个分类的新闻数量
        print(f"\n📊 新闻分类统计:")
        category_counts = {}
        for news in all_news:
            category = news.get("category", "unknown")
            category_counts[category] = category_counts.get(category, 0) + 1
        
        for category, count in sorted(category_counts.items()):
            print(f"   {category}: {count} 条")
        
        print(f"\n🎉 新闻汇总完成!")
        print(f"   📥 总新闻数: {self.total_results}")
        print(f"   🕒 更新时间: {datetime.now().strftime('%H:%M:%S')}")
        
        return all_news
    
    def generate_html_report(self, all_news):
        """生成HTML格式的新闻报告"""
        html_template = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>实时新闻汇总 - {self.date}</title>
    <style>
        body {{ font-family: 'Microsoft YaHei', sans-serif; margin: 20px; background-color: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #2c3e50; text-align: center; border-bottom: 3px solid #3498db; padding-bottom: 10px; }}
        .summary {{ background: #ecf0f1; padding: 15px; border-radius: 5px; margin-bottom: 20px; }}
        .category {{ margin-bottom: 25px; }}
        .category h2 {{ color: #2980b9; border-left: 4px solid #3498db; padding-left: 10px; }}
        .news-item {{ background: #fff; border: 1px solid #ddd; border-radius: 5px; padding: 15px; margin-bottom: 15px; }}
        .news-item h3 {{ color: #34495e; margin-bottom: 10px; }}
        .news-meta {{ color: #7f8c8d; font-size: 0.9em; margin-bottom: 10px; }}
        .news-content {{ color: #2c3e50; line-height: 1.6; }}
        .news-link {{ color: #3498db; text-decoration: none; }}
        .news-link:hover {{ text-decoration: underline; }}
        .api-badge {{ display: inline-block; padding: 2px 8px; border-radius: 3px; font-size: 0.8em; margin-right: 5px; }}
        .api-newsapi {{ background: #f39c12; color: white; }}
        .api-tavily {{ background: #9b59b6; color: white; }}
        .api-exa {{ background: #27ae60; color: white; }}
        .footer {{ text-align: center; margin-top: 30px; padding-top: 20px; border-top: 1px solid #ddd; color: #7f8c8d; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📰 实时新闻汇总系统 v2.0</h1>
        
        <div class="summary">
            <h2>📊 汇总概览</h2>
            <p><strong>更新时间:</strong> {self.date}</p>
            <p><strong>总新闻数:</strong> {self.total_results}</p>
            <p><strong>数据源:</strong> NewsAPI, Tavily, exa-search</p>
            <p><strong>覆盖语言:</strong> 中文, 英文</p>
        </div>
        
        <div class="category">
            <h2>🌍 国际新闻</h2>
            {''.join([self._generate_news_html(news) for news in self.news_data.get("international", [])])}
            {self._generate_category_placeholder("international")}
        </div>
        
        <div class="category">
            <h2>🏠 国内新闻</h2>
            {''.join([self._generate_news_html(news) for news in self.news_data.get("domestic", [])])}
            {self._generate_category_placeholder("domestic")}
        </div>
        
        <div class="category">
            <h2>💻 科技新闻</h2>
            {''.join([self._generate_news_html(news) for news in self.news_data.get("tech", [])])}
            {self._generate_category_placeholder("tech")}
        </div>
        
        <div class="category">
            <h2>💼 商业财经</h2>
            {''.join([self._generate_news_html(news) for news in self.news_data.get("business", [])])}
            {self._generate_category_placeholder("business")}
        </div>
        
        <div class="category">
            <h2>⚽ 体育新闻</h2>
            {''.join([self._generate_news_html(news) for news in self.news_data.get("sports", [])])}
            {self._generate_category_placeholder("sports")}
        </div>
        
        <div class="category">
            <h2>🎬 娱乐新闻</h2>
            {''.join([self._generate_news_html(news) for news in self.news_data.get("entertainment", [])])}
            {self._generate_category_placeholder("entertainment")}
        </div>
        
        <div class="category">
            <h2>🏥 健康医疗</h2>
            {''.join([self._generate_news_html(news) for news in self.news_data.get("health", [])])}
            {self._generate_category_placeholder("health")}
        </div>
        
        <div class="category">
            <h2>🔬 科学研究</h2>
            {''.join([self._generate_news_html(news) for news in self.news_data.get("science", [])])}
            {self._generate_category_placeholder("science")}
        </div>
        
        <div class="category">
            <h2>📰 政治新闻</h2>
            {''.join([self._generate_news_html(news) for news in self.news_data.get("politics", [])])}
            {self._generate_category_placeholder("politics")}
        </div>
        
        <div class="footer">
            <p>🚀 由实时新闻汇总系统 v2.0 生成 | 整合多个API源提供最新资讯</p>
            <p>📧 如有建议请联系开发者</p>
        </div>
    </div>
</body>
</html>
        """
        
        return html_template
    
    def _generate_news_html(self, news):
        """生成单个新闻的HTML"""
        api_badge = f'<span class="api-badge api-{news["api"].lower()}">{news["api"]}</span>'
        return f"""
        <div class="news-item">
            <h3>{api_badge} {news.get("title", "N/A")}</h3>
            <div class="news-meta">
                📅 来源: {news.get("source", "未知")} | 🕐 发布: {news.get("published_at", "N/A")}
            </div>
            <div class="news-content">
                {news.get("content", "N/A")}
            </div>
            <div>
                🔗 <a href="{news.get('url', '#')}" class="news-link" target="_blank">阅读原文</a>
            </div>
        </div>
        """
    
    def _generate_category_placeholder(self, category):
        """生成分类占位符"""
        if category in self.news_data and len(self.news_data[category]) > 0:
            return ""
        return """
        <div class="news-item">
            <h3>📝 暂无新闻</h3>
            <p>该分类暂无相关新闻，请稍后再试。</p>
        </div>
        """
    
    def save_report(self, all_news, format_type="html"):
        """保存报告文件"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if format_type == "html":
            html_content = self.generate_html_report(all_news)
            filename = f"/Users/galthran2027/.openclaw/workspace/reports/real_time_news_report_{timestamp}.html"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(html_content)
            return filename
        
        elif format_type == "json":
            json_data = {
                "timestamp": self.date,
                "total_results": self.total_results,
                "news_by_category": self.news_data,
                "raw_news": all_news
            }
            filename = f"/Users/galthran2027/.openclaw/workspace/reports/real_time_news_report_{timestamp}.json"
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(json_data, f, ensure_ascii=False, indent=2)
            return filename
        
        return None
    
    def run_auto_update(self, interval_minutes=30):
        """自动更新新闻"""
        print(f"⚙️ 启动自动更新模式，间隔: {interval_minutes} 分钟")
        
        try:
            while True:
                print(f"\n🔄 开始更新新闻 {datetime.now().strftime('%H:%M:%S')}")
                
                # 生成新闻汇总
                all_news = self.generate_comprehensive_news_summary()
                
                # 保存报告
                html_file = self.save_report(all_news, "html")
                json_file = self.save_report(all_news, "json")
                
                print(f"📄 报告已保存:")
                print(f"   HTML: {html_file}")
                print(f"   JSON: {json_file}")
                
                print(f"⏰ {interval_minutes} 分钟后自动更新...")
                time.sleep(interval_minutes * 60)
                
        except KeyboardInterrupt:
            print(f"\n👋 自动更新已停止")
            return all_news

def main():
    """主函数"""
    print("🚀 实时新闻汇总系统 v2.0")
    print("=" * 80)
    
    # 创建新闻系统实例
    news_system = RealTimeNewsSystem()
    
    # 生成新闻汇总
    all_news = news_system.generate_comprehensive_news_summary()
    
    # 保存报告
    html_file = news_system.save_report(all_news, "html")
    json_file = news_system.save_report(all_news, "json")
    
    print(f"\n📄 新闻报告已生成:")
    print(f"   🌐 HTML报告: {html_file}")
    print(f"   📊 JSON数据: {json_file}")
    
    # 询问是否启动自动更新模式
    choice = input("\n🤔 是否启动自动更新模式? (y/N): ").strip().lower()
    if choice == 'y':
        interval = input("🕐 设置更新间隔(分钟，默认30): ").strip()
        interval = int(interval) if interval.isdigit() else 30
        news_system.run_auto_update(interval)
    
    return all_news

if __name__ == "__main__":
    main()