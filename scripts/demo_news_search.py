"""
演示实时新闻搜索能力
"""

import sys
from pathlib import Path

# 添加技能路径
sys.path.append(str(Path(__file__).parent / "skills" / "newsapi-skill"))

try:
    from __init__ import NewsAPISkill
    
    print("📰 实时新闻搜索能力演示")
    print("=" * 50)
    
    # 创建NewsAPI技能实例
    try:
        news_skill = NewsAPISkill()
        print("✅ NewsAPI技能创建成功")
        
        # 获取技能信息
        skill_info = news_skill.get_skill_info()
        print(f"📊 技能名称: {skill_info['name']}")
        print(f"📊 技能版本: {skill_info['version']}")
        print(f"🌐 支持语言: {len(skill_info['supported_languages'])} 种")
        print(f"🏳️ 支持国家: {len(skill_info['supported_countries'])} 个")
        print(f"📂 新闻分类: {len(skill_info['supported_categories'])} 个")
        
        print("\n🎯 演示功能:")
        
        # 1. 获取头条新闻
        print("\n1. 获取头条新闻...")
        headlines = news_skill.get_top_headlines(
            country="cn",
            language="zh",
            max_results=5
        )
        
        if headlines["success"]:
            print(f"✅ 成功获取 {headlines['total_results']} 条头条新闻")
            for i, article in enumerate(headlines["articles"][:3], 1):
                print(f"   {i}. {article['title']}")
                print(f"      来源: {article['source']['name']}")
                print(f"      时间: {article['publishedAt'][:10]}")
        else:
            print(f"❌ 获取失败: {headlines['error']}")
        
        # 2. 搜索特定新闻
        print("\n2. 搜索新闻...")
        search_result = news_skill.search_news(
            query="人工智能",
            language="zh",
            max_results=5,
            sort_by="publishedAt"
        )
        
        if search_result["success"]:
            print(f"✅ 找到 {search_result['total_results']} 条相关新闻")
            for i, article in enumerate(search_result["articles"][:3], 1):
                print(f"   {i}. {article['title']}")
                print(f"      {article['description'][:100]}...")
                print(f"      来源: {article['source']['name']}")
        else:
            print(f"❌ 搜索失败: {search_result['error']}")
        
        # 3. 获取分类新闻
        print("\n3. 获取科技新闻...")
        tech_news = news_skill.get_category_headlines(
            "technology",
            max_results=3,
            language="zh"
        )
        
        if tech_news["success"]:
            print(f"✅ 科技新闻: {tech_news['total_results']} 条")
            for i, article in enumerate(tech_news["articles"][:2], 1):
                print(f"   {i}. {article['title']}")
                print(f"      发布时间: {article['publishedAt'][:16]}")
        else:
            print(f"❌ 获取失败: {tech_news['error']}")
        
        # 4. 获取热门新闻
        print("\n4. 获取热门新闻...")
        trending = news_skill.get_trending_news(max_results=10)
        
        if trending["success"]:
            print(f"✅ 热门新闻: {trending['total_articles']} 条")
            categories = trending.get("categories", [])
            print(f"   分类: {', '.join(categories)}")
            
            # 显示前3条热门新闻
            for i, article in enumerate(trending["articles"][:3], 1):
                print(f"   {i}. {article['title']}")
                print(f"      {article['description'][:80]}...")
        else:
            print(f"❌ 获取失败: {trending['error']}")
        
        # 5. 创建新闻摘要
        print("\n5. 创建新闻摘要...")
        topics = ["科技", "经济", "体育"]
        digest = news_skill.create_news_digest(topics, max_results=3)
        
        if digest["success"]:
            print(f"✅ 新闻摘要创建成功")
            print(f"   📂 主题数: {digest['topics_count']}")
            print(f"   📝 总文章数: {digest['total_articles']}")
            
            for topic, news_data in digest["digest"]["articles"].items():
                print(f"   📂 {topic}: {news_data['total_results']} 条")
        else:
            print(f"❌ 创建失败: {digest['error']}")
        
        print("\n" + "=" * 50)
        print("🎊 实时新闻搜索能力演示完成！")
        print("\n💡 可用功能:")
        print("   • 获取头条新闻")
        print("   • 搜索特定新闻")
        print("   • 分类新闻浏览")
        print("   • 热门新闻获取")
        print("   • 新闻摘要创建")
        print("   • 内容智能过滤")
        print("   • 多语言支持")
        
        print(f"\n⚠️ 注意: 需要配置 NEWSAPI_API_KEY 环境变量以获得完整功能")
        
    except Exception as e:
        print(f"❌ NewsAPI技能创建失败: {str(e)}")
        print("💡 请设置环境变量: export NEWSAPI_API_KEY='your-api-key'")
        print("🔗 获取API密钥: https://newsapi.org")
        
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
    print("💡 NewsAPI技能可能未正确安装")

print("\n📋 当前已安装的搜索相关技能:")
print("   • tavily-search-skill: 通用网络搜索")
print("   • newsapi-skill: 专业新闻搜索")
print("   • skill-audit-skill: 技能安全审核")