#!/usr/bin/env python3
"""
Skill演示脚本 - 展示embedding-news-manager的所有功能
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from knowledge_base_manager import EmbeddingManager
from daily_news_summary import TodaysNewsSummary

def demo_embedding_manager():
    """演示embedding管理功能"""
    print("🚀 嵌入模型管理演示")
    print("=" * 80)
    
    # 初始化管理器
    manager = EmbeddingManager()
    
    # 环境设置
    print("1️⃣ 环境检查...")
    if manager.setup_environment():
        print("✅ 环境检查通过")
    else:
        print("❌ 环境检查失败")
        return
    
    # 加载模型
    print("\n2️⃣ 模型加载...")
    if manager.load_model():
        print("✅ 模型加载成功")
    else:
        print("❌ 模型加载失败")
        return
    
    # 测试模型
    print("\n3️⃣ 模型测试...")
    if manager.test_model():
        print("✅ 模型测试通过")
    else:
        print("❌ 模型测试失败")
    
    # 设置数据库
    print("\n4️⃣ 向量数据库设置...")
    if manager.setup_vector_db("demo_knowledge"):
        print("✅ 数据库设置成功")
    else:
        print("❌ 数据库设置失败")
        return
    
    # 添加示例文档
    print("\n5️⃣ 添加知识库文档...")
    sample_docs = [
        {
            "title": "Embedding模型应用指南",
            "content": "Embedding模型是人工智能领域的核心技术，能够将文本转换为向量表示。主要应用包括智能搜索、文档分类、内容推荐、情感分析等。",
            "category": "技术",
            "tags": ["AI", "Embedding", "机器学习"]
        },
        {
            "title": "工作流程优化",
            "content": "高效工作流程的关键在于自动化和智能化。建立例行程序，使用工具自动化重复性工作，专注创造性任务，定期回顾和优化流程。",
            "category": "工作效率",
            "tags": ["时间管理", "流程优化"]
        },
        {
            "title": "Python开发最佳实践",
            "content": "遵循PEP 8编码规范，使用有意义的函数和变量名，添加适当注释。性能优化包括使用生成器、避免不必要的全局变量、选择合适数据结构。",
            "category": "技术",
            "tags": ["Python", "编程", "开发规范"]
        }
    ]
    
    documents = [doc["content"] for doc in sample_docs]
    metadatas = sample_docs
    
    if manager.add_documents(documents, metadatas):
        print("✅ 文档添加成功")
    else:
        print("❌ 文档添加失败")
        return
    
    # 演示搜索
    print("\n6️⃣ 语义搜索演示...")
    queries = ["如何提升工作效率", "Python编程技巧", "Embedding应用"]
    
    for query in queries:
        results = manager.search(query, top_k=2)
        print(f"\n查询: '{query}'")
        if results:
            for i, result in enumerate(results, 1):
                metadata = result['metadata']
                print(f"   {i}. {metadata['title']} (相似度: {result['similarity']:.2f})")
        else:
            print("   未找到相关内容")
    
    # 显示统计信息
    print("\n7️⃣ 统计信息...")
    stats = manager.get_statistics()
    if 'error' not in stats:
        print(f"   📄 文档总数: {stats['total_documents']}")
        print(f"   📚 分类数量: {stats['categories_count']}")
        print(f"   📂 分类列表: {', '.join(stats['categories'].keys())}")
    else:
        print(f"   ❌ 获取统计失败: {stats['error']}")
    
    print("\n🎉 嵌入模型管理演示完成!")

def demo_news_summary():
    """演示新闻汇总功能"""
    print("\n📰 新闻汇总系统演示")
    print("=" * 80)
    
    # 生成新闻汇总
    print("1️⃣ 生成今日新闻...")
    news_summary = TodaysNewsSummary()
    news_data = news_summary.generate_summary_report()
    
    # 显示统计信息
    print("\n2️⃣ 汇总统计...")
    total_news = sum(len(news_list) for news_list in news_data.values())
    print(f"   📰 总新闻数: {total_news} 条")
    print(f"   🌍 国际头条: {len(news_data['international'])} 条")
    print(f"   🇨🇳 国内要闻: {len(news_data['domestic'])} 条")
    print(f"   ⚖️ 时政新闻: {len(news_data['politics'])} 条")
    print(f"   ⚽ 体育新闻: {len(news_data['sports'])} 条")
    print(f"   💻 科技新闻: {len(news_data['tech'])} 条")
    print(f"   💰 财经新闻: {len(news_data['finance'])} 条")
    
    # 显示部分新闻示例
    print("\n3️⃣ 新闻示例展示...")
    categories = {
        "international": "🌍 国际头条",
        "domestic": "🇨🇳 国内要闻"
    }
    
    for category, title in categories.items():
        print(f"\n{title}:")
        news_list = news_data[category]
        for i, news in enumerate(news_list[:2], 1):
            print(f"   {i}. {news['title']}")
            print(f"      来源: {news['source']}")
    
    print("\n🎉 新闻汇总演示完成!")
    print("💾 详细报告已保存到 /reports/ 目录")

def main():
    """主演示函数"""
    print("🎯 Embedding News Manager Skill 演示")
    print("=" * 100)
    print("这个技能包含了:")
    print("• 嵌入模型管理和语义搜索")
    print("• 个人知识库构建")
    print("• 每日新闻汇总生成")
    print("• 国际媒体源整合")
    print("• 定时任务管理")
    print("=" * 100)
    
    try:
        # 演示嵌入管理功能
        demo_embedding_manager()
        
        # 演示新闻汇总功能
        demo_news_summary()
        
        print("\n🎊 所有演示完成!")
        print("✅ Skill已成功创建并可以正常使用")
        print("📁 技能位置: /Users/galthran2027/.openclaw/workspace/skills/embedding-news-manager/")
        print("🚀 您现在可以在其他项目中重复使用这些功能了!")
        
    except Exception as e:
        print(f"❌ 演示过程中出现错误: {e}")
        print("请检查依赖包是否正确安装")

if __name__ == "__main__":
    main()