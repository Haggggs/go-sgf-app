"""
Tavily Search Skill

基于 Tavily 搜索引擎的高级搜索技能
提供实时、准确的网络搜索功能
"""

import os
import sys
import json
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime
import requests

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TavilySearchSkill:
    """
    Tavily 搜索引擎技能
    
    提供强大的网络搜索功能，支持实时搜索、新闻搜索、学术搜索等
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """初始化技能"""
        # 默认配置
        self.default_config = {
            "api_key": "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",                    # Tavily API密钥
            "max_results": 10,                  # 最大结果数
            "language": "zh",                   # 搜索语言
            "search_depth": "web",              # 搜索深度 (web/news/academic)
            "timeout": 10,                      # 请求超时时间
            "include_raw_content": True,        # 是否包含原始内容
        }
        
        # 合并配置
        self.config = {**self.default_config, **(config or {})}
        
        # 检查API密钥
        if not self.config["api_key"]:
            # 尝试从环境变量获取
            self.config["api_key"] = os.getenv("TAVILY_API_KEY")
            if not self.config["api_key"]:
                raise ValueError("Tavily API key is required. Set TAVILY_API_KEY environment variable or pass in config.")
        
        # 技能信息
        self.name = "Tavily Search"
        self.version = "1.0.0"
        
        # 测试API连接
        self._test_connection()
    
    def _test_connection(self):
        """测试API连接"""
        try:
            # 发送测试请求
            result = self.search("test", max_results=1)
            if result["success"]:
                logger.info(f"✅ Tavily API 连接成功")
                logger.info(f"🔍 API响应时间: {result['response_time']:.3f}秒")
            else:
                logger.error(f"❌ Tavily API 连接失败: {result['error']}")
        except Exception as e:
            logger.error(f"❌ 连接测试失败: {str(e)}")
    
    def search(self, query: str, **kwargs) -> Dict:
        """
        执行搜索
        
        Args:
            query: 搜索查询字符串
            **kwargs: 搜索参数
            
        Returns:
            搜索结果字典
        """
        # 合并参数
        search_params = {
            "query": query,
            "max_results": kwargs.get("max_results", self.config["max_results"]),
            "language": kwargs.get("language", self.config["language"]),
            "search_depth": kwargs.get("search_depth", self.config["search_depth"]),
            "timeout": kwargs.get("timeout", self.config["timeout"]),
            "include_raw_content": kwargs.get("include_raw_content", self.config["include_raw_content"]),
        }
        
        try:
            start_time = datetime.now()
            
            # 构建API请求
            headers = {
                "Authorization": f"Bearer {self.config['api_key']}",
                "Content-Type": "application/json",
                "User-Agent": f"OpenClaw-Tavily-Skill/{self.version}"
            }
            
            # 根据搜索类型构建请求
            if search_params["search_depth"] == "news":
                url = "https://api.tavily.com/search"
                payload = {
                    "query": search_params["query"],
                    "max_results": search_params["max_results"],
                    "language": search_params["language"],
                    "include_raw_content": search_params["include_raw_content"],
                    "news_search": True,
                }
            else:
                url = "https://api.tavily.com/search"
                payload = {
                    "query": search_params["query"],
                    "max_results": search_params["max_results"],
                    "language": search_params["language"],
                    "include_raw_content": search_params["include_raw_content"],
                }
            
            # 发送请求
            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=search_params["timeout"]
            )
            
            response_time = (datetime.now() - start_time).total_seconds()
            
            if response.status_code == 200:
                data = response.json()
                
                # 解析结果
                results = self._parse_results(data, search_params)
                
                return {
                    "success": True,
                    "query": search_params["query"],
                    "search_depth": search_params["search_depth"],
                    "results_count": len(results["results"]),
                    "results": results["results"],
                    "total_results": results.get("total_results", len(results["results"])),
                    "response_time": response_time,
                    "timestamp": datetime.now().isoformat(),
                    "skill": self.name,
                    "version": self.version,
                }
            else:
                return {
                    "success": False,
                    "error": f"API请求失败: {response.status_code}",
                    "response_time": response_time,
                    "query": search_params["query"],
                    "timestamp": datetime.now().isoformat(),
                }
                
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"网络请求错误: {str(e)}",
                "query": search_params["query"],
                "timestamp": datetime.now().isoformat(),
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"搜索处理错误: {str(e)}",
                "query": search_params["query"],
                "timestamp": datetime.now().isoformat(),
            }
    
    def _parse_results(self, data: Dict, search_params: Dict) -> Dict:
        """解析搜索结果"""
        results = []
        
        if "results" in data:
            for item in data["results"]:
                result = {
                    "title": item.get("title", "无标题"),
                    "url": item.get("url", ""),
                    "snippet": item.get("snippet", ""),
                    "score": item.get("score", 0),
                    "source": item.get("source", "未知来源"),
                    "published_date": item.get("published_date", ""),
                    "raw_content": "",
                }
                
                # 如果包含原始内容
                if search_params["include_raw_content"] and "raw_content" in item:
                    result["raw_content"] = item["raw_content"]
                
                results.append(result)
        
        return {
            "results": results,
            "total_results": data.get("total_results", len(results)),
            "query": search_params["query"],
        }
    
    def web_search(self, query: str, **kwargs) -> Dict:
        """执行网络搜索"""
        return self.search(query, search_depth="web", **kwargs)
    
    def news_search(self, query: str, **kwargs) -> Dict:
        """执行新闻搜索"""
        return self.search(query, search_depth="news", **kwargs)
    
    def academic_search(self, query: str, **kwargs) -> Dict:
        """执行学术搜索"""
        return self.search(query, search_depth="academic", **kwargs)
    
    def get_trending_topics(self, region: str = "CN") -> Dict:
        """获取热门话题"""
        try:
            headers = {
                "Authorization": f"Bearer {self.config['api_key']}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "region": region,
                "max_results": 10
            }
            
            response = requests.post(
                "https://api.tavily.com/trending",
                headers=headers,
                json=payload,
                timeout=self.config["timeout"]
            )
            
            if response.status_code == 200:
                return {
                    "success": True,
                    "topics": response.json().get("topics", []),
                    "timestamp": datetime.now().isoformat(),
                }
            else:
                return {
                    "success": False,
                    "error": f"获取热门话题失败: {response.status_code}",
                    "timestamp": datetime.now().isoformat(),
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"获取热门话题错误: {str(e)}",
                "timestamp": datetime.now().isoformat(),
            }
    
    def get_skill_info(self) -> Dict:
        """获取技能信息"""
        return {
            "name": self.name,
            "version": self.version,
            "config": {
                "max_results": self.config["max_results"],
                "language": self.config["language"],
                "search_depth": self.config["search_depth"],
                "timeout": self.config["timeout"],
                "api_key_provided": bool(self.config["api_key"]),
            },
            "capabilities": [
                "web_search",
                "news_search", 
                "academic_search",
                "trending_topics"
            ],
            "supported_languages": ["zh", "en", "ja", "ko", "es", "fr", "de", "ru"],
            "max_query_length": 1000,
            "result_format": "json",
        }
    
    def set_api_key(self, api_key: str):
        """设置API密钥"""
        self.config["api_key"] = api_key
        self._test_connection()
    
    def validate_api_key(self) -> bool:
        """验证API密钥"""
        try:
            result = self.search("test", max_results=1)
            return result["success"]
        except:
            return False

# 为了向后兼容，提供别名
class TavilySkill(TavilySearchSkill):
    """Tavily技能的向后兼容别名"""
    pass