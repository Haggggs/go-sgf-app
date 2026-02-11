"""
Tavily Search Skill - 使用示例

演示各种搜索功能的实际使用
"""

import sys
from pathlib import Path

# 添加技能到路径
sys.path.append(str(Path(__file__).parent))

from __init__ import TavilySearchSkill

def example_basic_search():
    """基础搜索示例"""
    print("=== 基础搜索示例 ===")
    
    # 创建技能实例（需要API密钥）
    try:
        skill = TavilySearchSkill({
            "max_results": 5,
            "language": "zh"
        })
        
        # 执行搜索
        query = "人工智能发展"
        result = skill.search(query)
        
        if result['success']:
            print(f"🔍 搜索查询: '{query}'")
            print(f"✅ 搜索成功")
            print(f"📊 结果数量: {result['results_count']}")
            print(f"⏱️ 响应时间: {result['response_time']:.3f}秒")
            print()
            
            # 显示前3个结果
            for i, item in enumerate(result['results'][:3], 1):
                print(f"{i}. {item['title']}")
                print(f"   来源: {item['source']}")
                print(f"   链接: {item['url']}")
                print(f"   摘要: {item['snippet'][:150]}...")
                print()
        else:
            print(f"❌ 搜索失败: {result['error']}")
            
    except Exception as e:
        print(f"❌ 创建技能失败: {str(e)}")
        print("💡 请确保设置了 TAVILY_API_KEY 环境变量")

def example_news_search():
    """新闻搜索示例"""
    print("\n=== 新闻搜索示例 ===")
    
    try:
        skill = TavilySearchSkill()
        
        # 搜索新闻
        query = "今日科技新闻"
        result = skill.news_search(query, max_results=5)
        
        if result['success']:
            print(f"📰 新闻搜索: '{query}'")
            print(f"✅ 找到 {result['results_count']} 条新闻")
            print()
            
            for item in result['results'][:3]:
                print(f"📄 {item['title']}")
                print(f"   来源: {item['source']}")
                print(f"   摘要: {item['snippet'][:200]}...")
                print()
        else:
            print(f"❌ 新闻搜索失败: {result['error']}")
            
    except Exception as e:
        print(f"❌ 新闻搜索失败: {str(e)}")

def example_academic_search():
    """学术搜索示例"""
    print("\n=== 学术搜索示例 ===")
    
    try:
        skill = TavilySearchSkill()
        
        # 学术搜索
        query = "量子计算"
        result = skill.academic_search(query, max_results=5)
        
        if result['success']:
            print(f"🔬 学术搜索: '{query}'")
            print(f"✅ 找到 {result['results_count']} 个学术资源")
            print()
            
            for item in result['results'][:3]:
                print(f"📚 {item['title']}")
                print(f"   来源: {item['source']}")
                print(f"   摘要: {item['snippet'][:180]}...")
                print()
        else:
            print(f"❌ 学术搜索失败: {result['error']}")
            
    except Exception as e:
        print(f"❌ 学术搜索失败: {str(e)}")

def example_skill_info():
    """技能信息示例"""
    print("\n=== 技能信息示例 ===")
    
    try:
        skill = TavilySearchSkill()
        
        # 获取技能信息
        info = skill.get_skill_info()
        
        print("🔧 技能信息:")
        print(f"   名称: {info['name']}")
        print(f"   版本: {info['version']}")
        print(f"   支持语言: {info['supported_languages']}")
        print(f"   最大结果数: {info['max_query_length']}")
        print(f"   支持功能: {info['capabilities']}")
        print()
        
        # 显示配置信息
        config = info['config']
        print("⚙️ 配置信息:")
        print(f"   最大结果: {config['max_results']}")
        print(f"   语言: {config['language']}")
        print(f"   搜索深度: {config['search_depth']}")
        print(f"   API密钥: {'已设置' if config['api_key_provided'] else '未设置'}")
        
    except Exception as e:
        print(f"❌ 获取技能信息失败: {str(e)}")

def example_api_key_validation():
    """API密钥验证示例"""
    print("\n=== API密钥验证示例 ===")
    
    try:
        skill = TavilySearchSkill()
        
        # 验证API密钥
        if skill.validate_api_key():
            print("✅ API密钥有效")
            
            # 发送测试搜索
            result = skill.search("test", max_results=1)
            if result['success']:
                print("✅ API连接测试成功")
            else:
                print(f"⚠️ API连接测试失败: {result['error']}")
                
        else:
            print("❌ API密钥无效")
            print("💡 请检查 TAVILY_API_KEY 环境变量是否正确设置")
            
    except Exception as e:
        print(f"❌ API密钥验证失败: {str(e)}")

def example_multilingual_search():
    """多语言搜索示例"""
    print("\n=== 多语言搜索示例 ===")
    
    try:
        skill = TavilySearchSkill()
        
        # 多语言搜索示例
        search_queries = [
            ("中文", "人工智能"),
            ("英文", "artificial intelligence"),
            ("日文", "人工知能"),
            ("韩文", "인공지능"),
            ("法文", "intelligence artificielle")
        ]
        
        for language, query in search_queries:
            result = skill.search(query, max_results=2)
            
            if result['success']:
                print(f"🌐 {language} 搜索 '{query}': {result['results_count']} 个结果")
            else:
                print(f"❌ {language} 搜索失败: {result['error']}")
                
    except Exception as e:
        print(f"❌ 多语言搜索失败: {str(e)}")

def example_custom_search():
    """自定义搜索示例"""
    print("\n=== 自定义搜索示例 ===")
    
    try:
        skill = TavilySearchSkill({
            "max_results": 3,
            "language": "zh",
            "search_depth": "web",
            "include_raw_content": True
        })
        
        # 自定义搜索参数
        queries = [
            ("技术趋势", "2026年技术发展趋势"),
            ("财经资讯", "股票市场最新消息"),
            ("科学发现", "最近的科学突破")
        ]
        
        for category, query in queries:
            print(f"\n🔍 {category} - 搜索 '{query}':")
            
            result = skill.search(query)
            
            if result['success']:
                print(f"✅ 找到 {result['results_count']} 个结果")
                
                for item in result['results']:
                    print(f"   {item['title']}")
                    print(f"   {item['snippet'][:100]}...")
                    print(f"   相关度: {item['score']:.2f}")
            else:
                print(f"❌ 搜索失败: {result['error']}")
                
    except Exception as e:
        print(f"❌ 自定义搜索失败: {str(e)}")

def run_all_examples():
    """运行所有示例"""
    print("🔍 Tavily Search Skill 示例")
    print("=" * 50)
    
    try:
        example_basic_search()
        example_news_search()
        example_academic_search()
        example_skill_info()
        example_api_key_validation()
        example_multilingual_search()
        example_custom_search()
        
        print("\n" + "=" * 50)
        print("✅ 所有示例运行完成")
        print("\n💡 提示:")
        print("   - 请确保设置了 TAVILY_API_KEY 环境变量")
        print("   - 前往 https://tavily.com 获取API密钥")
        print("   - 查看完整文档: README.md")
        
    except Exception as e:
        print(f"❌ 示例运行失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_all_examples()