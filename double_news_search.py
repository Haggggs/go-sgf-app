#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
双API实时新闻搜索比较器
分别使用Tavily和NewsAPI搜索实时新闻并比较结果
"""

import requests
import json
import time
from datetime import datetime
from pathlib import Path

def search_with_tavily(query="实时新闻 今日"):
    """使用Tavily API搜索新闻"""
    print(f"🔍 正在使用Tavily搜索: {query}")
    
    api_key = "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"
    url = "https://api.tavily.ai/v1/search"
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    data = {
        "query": query,
        "max_results": 10,
        "search_depth": "advanced"
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=15)
        
        if response.status_code == 200:
            result = response.json()
            
            tavily_results = []
            for item in result.get('results', []):
                tavily_results.append({
                    'title': item.get('title', 'N/A'),
                    'url': item.get('url', 'N/A'),
                    'content': item.get('content', 'N/A')[:200] + '...',
                    'source': item.get('domain', '未知'),
                    'score': item.get('score', 0),
                    'api': 'Tavily'
                })
            
            print(f"✅ Tavily搜索完成，找到 {len(tavily_results)} 个结果")
            return tavily_results
        else:
            print(f"❌ Tavily API错误: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ Tavily搜索异常: {e}")
        return None

def search_with_newsapi(query="今日新闻", language="zh"):
    """使用NewsAPI搜索新闻"""
    print(f"📰 正在使用NewsAPI搜索: {query}")
    
    api_key = "509cf83cad714347a2c319ff227b16fe"
    url = "https://newsapi.org/v2/everything"
    
    params = {
        "q": query,
        "language": language,
        "sortBy": "publishedAt",
        "pageSize": 10,
        "apiKey": api_key
    }
    
    try:
        response = requests.get(url, params=params, timeout=15)
        
        if response.status_code == 200:
            result = response.json()
            
            if result.get('status') == 'ok':
                newsapi_results = []
                for article in result.get('articles', []):
                    newsapi_results.append({
                        'title': article.get('title', 'N/A'),
                        'url': article.get('url', 'N/A'),
                        'content': article.get('description', 'N/A')[:200] + '...',
                        'source': article.get('source', {}).get('name', '未知'),
                        'publishedAt': article.get('publishedAt', 'N/A'),
                        'api': 'NewsAPI'
                    })
                
                print(f"✅ NewsAPI搜索完成，找到 {len(newsapi_results)} 个结果")
                return newsapi_results
            else:
                print(f"❌ NewsAPI状态错误: {result.get('status')}")
                return None
        else:
            print(f"❌ NewsAPI API错误: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"❌ NewsAPI搜索异常: {e}")
        return None

def compare_results(tavily_results, newsapi_results):
    """比较两个API的搜索结果"""
    print("\n📊 搜索结果比较:")
    print("=" * 80)
    
    tavily_count = len(tavily_results) if tavily_results else 0
    newsapi_count = len(newsapi_results) if newsapi_results else 0
    
    print(f"📈 Tavily结果数量: {tavily_count}")
    print(f"📈 NewsAPI结果数量: {newsapi_count}")
    
    if tavily_results and newsapi_results:
        print(f"🔄 重复标题数量: {len(set(r['title'] for r in tavily_results) & set(r['title'] for r in newsapi_results))}")
    
    print(f"🕒 搜索时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)

def display_results(results, api_name):
    """显示搜索结果"""
    if not results:
        print(f"❌ {api_name}无搜索结果")
        return
    
    print(f"\n📋 {api_name} 搜索结果:")
    print("-" * 60)
    
    for i, result in enumerate(results, 1):
        print(f"{i}. 📰 {result['title']}")
        print(f"   🏢 来源: {result['source']}")
        print(f"   🔗 链接: {result['url']}")
        print(f"   📝 摘要: {result['content']}")
        
        if result.get('publishedAt'):
            print(f"   🕐 时间: {result['publishedAt']}")
        
        if result.get('score'):
            print(f"   ⭐ 相关度: {result['score']:.2f}")
        
        print()

def save_search_results(tavily_results, newsapi_results):
    """保存搜索结果到文件"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"/Users/galthran2027/.openclaw/workspace/news_search_results_{timestamp}.json"
    
    data = {
        "search_time": datetime.now().isoformat(),
        "tavily_results": tavily_results,
        "newsapi_results": newsapi_results,
        "summary": {
            "tavily_count": len(tavily_results) if tavily_results else 0,
            "newsapi_count": len(newsapi_results) if newsapi_results else 0
        }
    }
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"📁 搜索结果已保存到: {filename}")
        return filename
    except Exception as e:
        print(f"❌ 保存结果失败: {e}")
        return None

def generate_comparison_report(tavily_results, newsapi_results):
    """生成比较报告"""
    report = []
    
    report.append("# 📰 双API实时新闻搜索比较报告")
    report.append(f"**搜索时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"**查询关键词**: 实时新闻 今日")
    report.append("")
    
    # 统计信息
    tavily_count = len(tavily_results) if tavily_results else 0
    newsapi_count = len(newsapi_results) if newsapi_results else 0
    
    report.append("## 📊 搜索统计")
    report.append(f"- **Tavily结果数量**: {tavily_count}")
    report.append(f"- **NewsAPI结果数量**: {newsapi_count}")
    report.append("")
    
    if tavily_results:
        report.append("## 🔍 Tavily搜索结果")
        report.append("")
        for i, result in enumerate(tavily_results[:5], 1):
            report.append(f"{i}. **{result['title']}**")
            report.append(f"   - 来源: {result['source']}")
            report.append(f"   - 链接: {result['url']}")
            report.append("")
    
    if newsapi_results:
        report.append("## 📰 NewsAPI搜索结果") 
        report.append("")
        for i, result in enumerate(newsapi_results[:5], 1):
            report.append(f"{i}. **{result['title']}**")
            report.append(f"   - 来源: {result['source']}")
            report.append(f"   - 链接: {result['url']}")
            report.append("")
    
    report.append("## 📝 使用建议")
    report.append("- **Tavily**: 适合Web新闻和多样化内容")
    report.append("- **NewsAPI**: 适合结构化新闻和最新报道")
    report.append("- **组合使用**: 获取更全面的新闻覆盖")
    
    return "\n".join(report)

def main():
    """主函数"""
    print("🚀 双API实时新闻搜索比较器")
    print("=" * 80)
    print("🔍 使用Tavily搜索实时新闻")
    print("📰 使用NewsAPI搜索实时新闻")
    print("📊 比较两个API的搜索结果")
    print("=" * 80)
    
    # 设置搜索查询
    search_query = "实时新闻 今日"
    
    # 使用Tavily搜索
    tavily_results = search_with_tavily(search_query)
    
    # 使用NewsAPI搜索
    newsapi_results = search_with_newsapi(search_query)
    
    # 比较结果
    compare_results(tavily_results, newsapi_results)
    
    # 显示Tavily结果
    if tavily_results:
        display_results(tavily_results, "🔍 Tavily API")
    
    # 显示NewsAPI结果
    if newsapi_results:
        display_results(newsapi_results, "📰 NewsAPI")
    
    # 保存结果到文件
    saved_file = save_search_results(tavily_results, newsapi_results)
    
    # 生成比较报告
    report = generate_comparison_report(tavily_results, newsapi_results)
    
    # 保存报告
    report_filename = f"/Users/galthran2027/.openclaw/workspace/news_comparison_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    with open(report_filename, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n📋 比较报告已保存到: {report_filename}")
    
    if saved_file:
        print(f"📁 详细结果已保存到: {saved_file}")
    
    print("\n🎉 搜索完成！")

if __name__ == "__main__":
    main()