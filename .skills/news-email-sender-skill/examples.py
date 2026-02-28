#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
news-email-sender-skill 使用示例
演示如何使用新闻邮件发送技能
"""

import sys
import os
from pathlib import Path

# 添加技能目录到Python路径
sys.path.append(str(Path(__file__).parent.parent))

try:
    from skills.news_email_sender_skill import NewsEmailSenderSkill
except ImportError:
    print("错误: 无法导入技能模块")
    sys.exit(1)

def demo_basic_usage():
    """演示基本使用"""
    print("=== 基本使用演示 ===")
    
    # 创建技能实例
    skill = NewsEmailSenderSkill()
    
    # 显示技能状态
    print("\n📊 技能状态检查...")
    status = skill.get_skill_status()
    for key, value in status.items():
        print(f"   {key}: {value}")
    
    # 快速发送新闻邮件
    print("\n📧 快速发送演示...")
    success = skill.quick_send_news_email("最新科技", "gc666666@sina.com", "用户")
    if success:
        print("✅ 邮件发送成功")
    else:
        print("❌ 邮件发送失败")

def demo_advanced_usage():
    """演示高级使用"""
    print("\n=== 高级使用演示 ===")
    
    skill = NewsEmailSenderSkill()
    
    # 1. 搜索新闻
    print("\n🔍 搜索新闻...")
    chinese_news = skill.search_news_with_newsapi("人工智能", "zh", 8)
    english_news = skill.search_news_with_tavily("AI technology", 5)
    
    print(f"   中文新闻: {len(chinese_news)} 条")
    print(f"   英文新闻: {len(english_news)} 条")
    
    # 2. 分类新闻
    print("\n📊 分类新闻...")
    all_news = chinese_news + english_news
    news_data = skill.categorize_news(all_news)
    
    print("   分类结果:")
    for category, news_list in news_data.items():
        if news_list:
            print(f"     {category}: {len(news_list)} 条")
    
    # 3. 生成HTML邮件
    if any(news_data.values()):
        print("\n📄 生成HTML邮件...")
        html_content = skill.generate_email_html(news_data, "演示用户")
        print("   HTML内容生成成功")
        
        # 4. 发送邮件
        print("\n📧 发送邮件...")
        subject = "💻 演示新闻邮件"
        success = skill.send_email(subject, html_content, "gc666666@sina.com", "演示用户")
        if success:
            print("✅ 邮件发送成功")
        else:
            print("❌ 邮件发送失败")

def demo_config_management():
    """演示配置管理"""
    print("\n=== 配置管理演示 ===")
    
    skill = NewsEmailSenderSkill()
    
    # 显示当前配置
    print("\n📋 当前配置...")
    config = skill.config
    print(f"   SMTP服务器: {config['smtp_settings']['smtp_server']}")
    print(f"   发件人邮箱: {config['smtp_settings']['sender_email']}")
    print(f"   NewsAPI: {'启用' if config['api_settings']['newsapi']['enabled'] else '禁用'}")
    print(f"   Tavily: {'启用' if config['api_settings']['tavily']['enabled'] else '禁用'}")
    
    # 测试SMTP连接
    print("\n🔧 测试SMTP连接...")
    if skill._test_smtp_connection():
        print("   ✅ SMTP连接成功")
    else:
        print("   ❌ SMTP连接失败")

def demo_error_handling():
    """演示错误处理"""
    print("\n=== 错误处理演示 ===")
    
    skill = NewsEmailSenderSkill()
    
    # 1. 测试无效的API密钥
    print("\n🔍 测试无效API密钥...")
    original_newsapi_key = skill.config["api_settings"]["newsapi"]["api_key"]
    skill.config["api_settings"]["newsapi"]["api_key"] = "invalid_key"
    
    news = skill.search_news_with_newsapi("测试", "zh", 5)
    if not news:
        print("   ✅ 错误处理正常：无新闻返回")
    
    # 恢复原始密钥
    skill.config["api_settings"]["newsapi"]["api_key"] = original_newsapi_key
    
    # 2. 测试网络连接
    print("\n🌐 测试网络连接...")
    try:
        status = skill.get_skill_status()
        print(f"   技能状态: 正常")
        print(f"   SMTP连接: {'成功' if status['smtp_connected'] else '失败'}")
    except Exception as e:
        print(f"   ❌ 网络异常: {e}")

def demo_custom_search():
    """演示自定义搜索"""
    print("\n=== 自定义搜索演示 ===")
    
    skill = NewsEmailSenderSkill()
    
    # 不同类型的搜索
    search_types = [
        ("商业财经", "经济新闻"),
        ("科技", "人工智能"),
        ("国际", "world news"),
        ("政治", "policy updates")
    ]
    
    for search_type, query in search_types:
        print(f"\n🔍 搜索 {search_type} 新闻...")
        
        if "中文" in search_type:
            news = skill.search_news_with_newsapi(query, "zh", 5)
        else:
            news = skill.search_news_with_tavily(query, 5)
        
        if news:
            print(f"   找到 {len(news)} 条 {search_type} 新闻")
            for i, article in enumerate(news[:2], 1):
                print(f"     {i}. {article.get('title', 'N/A')}")
        else:
            print(f"   未找到 {search_type} 新闻")

def main():
    """主演示函数"""
    print("🚀 news-email-sender-skill 演示")
    print("=" * 50)
    
    try:
        # 基本使用演示
        demo_basic_usage()
        
        # 高级使用演示
        demo_advanced_usage()
        
        # 配置管理演示
        demo_config_management()
        
        # 错误处理演示
        demo_error_handling()
        
        # 自定义搜索演示
        demo_custom_search()
        
        print("\n🎉 所有演示完成！")
        
    except Exception as e:
        print(f"❌ 演示过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()