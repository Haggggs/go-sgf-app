#!/usr/bin/env python3
"""
使用Tavily API进行搜索的简单脚本
"""

import requests
import os
import json
from datetime import datetime

def search_with_tavily(query, count=10):
    """使用Tavily API搜索"""
    api_key = os.getenv('TAVILY_API_KEY')
    if not api_key:
        return {"error": "TAVILY_API_KEY not found"}
    
    url = "https://api.tavily.com/search"
    params = {
        "query": query,
        "api_key": api_key,
        "max_results": count,
        "search_language": "zh"
    }
    
    try:
        response = requests.post(url, json=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

def get_today_news():
    """获取今日新闻"""
    queries = [
        "今日新闻 国内头条",
        "国际新闻 最新消息",
        "中国新闻 2026年2月",
        "国际头条 重要新闻",
        "科技新闻 最新动态"
    ]
    
    all_results = []
    
    for query in queries:
        print(f"搜索: {query}")
        result = search_with_tavily(query, 5)
        
        if "results" in result:
            for item in result["results"]:
                news_item = {
                    "title": item.get("title", ""),
                    "url": item.get("url", ""),
                    "snippet": item.get("snippet", ""),
                    "query": query
                }
                all_results.append(news_item)
    
    return all_results

if __name__ == "__main__":
    print("使用Tavily API获取新闻...")
    results = get_today_news()
    
    print(f"\n获取到 {len(results)} 条新闻:")
    for i, item in enumerate(results[:10], 1):
        print(f"{i}. {item['title']}")
        print(f"   {item['snippet'][:100]}...")
        print(f"   来源: {item['query']}")
        print()