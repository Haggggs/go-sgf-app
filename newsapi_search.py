"""
NewsAPI搜索功能
使用NewsAPI获取实时新闻内容
"""

import json
import requests
import os
from datetime import datetime

class NewsAPISearch:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('NEWS_API_KEY')
        self.base_url = "https://newsapi.org/v2"
        
    def get_top_headlines(self, country='cn', category='general', page_size=10):
        """获取头条新闻"""
        url = f"{self.base_url}/top-headlines"
        params = {
            'country': country,
            'category': category,
            'pageSize': page_size,
            'apiKey': self.api_key,
            'language': 'zh'
        }
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"NewsAPI请求失败: {e}")
            return None
    
    def search_everything(self, query, page_size=10, language='zh'):
        """搜索新闻"""
        url = f"{self.base_url}/everything"
        params = {
            'q': query,
            'pageSize': page_size,
            'language': language,
            'apiKey': self.api_key,
            'sortBy': 'publishedAt',
            'from': datetime.now().strftime('%Y-%m-%d')
        }
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"NewsAPI搜索失败: {e}")
            return None
    
    def get_chinese_news(self, page_size=15):
        """获取中文新闻"""
        return self.get_top_headlines(country='cn', page_size=page_size)
    
    def search_news_by_category(self, categories, page_size=10):
        """按分类搜索新闻"""
        results = {}
        for category in categories:
            result = self.get_top_headlines(category=category, page_size=page_size)
            if result and result.get('status') == 'ok':
                results[category] = result['articles']
        return results

def get_news_with_newsapi():
    """使用NewsAPI获取今日新闻"""
    # 初始化NewsAPI
    news_api = NewsAPISearch()
    
    if not news_api.api_key:
        return {"error": "NewsAPI密钥未配置"}
    
    print("开始使用NewsAPI获取新闻...")
    
    # 获取中文头条新闻
    top_news = news_api.get_chinese_news(20)
    
    # 搜索不同类别的新闻
    search_queries = [
        "经济 财政 投资",
        "科技 人工智能 5G",
        "体育 足球 篮球", 
        "政治 外交 国际",
        "文化 教育 健康"
    ]
    
    category_news = {}
    for query in search_queries:
        result = news_api.search_everything(query, 5)
        if result and result.get('status') == 'ok':
            category_news[query] = result['articles']
    
    return {
        'top_news': top_news,
        'category_news': category_news,
        'timestamp': datetime.now().isoformat()
    }

if __name__ == "__main__":
    # 测试NewsAPI连接
    result = get_news_with_newsapi()
    if 'error' not in result:
        print(f"成功获取新闻，时间: {result['timestamp']}")
        print(f"头条新闻数: {len(result['top_news'].get('articles', []))}")
        print(f"分类新闻数: {len(result['category_news'])}")
    else:
        print(f"错误: {result['error']}")