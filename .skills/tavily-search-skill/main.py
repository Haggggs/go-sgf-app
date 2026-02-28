"""
Tavily Search Skill - 主接口

简化使用的主入口文件
"""

import sys
from pathlib import Path

# 添加技能到路径
sys.path.append(str(Path(__file__).parent))

from __init__ import TavilySearchSkill

def main():
    """主入口函数"""
    print("🔍 Tavily Search Skill - 快速启动")
    print("=" * 40)
    
    try:
        # 创建技能实例
        skill = TavilySearchSkill({
            "max_results": 10,
            "language": "zh"
        })
        
        print("✅ 技能创建成功")
        print(f"📊 技能信息:")
        info = skill.get_skill_info()
        print(f"   - 名称: {info['name']}")
        print(f"   - 版本: {info['version']}")
        print(f"   - API密钥: {'已设置' if info['config']['api_key_provided'] else '未设置'}")
        print()
        
        # 如果没有API密钥，提示用户
        if not info['config']['api_key_provided']:
            print("❌ 未检测到 TAVILY_API_KEY 环境变量")
            print("💡 请按以下步骤设置:")
            print("   1. 前往 https://tavily.com 注册账户")
            print("   2. 获取免费的API密钥")
            print("   3. 设置环境变量:")
            print("      export TAVILY_API_KEY='your-api-key'")
            print("   4. 重新运行此程序")
            return
        
        print("🎯 可用功能:")
        print("   1. 基础搜索")
        print("   2. 新闻搜索") 
        print("   3. 学术搜索")
        print("   4. 热门话题")
        print("   5. 技能信息")
        print()
        
        # 用户交互
        while True:
            try:
                choice = input("请选择功能 (1-5, q退出): ").strip()
                
                if choice.lower() == 'q':
                    print("👋 退出程序")
                    break
                
                elif choice == '1':
                    # 基础搜索
                    query = input("请输入搜索关键词: ").strip()
                    if query:
                        result = skill.search(query)
                        if result['success']:
                            print(f"\n🔍 搜索结果: {result['results_count']} 条")
                            print(f"⏱️ 响应时间: {result['response_time']:.3f}秒")
                            print()
                            
                            for i, item in enumerate(result['results'][:5], 1):
                                print(f"{i}. {item['title']}")
                                print(f"   {item['snippet'][:100]}...")
                                print(f"   {item['url']}")
                                print()
                        else:
                            print(f"❌ 搜索失败: {result['error']}")
                
                elif choice == '2':
                    # 新闻搜索
                    query = input("请输入新闻搜索关键词: ").strip()
                    if query:
                        result = skill.news_search(query)
                        if result['success']:
                            print(f"\n📰 新闻结果: {result['results_count']} 条")
                            print()
                            
                            for i, item in enumerate(result['results'][:5], 1):
                                print(f"{i}. {item['title']}")
                                print(f"   {item['snippet'][:150]}...")
                                print()
                        else:
                            print(f"❌ 新闻搜索失败: {result['error']}")
                
                elif choice == '3':
                    # 学术搜索
                    query = input("请输入学术搜索关键词: ").strip()
                    if query:
                        result = skill.academic_search(query)
                        if result['success']:
                            print(f"\n🔬 学术结果: {result['results_count']} 条")
                            print()
                            
                            for i, item in enumerate(result['results'][:5], 1):
                                print(f"{i}. {item['title']}")
                                print(f"   {item['snippet'][:150]}...")
                                print()
                        else:
                            print(f"❌ 学术搜索失败: {result['error']}")
                
                elif choice == '4':
                    # 热门话题
                    result = skill.get_trending_topics("CN")
                    if result['success']:
                        topics = result.get('topics', [])
                        print(f"\n🔥 当前热门话题 ({len(topics)} 个):")
                        print()
                        
                        for i, topic in enumerate(topics[:10], 1):
                            print(f"{i}. {topic}")
                        print()
                    else:
                        print(f"❌ 获取热门话题失败: {result['error']}")
                
                elif choice == '5':
                    # 技能信息
                    info = skill.get_skill_info()
                    print(f"\n🔧 技能信息:")
                    print(f"   名称: {info['name']}")
                    print(f"   版本: {info['version']}")
                    print(f"   支持语言: {info['supported_languages']}")
                    print(f"   支持功能: {info['capabilities']}")
                    print(f"   最大结果数: {info['max_query_length']}")
                    print()
                
                else:
                    print("❌ 无效选择，请输入 1-5 或 q")
                
                print("\n" + "=" * 40)
                
            except KeyboardInterrupt:
                print("\n👋 用户中断，退出程序")
                break
            except Exception as e:
                print(f"❌ 发生错误: {str(e)}")
                print()
        
    except Exception as e:
        print(f"❌ 程序启动失败: {str(e)}")
        print()
        print("💡 解决方案:")
        print("   1. 检查是否已安装依赖: pip install requests")
        print("   2. 检查是否设置了API密钥: export TAVILY_API_KEY='your-api-key'")
        print("   3. 查看 README.md 获取更多帮助")
        print("   4. 运行 python examples.py 查看示例")

if __name__ == "__main__":
    main()