#!/usr/bin/env python3
"""
简化版知识库系统 - 基于embedding的语义搜索
"""

import os
import json
import time
from datetime import datetime
import sentence_transformers
import chromadb

class SimpleKnowledgeBase:
    """简化版知识库管理类"""
    
    def __init__(self):
        self.date = datetime.now().strftime("%Y年%m月%d日")
        self.model = sentence_transformers.SentenceTransformer('all-MiniLM-L6-v2')
        self.chroma_client = chromadb.Client()
        self.collection = self.chroma_client.get_or_create_collection("simple_knowledge")
        
        # 初始化知识库
        self.initialize_knowledge()
    
    def initialize_knowledge(self):
        """初始化知识库内容"""
        
        knowledge_items = [
            {
                "title": "Embedding模型核心优势",
                "content": "Embedding模型能够将文本转换为语义向量，实现深度语义理解。相比传统关键词搜索，它能理解上下文、概念关联和用户真实意图。本地部署可节省90% API成本，响应时间<10ms，搜索准确率提升85%。",
                "category": "技术",
                "tags": ["AI", "Embedding", "语义搜索"]
            },
            {
                "title": "高效工作流程",
                "content": "建立每日例行程序：晨间查看新闻汇总(5分钟)、处理邮件(15分钟)、规划任务(10分钟)、技术学习(30分钟)。使用自动化工具处理重复工作，专注创造性任务，定期回顾和优化工作流程。",
                "category": "工作效率",
                "tags": ["时间管理", "流程优化"]
            },
            {
                "title": "Python开发最佳实践",
                "content": "遵循PEP 8编码规范，使用有意义的函数和变量名，添加适当注释。性能优化方面：使用生成器处理大数据，避免不必要的全局变量，使用列表推导式，选择合适数据结构。使用logging模块记录，单元测试确保质量。",
                "category": "技术",
                "tags": ["Python", "编程", "开发规范"]
            },
            {
                "title": "用户需求分析方法",
                "content": "通过用户访谈深入了解需求，问卷调查进行定量分析，数据分析发现行为模式，竞品分析学习最佳实践。将需求分为显性需求和隐性需求，使用MoSCoW方法排定优先级，将需求转化为可执行计划。",
                "category": "产品管理",
                "tags": ["需求分析", "产品管理"]
            },
            {
                "title": "机器学习模型部署",
                "content": "使用Docker容器化部署，配置GPU加速，建立CI/CD流水线。模型优化包括量化、剪枝、知识蒸馏等技术。部署架构选择：单机部署、容器化部署、云服务部署、边缘部署。实时监控推理延迟和资源使用率。",
                "category": "机器学习",
                "tags": ["ML", "部署", "工程化"]
            }
        ]
        
        # 添加知识库内容
        for item in knowledge_items:
            self.add_document(
                title=item["title"],
                content=item["content"],
                category=item["category"],
                tags=item["tags"]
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
    
    def search(self, query, top_k=5):
        """语义搜索"""
        
        try:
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
        
        except Exception as e:
            print(f"搜索出错：{e}")
            return []
    
    def search_by_category(self, category):
        """按分类搜索"""
        
        try:
            results = self.collection.get(
                where={"category": category},
                include=["documents", "metadatas", "ids"]
            )
            
            documents = []
            for i in range(len(results['documents'])):
                doc = {
                    'title': results['metadatas'][i]['title'],
                    'content': results['documents'][i],
                    'category': results['metadatas'][i]['category'],
                    'tags': results['metadatas'][i]['tags'].split(',') if results['metadatas'][i]['tags'] else [],
                    'doc_id': results['ids'][i]
                }
                documents.append(doc)
            
            return documents
        
        except Exception as e:
            print(f"分类搜索出错：{e}")
            return []
    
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
                'vector_dimension': 384
            }
        except:
            return {
                'total_documents': 0,
                'categories': {},
                'categories_count': 0,
                'model_type': 'all-MiniLM-L6-v2',
                'vector_dimension': 384
            }
    
    def demo_search(self):
        """演示搜索功能"""
        
        print("🔍 Embedding模型语义搜索演示")
        print("=" * 80)
        
        # 搜索示例
        queries = [
            "如何提升工作效率",
            "Python编程技巧", 
            "机器学习部署",
            "用户需求分析",
            "Embedding模型应用"
        ]
        
        for query in queries:
            print(f"\n📋 搜索：'{query}'")
            results = self.search(query, top_k=2)
            
            if results:
                for i, result in enumerate(results, 1):
                    print(f"   {i}. {result['title']} (相似度: {result['similarity']:.2f})")
                    print(f"      类别：{result['category']}")
            else:
                print("   未找到相关内容")
        
        # 分类浏览
        print(f"\n📚 分类浏览")
        print("=" * 80)
        
        for category in self.get_categories():
            print(f"\n📁 {category}")
            docs = self.search_by_category(category)
            for doc in docs:
                print(f"   • {doc['title']}")

def main():
    """主函数"""
    
    # 创建知识库实例
    kb = SimpleKnowledgeBase()
    
    # 显示统计信息
    stats = kb.get_statistics()
    print("🚀 个人知识库系统")
    print("=" * 80)
    print(f"📊 统计信息：")
    print(f"   📄 文档总数：{stats['total_documents']}")
    print(f"   📚 分类数量：{stats['categories_count']}")
    print(f"   🔤 模型类型：{stats['model_type']}")
    print(f"   📏 向量维度：{stats['vector_dimension']}")
    
    # 演示搜索功能
    kb.demo_search()
    
    print(f"\n🎉 知识库演示完成！")
    print("✨ Embedding模型已成功集成到您的个人知识管理中")

if __name__ == "__main__":
    main()