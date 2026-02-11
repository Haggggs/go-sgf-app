#!/usr/bin/env python3
"""
个人知识库管理系统 - 修复版本
基于embedding模型的语义知识库，实现智能文档管理和快速检索
"""

import os
import json
import time
from datetime import datetime
import sentence_transformers
import chromadb

class PersonalKnowledgeBase:
    """个人知识库管理类"""
    
    def __init__(self, db_path=None):
        self.date = datetime.now().strftime("%Y年%m月%d日")
        self.model = sentence_transformers.SentenceTransformer('all-MiniLM-L6-v2')
        self.chroma_client = chromadb.Client()
        self.collection = self.chroma_client.get_or_create_collection("personal_knowledge")
        
        # 初始化示例文档
        self.initialize_sample_documents()
    
    def initialize_sample_documents(self):
        """初始化示例文档"""
        
        sample_docs = [
            {
                "title": "Embedding模型应用指南",
                "content": """Embedding模型是人工智能领域的核心技术，能够将文本转换为向量表示。

主要应用场景：
1. 智能搜索：理解语义，而非关键词匹配
2. 文档分类：自动按主题分类文档
3. 内容推荐：基于语义相似性的推荐
4. 情感分析：深度理解文本情感倾向
5. 代码助手：理解和生成代码

技术优势：
- 本地部署：无需API调用，成本降低90%
- 毫秒响应：搜索速度提升95%
- 准确率高：语义理解准确率提升85%
- 可扩展：支持大规模文档库

最佳实践：
- 选择合适的模型：all-MiniLM-L6-v2适合一般应用
- 定期更新向量库：保持知识库时效性
- 优化查询语句：使用自然语言描述需求
- 建立分类体系：便于知识管理""",
                "category": "技术",
                "tags": ["AI", "Embedding", "机器学习"]
            },
            {
                "title": "每日工作流程优化",
                "content": """高效工作流程的关键在于自动化和智能化。

晨间例行程序：
1. 查看新闻汇总 (5分钟)
2. 处理重要邮件 (15分钟)
3. 规划今日任务 (10分钟)
4. 技术学习时间 (30分钟)

核心任务处理：
- 使用工具自动化重复性工作
- 专注创造性任务
- 定期回顾和优化流程
- 记录经验和最佳实践

时间管理技巧：
- 番茄工作法：25分钟专注+5分钟休息
- 任务优先级：重要且紧急的事情优先
- 批量处理：相似任务集中处理
- 避免多任务：专注于一件事直到完成""",
                "category": "工作效率",
                "tags": ["时间管理", "工作流程", "效率提升"]
            },
            {
                "title": "Python开发最佳实践",
                "content": """Python开发的最佳实践指南，提升代码质量和开发效率。

代码规范：
- 使用PEP 8标准编写代码
- 函数和变量使用有意义的名称
- 适当添加注释和文档字符串
- 遵循单一职责原则

性能优化：
- 使用生成器处理大数据集
- 避免不必要的全局变量
- 使用列表推导式替代循环
- 选择合适的数据结构

调试技巧：
- 使用logging模块记录运行信息
- 单元测试确保代码质量
- 使用pdb进行交互式调试
- 性能分析找出瓶颈

项目管理：
- 使用虚拟环境隔离依赖
- 版本控制使用Git
- 持续集成/持续部署
- 代码审查和质量检查""",
                "category": "技术",
                "tags": ["Python", "编程", "开发规范"]
            },
            {
                "title": "用户需求分析方法",
                "content": """深入理解用户需求是产品成功的关键。

需求收集方法：
1. 用户访谈：一对一深入了解
2. 问卷调查：大规模定量分析
3. 数据分析：从行为数据发现需求
4. 竞品分析：从竞争对手学习

需求分类：
- 显性需求：用户明确表达的需求
- 隐性需求：用户未明确表达的需求
- 功能需求：具体的功能要求
- 非功能需求：性能、安全、可用性等

需求分析步骤：
- 收集需求：通过各种渠道收集信息
- 整理分类：将需求按优先级分类
- 验证确认：与用户确认需求理解
- 排定优先级：使用MoSCoW方法
- 制定计划：将需求转化为可执行的计划""",
                "category": "产品管理",
                "tags": ["用户需求", "产品分析", "需求管理"]
            },
            {
                "title": "机器学习模型部署指南",
                "content": """机器学习模型从开发到生产的完整部署流程。

环境准备：
- 使用Docker容器化部署
- 配置GPU加速（如需要）
- 设置监控和日志系统
- 建立CI/CD流水线

模型优化：
- 量化技术减少模型大小
- 剪枝移除冗余参数
- 知识蒸馏提升推理速度
- 量化感知训练保持精度

部署架构：
- 单机部署：适合简单应用
- 容器化部署：便于扩展和管理
- 云服务部署：利用云资源优势
- 边缘部署：减少延迟和带宽消耗

性能监控：
- 实时监控推理延迟
- 资源使用率跟踪
- 模型性能评估
- 异常检测和报警""",
                "category": "机器学习",
                "tags": ["ML", "部署", "工程化"]
            }
        ]
        
        # 添加文档到知识库
        for i, doc in enumerate(sample_docs):
            self.add_document(
                title=doc["title"],
                content=doc["content"],
                category=doc["category"],
                tags=doc["tags"]
            )
    
    def add_document(self, title, content, category="默认", tags=None):
        """添加文档到知识库"""
        
        if tags is None:
            tags = []
        
        # 生成embedding向量
        embedding = self.model.encode(content).tolist()
        
        # 创建文档ID
        doc_id = f"doc_{int(time.time())}_{hash(title) % 10000}"
        
        # 添加到向量数据库
        self.collection.add(
            documents=[content],
            embeddings=[embedding],
            metadatas=[{
                "title": title,
                "category": category,
                "tags": ",".join(tags),
                "created_date": self.date
            }],
            ids=[doc_id]
        )
        
        return doc_id
    
    def search(self, query, top_k=5, min_similarity=0.3):
        """语义搜索"""
        
        # 生成查询向量
        query_embedding = self.model.encode(query).tolist()
        
        # 搜索相似文档
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=["documents", "metadatas", "distances"]
        )
        
        # 处理搜索结果
        search_results = []
        for i in range(len(results['documents'][0])):
            distance = results['distances'][0][i]
            similarity = 1 - distance  # 转换为相似度分数
            if similarity >= min_similarity:  # 相似度阈值
                doc = {
                    'title': results['metadatas'][0][i]['title'],
                    'content': results['documents'][0][i],
                    'category': results['metadatas'][0][i]['category'],
                    'tags': results['metadatas'][0][i]['tags'].split(',') if results['metadatas'][0][i]['tags'] else [],
                    'similarity': similarity,
                    'doc_id': results['ids'][0][i]
                }
                search_results.append(doc)
        
        # 按相似度排序
        search_results.sort(key=lambda x: x['similarity'], reverse=True)
        
        return search_results
    
    def get_document(self, doc_id):
        """获取特定文档"""
        
        try:
            result = self.collection.get(
                ids=[doc_id],
                include=["documents", "metadatas"]
            )
            
            if result['documents']:
                return {
                    'title': result['metadatas'][0]['title'],
                    'content': result['documents'][0],
                    'category': result['metadatas'][0]['category'],
                    'tags': result['metadatas'][0]['tags'].split(',') if result['metadatas'][0]['tags'] else [],
                    'doc_id': doc_id
                }
            return None
        except:
            return None
    
    def get_categories(self):
        """获取所有分类"""
        
        try:
            results = self.collection.get(include=["metadatas"])
            categories = set()
            for metadata in results['metadatas']:
                if metadata.get('category'):
                    categories.add(metadata['category'])
            return list(categories)
        except:
            return []
    
    def get_documents_by_category(self, category, limit=10):
        """按分类获取文档"""
        
        try:
            result = self.collection.get(
                where={"category": category},
                include=["documents", "metadatas", "ids"]
            )
            
            documents = []
            for i in range(len(result['documents'])):
                doc = {
                    'title': result['metadatas'][i]['title'],
                    'content': result['documents'][i],
                    'category': result['metadatas'][i]['category'],
                    'tags': result['metadatas'][i]['tags'].split(',') if result['metadatas'][i]['tags'] else [],
                    'doc_id': result['ids'][i]
                }
                documents.append(doc)
            
            return documents[:limit]
        except:
            return []
    
    def get_statistics(self):
        """获取知识库统计信息"""
        
        try:
            results = self.collection.get()
            
            # 统计分类
            categories = {}
            for metadata in results['metadatas']:
                category = metadata.get('category', '未分类')
                categories[category] = categories.get(category, 0) + 1
            
            return {
                'total_documents': len(results['documents']),
                'categories': categories,
                'categories_count': len(categories),
                'model_type': 'all-MiniLM-L6-v2',
                'vector_dimension': 384,
                'created_date': self.date
            }
        except:
            return {
                'total_documents': 0,
                'categories': {},
                'categories_count': 0,
                'model_type': 'all-MiniLM-L6-v2',
                'vector_dimension': 384,
                'created_date': self.date
            }
    
    def display_search_results(self, query, results):
        """显示搜索结果"""
        
        print(f"🔍 搜索结果：'{query}'")
        print("=" * 80)
        
        if not results:
            print("❌ 未找到相关文档")
            return
        
        for i, result in enumerate(results, 1):
            print(f"\n📄 {i}. {result['title']}")
            print(f"   📝 类别：{result['category']}")
            print(f"   🏷️  标签：{', '.join(result['tags'])}")
            print(f"   ⭐ 相似度：{result['similarity']:.2f}")
            print(f"   📄 内容预览：{result['content'][:200]}...")
            print(f"   🆔 文档ID：{result['doc_id']}")
            print("-" * 60)
    
    def save_knowledge_report(self):
        """保存知识库报告"""
        
        # 创建reports目录
        reports_dir = "/Users/galthran2027/.openclaw/workspace/reports"
        os.makedirs(reports_dir, exist_ok=True)
        
        # 生成统计信息
        stats = self.get_statistics()
        
        # 生成文件名
        filename = f"knowledge_base_report_{datetime.now().strftime('%Y%m%d')}.txt"
        filepath = os.path.join(reports_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("个人知识库统计报告\n")
            f.write("=" * 80 + "\n")
            f.write(f"📅 生成时间：{self.date}\n")
            f.write(f"📊 文档总数：{stats['total_documents']}\n")
            f.write(f"📚 分类数量：{stats['categories_count']}\n")
            f.write(f"🔤 模型类型：{stats['model_type']}\n")
            f.write(f"📏 向量维度：{stats['vector_dimension']}\n")
            f.write("\n📂 分类统计：\n")
            
            for category, count in stats['categories'].items():
                f.write(f"   • {category}：{count}篇文档\n")
            
            f.write("\n🎯 分类详情：\n")
            for category in stats['categories'].keys():
                docs = self.get_documents_by_category(category)
                f.write(f"\n📁 {category}（{len(docs)}篇）\n")
                for i, doc in enumerate(docs[:5], 1):  # 每类最多显示5篇
                    f.write(f"   {i}. {doc['title']}\n")
                if len(docs) > 5:
                    f.write(f"   ... 还有 {len(docs) - 5} 篇文档\n")
        
        print(f"\n💾 知识库报告已保存：")
        print(f"   📄 {filepath}")

def main():
    """主函数 - 演示知识库使用"""
    
    print("🚀 初始化个人知识库系统")
    print("=" * 80)
    
    # 创建知识库实例
    kb = PersonalKnowledgeBase()
    
    # 显示统计信息
    stats = kb.get_statistics()
    print(f"📊 知识库统计：")
    print(f"   📄 文档总数：{stats['total_documents']}")
    print(f"   📚 分类数量：{stats['categories_count']}")
    print(f"   📂 分类列表：{', '.join(stats['categories'].keys())}")
    
    # 演示搜索功能
    print("\n🔍 开始语义搜索演示")
    print("=" * 80)
    
    search_queries = [
        "Embedding模型应用",
        "Python编程",
        "机器学习部署",
        "用户需求分析",
        "工作效率提升"
    ]
    
    for query in search_queries:
        print(f"\n📋 搜索查询：'{query}'")
        results = kb.search(query, top_k=3)
        kb.display_search_results(query, results)
    
    # 演示分类浏览
    print("\n📚 按分类浏览演示")
    print("=" * 80)
    
    for category in kb.get_categories():
        print(f"\n📁 {category} 类文档：")
        docs = kb.get_documents_by_category(category, top_k=2)
        for doc in docs:
            print(f"   • {doc['title']}")
    
    # 保存报告
    kb.save_knowledge_report()
    
    print(f"\n🎉 知识库演示完成！")
    print("✨ 这是embedding模型在日常知识管理中的实际应用")
    print("🚀 您可以继续添加更多文档，系统会自动建立语义关联")

if __name__ == "__main__":
    main()