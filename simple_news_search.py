#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
简化版双API新闻搜索
尝试解决Tavily SSL连接问题
"""

import requests
import json
import time
from datetime import datetime

def test_tavily_with_different_method():
    """尝试不同的方法访问Tavily API"""
    print("🔧 尝试使用不同方法访问Tavily API...")
    
    api_key = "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"
    
    # 方法1: 使用session和verify=False
    try:
        session = requests.Session()
        session.verify = False
        
        url = "https://api.tavily.ai/v1/search"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }
        data = {
            "query": "实时新闻 今日",
            "max_results": 5
        }
        
        response = session.post(url, headers=headers, json=data, timeout=15)
        print(f"方法1结果: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 方法1成功！")
            return result.get('results', [])
        
    except Exception as e:
        print(f"方法1失败: {e}")
    
    # 方法2: 使用requests.packages.urllib3.disable_warnings
    try:
        import urllib3
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        
        response = requests.post(url, headers=headers, json=data, timeout=15, verify=False)
        print(f"方法2结果: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 方法2成功！")
            return result.get('results', [])
        
    except Exception as e:
        print(f"方法2失败: {e}")
    
    return None

def search_with_newsapi_simple():
    """简化的NewsAPI搜索"""
    print("📰 使用NewsAPI搜索...")
    
    api_key = "509cf83cad714347a2c319ff227b16fe"
    url = "https://newsapi.org/v2/top-headlines"
    
    params = {
        "country": "cn",
        "pageSize": 8,
        "apiKey": api_key
    }
    
    try:
        response = requests.get(url, params=params, timeout=15)
        
        if response.status_code == 200:
            result = response.json()
            if result.get('status') == 'ok':
                return result.get('articles', [])
        
    except Exception as e:
        print(f"NewsAPI搜索失败: {e}")
    
    return None

def format_news_results(results, api_name):
    """格式化新闻结果"""
    if not results:
        return f"❌ {api_name}无搜索结果"
    
    formatted = f"\n📋 {api_name} 搜索结果:\n"
    formatted += "=" * 60 + "\n"
    
    for i, result in enumerate(results, 1):
        title = result.get('title', 'N/A')
        source = result.get('source', {}).get('name', '未知') if api_name == "NewsAPI" else result.get('domain', '未知')
        url = result.get('url', 'N/A')
        published = result.get('publishedAt', '')[:10] if api_name == "NewsAPI" else ''
        
        formatted += f"{i}. 📰 {title}\n"
        formatted += f"   🏢 来源: {source}\n"
        formatted += f"   🔗 链接: {url}\n"
        if published:
            formatted += f"   🕐 时间: {published}\n"
        formatted += "\n"
    
    return formatted

def main():
    """主函数"""
    print("🚀 简化版双API新闻搜索")
    print("=" * 60)
    print("🕒 搜索时间:", datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    print("=" * 60)
    
    # 尝试Tavily搜索
    tavily_results = test_tavily_with_different_method()
    
    # NewsAPI搜索
    newsapi_results = search_with_newsapi_simple()
    
    # 显示结果
    print("\n📊 搜索结果总结:")
    print(f"🔍 Tavily: {len(tavily_results) if tavily_results else 0} 条结果")
    print(f"📰 NewsAPI: {len(newsapi_results) if newsapi_results else 0} 条结果")
    
    if tavily_results:
        print(format_news_results(tavily_results, "🔍 Tavily"))
    
    if newsapi_results:
        print(format_news_results(newsapi_results, "📰 NewsAPI"))
    
    # 保存搜索总结
    summary = {
        "search_time": datetime.now().isoformat(),
        "tavily_count": len(tavily_results) if tavily_results else 0,
        "newsapi_count": len(newsapi_results) if newsapi_results else 0,
        "tavily_success": tavily_results is not None,
        "newsapi_success": newsapi_results is not None
    }
    
    summary_filename = f"/Users/galthran2027/.openclaw/workspace/news_search_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(summary_filename, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    
    print(f"\n📁 搜索总结已保存到: {summary_filename}")
    
    print("\n🎉 搜索完成！")

if __name__ == "__main__":
    import urllib3
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    main()