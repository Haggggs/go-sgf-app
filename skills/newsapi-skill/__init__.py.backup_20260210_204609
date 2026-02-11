"""
NewsAPI Skill

基于 NewsAPI 的高级新闻搜索技能
提供实时新闻获取、分类和推送功能
"""

import os
import sys
import json
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
import requests

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class NewsAPISkill:
    """
    NewsAPI 搜索技能
    
    提供强大的新闻搜索功能，支持实时新闻获取、分类、过滤和推送
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """初始化技能"""
        # 默认配置
        self.default_config = {
            "api_key": None,                    # NewsAPI API密钥
            "max_results": 10,                  # 最大结果数
            "language": "zh",                   # 新闻语言
            "country": "cn",                    # 国家/地区
            "sort_by": "publishedAt",           # 排序方式
            "from_date": None,                  # 开始日期
            "to_date": None,                    # 结束日期
            "sources": None,                    # 新闻来源
            "domains": None,                   # 域名过滤
            "exclude_domains": None,            # 排除域名
            "q": None,                          # 查询关键词
            "page_size": 20,                    # 分页大小
            "timeout": 10,                      # 请求超时时间
        }
        
        # 合并配置
        self.config = {**self.default_config, **(config or {})}
        
        # 检查API密钥
        if not self.config["api_key"]:
            # 尝试从环境变量获取
            self.config["api_key"] = os.getenv("NEWSAPI_API_KEY")
            if not self.config["api_key"]:
                raise ValueError("NewsAPI API key is required. Set NEWSAPI_API_KEY environment variable or pass in config.")
        
        # 技能信息
        self.name = "NewsAPI Search"
        self.version = "1.0.0"
        
        # API基础URL
        self.base_url = "https://newsapi.org/v2"
        
        # 测试API连接
        self._test_connection()
    
    def _test_connection(self):
        """测试API连接"""
        try:
            # 发送测试请求
            result = self.get_top_headlines(max_results=1)
            if result["success"]:
                logger.info(f"✅ NewsAPI 连接成功")
                logger.info(f"📰 API响应时间: {result['response_time']:.3f}秒")
            else:
                logger.error(f"❌ NewsAPI 连接失败: {result['error']}")
        except Exception as e:
            logger.error(f"❌ 连接测试失败: {str(e)}")
    
    def _make_request(self, endpoint: str, params: Dict) -> Dict:
        """发送API请求"""
        try:
            start_time = datetime.now()
            
            headers = {
                "Authorization": f"Bearer {self.config['api_key']}",
                "User-Agent": f"OpenClaw-NewsAPI-Skill/{self.version}"
            }
            
            url = f"{self.base_url}/{endpoint}"
            
            response = requests.get(
                url,
                headers=headers,
                params=params,
                timeout=self.config["timeout"]
            )
            
            response_time = (datetime.now() - start_time).total_seconds()
            
            if response.status_code == 200:
                data = response.json()
                
                return {
                    "success": True,
                    "data": data,
                    "response_time": response_time,
                    "status_code": response.status_code,
                    "timestamp": datetime.now().isoformat()
                }
            else:
                return {
                    "success": False,
                    "error": f"API请求失败: {response.status_code}",
                    "response_time": response_time,
                    "status_code": response.status_code,
                    "timestamp": datetime.now().isoformat()
                }
                
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"网络请求错误: {str(e)}",
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"请求处理错误: {str(e)}",
                "timestamp": datetime.now().isoformat()
            }
    
    def get_top_headlines(self, **kwargs) -> Dict:
        """获取头条新闻"""
        # 合并参数
        params = {
            "country": kwargs.get("country", self.config["country"]),
            "pageSize": kwargs.get("max_results", self.config["max_results"]),
            "page": kwargs.get("page", 1),
        }
        
        # 添加语言
        if kwargs.get("language", self.config["language"]):
            params["language"] = kwargs.get("language", self.config["language"])
        
        result = self._make_request("top-headlines", params)
        
        if result["success"]:
            articles = result["data"].get("articles", [])
            return {
                "success": True,
                "articles": articles,
                "total_results": result["data"].get("totalResults", len(articles)),
                "page": params["page"],
                "page_size": params["pageSize"],
                "response_time": result["response_time"],
                "timestamp": result["timestamp"]
            }
        else:
            return {
                "success": False,
                "error": result["error"],
                "timestamp": result["timestamp"]
            }
    
    def search_news(self, query: str, **kwargs) -> Dict:
        """搜索新闻"""
        # 合并参数
        params = {
            "q": query,
            "pageSize": kwargs.get("max_results", self.config["max_results"]),
            "page": kwargs.get("page", 1),
            "sortBy": kwargs.get("sort_by", self.config["sort_by"]),
        }
        
        # 添加日期范围
        if kwargs.get("from_date") or self.config["from_date"]:
            params["from"] = kwargs.get("from_date", self.config["from_date"])
        
        if kwargs.get("to_date") or self.config["to_date"]:
            params["to"] = kwargs.get("to_date", self.config["to_date"])
        
        # 添加语言
        if kwargs.get("language", self.config["language"]):
            params["language"] = kwargs.get("language", self.config["language"])
        
        # 添加来源
        if kwargs.get("sources", self.config["sources"]):
            params["sources"] = kwargs.get("sources", self.config["sources"])
        
        # 添加域名过滤
        if kwargs.get("domains", self.config["domains"]):
            params["domains"] = kwargs.get("domains", self.config["domains"])
        
        # 排除域名
        if kwargs.get("exclude_domains", self.config["exclude_domains"]):
            params["excludeDomains"] = kwargs.get("exclude_domains", self.config["exclude_domains"])
        
        result = self._make_request("everything", params)
        
        if result["success"]:
            articles = result["data"].get("articles", [])
            return {
                "success": True,
                "articles": articles,
                "total_results": result["data"].get("totalResults", len(articles)),
                "page": params["page"],
                "page_size": params["pageSize"],
                "query": query,
                "response_time": result["response_time"],
                "timestamp": result["timestamp"]
            }
        else:
            return {
                "success": False,
                "error": result["error"],
                "query": query,
                "timestamp": result["timestamp"]
            }
    
    def get_sources(self, category: Optional[str] = None, language: Optional[str] = None) -> Dict:
        """获取新闻来源"""
        params = {}
        
        if category:
            params["category"] = category
        if language:
            params["language"] = language
        
        result = self._make_request("sources", params)
        
        if result["success"]:
            sources = result["data"].get("sources", [])
            return {
                "success": True,
                "sources": sources,
                "total_sources": len(sources),
                "timestamp": result["timestamp"]
            }
        else:
            return {
                "success": False,
                "error": result["error"],
                "timestamp": result["timestamp"]
            }
    
    def get_category_headlines(self, category: str, **kwargs) -> Dict:
        """获取分类头条新闻"""
        # 查询分类新闻
        result = self.get_top_headlines(
            category=category,
            **kwargs
        )
        
        return result
    
    def get_trending_news(self, **kwargs) -> Dict:
        """获取热门新闻"""
        try:
            # 获取多个分类的热门新闻
            categories = ["general", "technology", "business", "entertainment", "sports", "health"]
            trending_articles = []
            
            for category in categories:
                result = self.get_category_headlines(category, max_results=3, **kwargs)
                
                if result["success"]:
                    trending_articles.extend(result["articles"][:3])
            
            # 按发布时间排序
            trending_articles.sort(key=lambda x: x.get("publishedAt", ""), reverse=True)
            
            return {
                "success": True,
                "articles": trending_articles[:20],  # 限制总数量
                "categories": categories,
                "total_articles": len(trending_articles),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"获取热门新闻失败: {str(e)}",
                "timestamp": datetime.now().isoformat()
            }
    
    def create_news_digest(self, topics: List[str], **kwargs) -> Dict:
        """创建新闻摘要"""
        try:
            digest = {
                "title": "新闻摘要",
                "topics": topics,
                "articles": {},
                "created_at": datetime.now().isoformat()
            }
            
            for topic in topics:
                result = self.search_news(topic, max_results=5, **kwargs)
                
                if result["success"]:
                    digest["articles"][topic] = {
                        "topic": topic,
                        "articles": result["articles"],
                        "total_results": result["total_results"]
                    }
            
            return {
                "success": True,
                "digest": digest,
                "topics_count": len(topics),
                "total_articles": sum(len(item["articles"]) for item in digest["articles"].values()),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"创建新闻摘要失败: {str(e)}",
                "timestamp": datetime.now().isoformat()
            }
    
    def filter_news(self, articles: List[Dict], filters: Dict) -> List[Dict]:
        """过滤新闻"""
        filtered_articles = articles
        
        # 按关键词过滤
        if "keywords" in filters:
            keywords = filters["keywords"]
            filtered_articles = [
                article for article in filtered_articles
                if any(keyword.lower() in article.get("title", "").lower() or 
                      keyword.lower() in article.get("description", "").lower()
                      for keyword in keywords)
            ]
        
        # 按日期过滤
        if "date_range" in filters:
            start_date = filters["date_range"].get("start")
            end_date = filters["date_range"].get("end")
            
            if start_date:
                filtered_articles = [
                    article for article in filtered_articles
                    if article.get("publishedAt", "") >= start_date
                ]
            
            if end_date:
                filtered_articles = [
                    article for article in filtered_articles
                    if article.get("publishedAt", "") <= end_date
                ]
        
        # 按来源过滤
        if "sources" in filters:
            sources = filters["sources"]
            filtered_articles = [
                article for article in filtered_articles
                if article.get("source", {}).get("id") in sources
            ]
        
        # 按语言过滤
        if "language" in filters:
            language = filters["language"]
            filtered_articles = [
                article for article in filtered_articles
                if article.get("language") == language
            ]
        
        return filtered_articles
    
    def get_skill_info(self) -> Dict:
        """获取技能信息"""
        return {
            "name": self.name,
            "version": self.version,
            "config": {
                "max_results": self.config["max_results"],
                "language": self.config["language"],
                "country": self.config["country"],
                "sort_by": self.config["sort_by"],
                "timeout": self.config["timeout"],
                "api_key_provided": bool(self.config["api_key"]),
            },
            "capabilities": [
                "top_headlines",
                "news_search",
                "category_browsing",
                "trending_news",
                "news_digest",
                "content_filtering"
            ],
            "supported_languages": ["zh", "en", "es", "fr", "de", "it", "pt", "ru", "ja", "ar"],
            "supported_countries": ["cn", "us", "gb", "de", "fr", "jp", "kr", "in", "br", "ca"],
            "supported_categories": ["general", "technology", "business", "entertainment", "sports", "health", "science"],
            "max_query_length": 500,
            "result_format": "json",
        }
    
    def set_api_key(self, api_key: str):
        """设置API密钥"""
        self.config["api_key"] = api_key
        self._test_connection()
    
    def validate_api_key(self) -> bool:
        """验证API密钥"""
        try:
            result = self.get_top_headlines(max_results=1)
            return result["success"]
        except:
            return False

# 为了向后兼容，提供别名
class NewsAPISkillClass(NewsAPISkill):
    """NewsAPI技能的向后兼容别名"""
    pass