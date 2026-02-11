"""
news-search-aggregator-skill - 多源新闻搜索聚合技能
整合多个API源提供实时、多源、多语言的新闻搜索和汇总功能

作者: VoiceBot
创建时间: 2026年2月11日
版本: 1.0.0
"""

import json
import os
import requests
import time
from datetime import datetime, timedelta
from pathlib import Path
import subprocess
import sys
from typing import List, Dict, Any, Optional

class NewsSearchAggregatorSkill:
    """多源新闻搜索聚合技能"""
    
    def __init__(self, config_path: Optional[str] = None):
        """
        初始化新闻搜索聚合技能
        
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
            "api_settings": {
                "newsapi": {
                    "enabled": True,
                    "api_key": "509cf83cad714347a2c319ff227b16fe",
                    "base_url": "https://newsapi.org/v2",
                    "max_results": 10,
                    "timeout": 15,
                    "languages": ["zh", "en"],
                    "categories": ["general", "technology", "business", "science", "sports", "entertainment", "health"]
                },
                "tavily": {
                    "enabled": True,
                    "api_key": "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",
                    "base_url": "https://api.tavily.ai/v1/search",
                    "max_results": 10,
                    "timeout": 15,
                    "domains": ["bbc.com", "reuters.com", "ap.org", "cnn.com", "theguardian.com", "nytimes.com"]
                },
                "exa": {
                    "enabled": True,
                    "script_path": "/Users/galthran2027/.agents/skills/exa-search/exa-api.cjs",
                    "max_results": 10,
                    "timeout": 30,
                    "categories": ["news", "research", "general"]
                }
            },
            "system_settings": {
                "max_news_per_category": 20,
                "deduplication": True,
                "language_filter": ["zh", "en"],
                "time_filter": "24h",
                "output_formats": ["html", "json"],
                "save_directory": "/Users/galthran2027/.openclaw/workspace/reports"
            },
            "news_categories": {
                "international": {"name": "国际新闻", "keywords": ["国际", "world", "global", "international"]},
                "domestic": {"name": "国内新闻", "keywords": ["国内", "china", "国家", "local"]},
                "tech": {"name": "科技新闻", "keywords": ["科技", "tech", "technology", "AI", "digital", "computer"]},
                "business": {"name": "商业财经", "keywords": ["商业", "business", "finance", "经济", "market", "stock"]},
                "sports": {"name": "体育新闻", "keywords": ["体育", "sports", "足球", "篮球", "奥运", "game"]},
                "entertainment": {"name": "娱乐新闻", "keywords": ["娱乐", "entertainment", "电影", "music", "celebrity"]},
                "health": {"name": "健康医疗", "keywords": ["健康", "health", "医疗", "医学", "covid", "vaccine"]},
                "science": {"name": "科学研究", "keywords": ["科学", "science", "研究", "research", "discovery", "太空"]},
                "politics": {"name": "政治新闻", "keywords": ["政治", "politics", "政府", "government", "政策", "选举"]}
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
    
    def search_news(self, query: str = "最新新闻", category: str = "general", language: str = "zh", max_results: int = 10) -> List[Dict[str, Any]]:
        """
        搜索新闻
        
        Args:
            query: 搜索关键词
            category: 新闻分类
            language: 语言
            max_results: 最大结果数
            
        Returns:
            新闻列表
        """
        print(f"🔍 开始搜索新闻: {query}")
        
        all_news = []
        
        # 使用NewsAPI搜索
        if self.api_configs.get("newsapi", {}).get("enabled", False):
            newsapi_news = self._search_with_newsapi(query, category, language, max_results)
            all_news.extend(newsapi_news)
        
        # 使用Tavily搜索
        if self.api_configs.get("tavily", {}).get("enabled", False):
            tavily_news = self._search_with_tavily(query, max_results)
            all_news.extend(tavily_news)
        
        # 使用exa-search搜索
        if self.api_configs.get("exa", {}).get("enabled", False):
            exa_news = self._search_with_exa(query, max_results)
            all_news.extend(exa_news)
        
        # 去重
        if self.config["system_settings"]["deduplication"]:
            all_news = self._deduplicate_news(all_news)
        
        # 分类
        categorized_news = self._categorize_news(all_news)
        
        print(f"✅ 搜索完成，共找到 {len(all_news)} 条新闻")
        return categorized_news
    
    def _search_with_newsapi(self, query: str, category: str, language: str, max_results: int) -> List[Dict[str, Any]]:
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
        
        if category != "general":
            params["category"] = category
        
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
                        "category": category,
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
    
    def _search_with_tavily(self, query: str, max_results: int) -> List[Dict[str, Any]]:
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
    
    def _search_with_exa(self, query: str, max_results: int) -> List[Dict[str, Any]]:
        """使用exa-search API搜索新闻"""
        print(f"🔍 使用exa-search搜索: {query}")
        
        config = self.api_configs["exa"]
        
        try:
            search_cmd = [
                "node", config["script_path"], "search",
                f'{{"query": "{query}", "numResults": {min(max_results, config.get("max_results", 10))}, "category": "news"}}'
            ]
            
            result = subprocess.run(
                search_cmd,
                capture_output=True,
                text=True,
                timeout=config.get("timeout", 30)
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
                        "score": 7.0
                    })
                
                print(f"✅ exa-search返回 {len(news_items)} 个结果")
                return news_items
            else:
                print(f"❌ exa-search错误: {result.stderr}")
                return []
                
        except Exception as e:
            print(f"❌ exa-search异常: {e}")
            return []
    
    def _deduplicate_news(self, all_news: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """去除重复新闻"""
        seen_urls = set()
        unique_news = []
        
        for news in all_news:
            url = news.get("url", "")
            if url not in seen_urls:
                seen_urls.add(url)
                unique_news.append(news)
        
        print(f"🔄 去重完成，从 {len(all_news)} 条减少到 {len(unique_news)} 条")
        return unique_news
    
    def _categorize_news(self, all_news: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
        """将新闻分类"""
        categories_config = self.config["news_categories"]
        news_data = {category: [] for category in categories_config.keys()}
        
        for news in all_news:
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
    
    def generate_report(self, news_data: Dict[str, List[Dict[str, Any]]], format_type: str = "html") -> str:
        """
        生成报告
        
        Args:
            news_data: 新闻数据
            format_type: 输出格式 (html, json)
            
        Returns:
            报告文件路径
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if format_type == "html":
            return self._generate_html_report(news_data, timestamp)
        elif format_type == "json":
            return self._generate_json_report(news_data, timestamp)
        else:
            raise ValueError(f"不支持的格式: {format_type}")
    
    def _generate_html_report(self, news_data: Dict[str, List[Dict[str, Any]]], timestamp: str) -> str:
        """生成HTML报告"""
        categories_config = self.config["news_categories"]
        
        html_template = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>实时新闻汇总 - {datetime.now().strftime('%Y-%m-%d %H:%M')}</title>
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
        <h1>📰 实时新闻汇总系统</h1>
        
        <div class="summary">
            <h2>📊 汇总概览</h2>
            <p><strong>更新时间:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M')}</p>
            <p><strong>总新闻数:</strong> {sum(len(news) for news in news_data.values())}</p>
            <p><strong>数据源:</strong> NewsAPI, Tavily, exa-search</p>
            <p><strong>覆盖语言:</strong> 中文, 英文</p>
        </div>
"""
        
        # 添加分类新闻
        for category_key, category_news in news_data.items():
            category_info = categories_config.get(category_key, {"name": category_key})
            category_name = category_info.get("name", category_key)
            
            html_template += f"""
        <div class="category">
            <h2>{self._get_category_emoji(category_key)} {category_name}</h2>
"""
            
            if category_news:
                for news in category_news:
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
                <div>
                    🔗 <a href="{news.get('url', '#')}" class="news-link" target="_blank">阅读原文</a>
                </div>
            </div>
"""
            else:
                html_template += """
            <div class="news-item">
                <h3>📝 暂无新闻</h3>
                <p>该分类暂无相关新闻，请稍后再试。</p>
            </div>
"""
            
            html_template += """
        </div>
"""
        
        html_template += """
        <div class="footer">
            <p>🚀 由多源新闻搜索聚合技能生成</p>
            <p>📧 如有建议请联系开发者</p>
        </div>
    </div>
</body>
</html>
"""
        
        filename = f"{self.reports_dir}/news_report_{timestamp}.html"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(html_template)
        
        return filename
    
    def _generate_json_report(self, news_data: Dict[str, List[Dict[str, Any]]], timestamp: str) -> str:
        """生成JSON报告"""
        json_data = {
            "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "total_news": sum(len(news) for news in news_data.values()),
            "news_by_category": news_data,
            "api_sources": list(set(news["api"] for news_list in news_data.values() for news in news_list))
        }
        
        filename = f"{self.reports_dir}/news_report_{timestamp}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(json_data, f, ensure_ascii=False, indent=2)
        
        return filename
    
    def _get_category_emoji(self, category: str) -> str:
        """获取分类对应的emoji"""
        emoji_map = {
            "international": "🌍",
            "domestic": "🏠",
            "tech": "💻",
            "business": "💼",
            "sports": "⚽",
            "entertainment": "🎬",
            "health": "🏥",
            "science": "🔬",
            "politics": "📰"
        }
        return emoji_map.get(category, "📰")
    
    def quick_search(self, query: str = "最新新闻", max_results: int = 10) -> str:
        """快速搜索并生成报告"""
        news_data = self.search_news(query, max_results=max_results)
        return self.generate_report(news_data, "html")
    
    def get_api_status(self) -> Dict[str, Dict[str, Any]]:
        """获取API状态"""
        status = {}
        
        for api_name, api_config in self.api_configs.items():
            status[api_name] = {
                "enabled": api_config.get("enabled", False),
                "max_results": api_config.get("max_results", 0),
                "config_loaded": bool(api_config)
            }
        
        return status
    
    def enable_api(self, api_name: str) -> bool:
        """启用指定API"""
        if api_name in self.api_configs:
            self.api_configs[api_name]["enabled"] = True
            self._save_config()
            print(f"✅ {api_name} 已启用")
            return True
        else:
            print(f"❌ API {api_name} 不存在")
            return False
    
    def disable_api(self, api_name: str) -> bool:
        """禁用指定API"""
        if api_name in self.api_configs:
            self.api_configs[api_name]["enabled"] = False
            self._save_config()
            print(f"✅ {api_name} 已禁用")
            return True
        else:
            print(f"❌ API {api_name} 不存在")
            return False

# 使用示例
if __name__ == "__main__":
    # 创建技能实例
    skill = NewsSearchAggregatorSkill()
    
    # 快速搜索
    print("=== 快速搜索示例 ===")
    report_file = skill.quick_search("AI技术", 5)
    print(f"报告已生成: {report_file}")
    
    # 获取API状态
    print("\n=== API状态 ===")
    status = skill.get_api_status()
    for api_name, api_status in status.items():
        print(f"{api_name}: {'启用' if api_status['enabled'] else '禁用'}")
    
    # 详细搜索
    print("\n=== 详细搜索示例 ===")
    news_data = skill.search_news("科技新闻", "tech", "zh", 8)
    for category, news_list in news_data.items():
        print(f"{category}: {len(news_list)} 条新闻")