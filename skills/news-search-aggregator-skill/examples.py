#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
news-search-aggregator-skill 使用示例
演示如何使用多源新闻搜索聚合技能
"""

import sys
import os
from pathlib import Path

# 添加技能目录到Python路径
sys.path.append(str(Path(__file__).parent.parent))

from skills.news_search_aggregator_skill import NewsSearchAggregatorSkill

def demo_basic_usage():
    """演示基本使用"""
    print("=== 基本使用演示 ===")
    
    # 创建技能实例
    skill = NewsSearchAggregatorSkill()
    
    # 快速搜索
    print("\n🔍 快速搜索演示...")
    report_file = skill.quick_search("最新科技", 5)
    print(f"📄 报告已生成: {report_file}")
    
    # 获取API状态
    print("\n📊 API状态...")
    status = skill.get_api_status()
    for api_name, api_status in status.items():
        status_text = "启用" if api_status["enabled"] else "禁用"
        print(f"   {api_name}: {status_text}")

def demo_detailed_search():
    """演示详细搜索"""
    print("\n=== 详细搜索演示 ===")
    
    skill = NewsSearchAggregatorSkill()
    
    # 搜索科技新闻
    print("\n🔍 搜索科技新闻...")
    news_data = skill.search_news("人工智能", "tech", "zh", 10)
    
    # 统计结果
    total_news = sum(len(news) for news in news_data.values())
    print(f"📊 搜索结果统计:")
    print(f"   总新闻数: {total_news}")
    
    for category, news_list in news_data.items():
        print(f"   {category}: {len(news_list)} 条")
    
    # 生成报告
    if total_news > 0:
        print("\n📄 生成报告...")
        html_report = skill.generate_report(news_data, "html")
        json_report = skill.generate_report(news_data, "json")
        print(f"   HTML报告: {html_report}")
        print(f"   JSON报告: {json_report}")

def demo_api_management():
    """演示API管理"""
    print("\n=== API管理演示 ===")
    
    skill = NewsSearchAggregatorSkill()
    
    # 显示当前API状态
    print("\n📊 当前API状态:")
    status = skill.get_api_status()
    for api_name, api_status in status.items():
        enabled = "✅ 启用" if api_status["enabled"] else "❌ 禁用"
        print(f"   {api_name}: {enabled}")
    
    # 演示API启用/禁用
    print("\n🔧 API管理演示...")
    
    # 禁用Tavily
    print("禁用 Tavily...")
    skill.disable_api("tavily")
    
    # 搜索测试
    print("测试搜索（不使用Tavily）...")
    news_data = skill.search_news("测试关键词", max_results=5)
    total_news = sum(len(news) for news in news_data.values())
    print(f"   搜索结果: {total_news} 条")
    
    # 重新启用Tavily
    print("\n启用 Tavily...")
    skill.enable_api("tavily")
    print("✅ Tavily 已重新启用")

def demo_multilingual_search():
    """演示多语言搜索"""
    print("\n=== 多语言搜索演示 ===")
    
    skill = NewsSearchAggregatorSkill()
    
    # 中文搜索
    print("\n🇨🇳 中文搜索...")
    chinese_news = skill.search_news("科技创新", "tech", "zh", 5)
    chinese_count = sum(len(news) for news in chinese_news.values())
    print(f"   中文新闻: {chinese_count} 条")
    
    # 英文搜索
    print("\n🇺🇸 英文搜索...")
    english_news = skill.search_news("AI technology", "tech", "en", 5)
    english_count = sum(len(news) for news in english_news.values())
    print(f"   英文新闻: {english_count} 条")

def demo_category_search():
    """演示分类搜索"""
    print("\n=== 分类搜索演示 ===")
    
    skill = NewsSearchAggregatorSkill()
    
    categories = ["tech", "business", "sports", "health", "politics"]
    
    for category in categories:
        print(f"\n🔍 搜索 {category} 新闻...")
        news_data = skill.search_news(f"{category} news", category, "en", 5)
        
        category_news = news_data.get(category, [])
        print(f"   {category}: {len(category_news)} 条")
        
        if category_news:
            print("   最新新闻标题:")
            for i, news in enumerate(category_news[:2], 1):
                print(f"      {i}. {news.get('title', 'N/A')}")

def demo_error_handling():
    """演示错误处理"""
    print("\n=== 错误处理演示 ===")
    
    skill = NewsSearchAggregatorSkill()
    
    try:
        # 测试搜索
        news_data = skill.search_news("测试关键词", max_results=5)
        
        if not any(news_data.values()):
            print("⚠️  未找到相关新闻")
        else:
            print("✅ 搜索成功")
            
    except Exception as e:
        print(f"❌ 搜索异常: {e}")

def main():
    """主演示函数"""
    print("🚀 news-search-aggregator-skill 演示")
    print("=" * 50)
    
    try:
        # 基本使用演示
        demo_basic_usage()
        
        # 详细搜索演示
        demo_detailed_search()
        
        # API管理演示
        demo_api_management()
        
        # 多语言搜索演示
        demo_multilingual_search()
        
        # 分类搜索演示
        demo_category_search()
        
        # 错误处理演示
        demo_error_handling()
        
        print("\n🎉 所有演示完成！")
        
    except Exception as e:
        print(f"❌ 演示过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()