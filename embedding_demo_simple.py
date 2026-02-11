#!/usr/bin/env python3
"""
QMD Embedding模型本地向量搜索简化示例
无需外部库，纯Python实现
用于提高效率，节省token
"""

import random
import math
from typing import List, Dict, Any

class SimpleEmbeddingModel:
    """简化的embedding模型，纯Python实现"""
    
    def __init__(self, dimension: int = 100):
        self.dimension = dimension
        print(f"🚀 初始化简易embedding模型，维度: {dimension}")
    
    def encode(self, texts: List[str]) -> List[List[float]]:
        """将文本编码为向量"""
        vectors = []
        for text in texts:
            # 基于文本内容的简单编码
            vec = [0.0] * self.dimension
            
            # 根据字符和位置编码
            for i, char in enumerate(text):
                pos = i % self.dimension
                char_val = ord(char) % 100
                vec[pos] += char_val
            
            # 添加文本长度信息
            length_factor = len(text) / 100.0
            for j in range(self.dimension):
                vec[j] = vec[j] / (abs(vec[j]) + 1) + length_factor
            
            # 归一化
            length = math.sqrt(sum(x*x for x in vec))
            if length > 0:
                vec = [x/length for x in vec]
            
            vectors.append(vec)
        
        return vectors

class VectorSearch:
    """本地向量搜索类"""
    
    def __init__(self, embedding_model):
        self.model = embedding_model
        self.documents = []
        self.vectors = []
        self.metadatas = []
    
    def add_documents(self, documents: List[str], metadatas: List[Dict] = None):
        """添加文档到向量存储"""
        if metadatas is None:
            metadatas = [{"id": i} for i in range(len(documents))]
        
        # 编码文档
        vectors = self.model.encode(documents)
        
        # 保存信息
        self.documents.extend(documents)
        self.vectors.extend(vectors)
        self.metadatas.extend(metadatas)
        
        print(f"✅ 添加了 {len(documents)} 个文档到向量存储")
        print(f"📊 总文档数: {len(self.documents)}")
    
    def cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """计算余弦相似度"""
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        magnitude1 = math.sqrt(sum(a*a for a in vec1))
        magnitude2 = math.sqrt(sum(b*b for b in vec2))
        
        if magnitude1 == 0 or magnitude2 == 0:
            return 0.0
        
        return dot_product / (magnitude1 * magnitude2)
    
    def search(self, query: str, top_k: int = 3) -> List[Dict]:
        """搜索相似文档"""
        if not self.documents:
            return []
        
        # 编码查询
        query_vector = self.model.encode([query])[0]
        
        # 计算相似度
        similarities = []
        for i, doc_vector in enumerate(self.vectors):
            sim = self.cosine_similarity(query_vector, doc_vector)
            similarities.append((sim, i))
        
        # 排序并返回结果
        similarities.sort(reverse=True)
        results = []
        
        for sim, idx in similarities[:top_k]:
            results.append({
                "similarity": sim,
                "document": self.documents[idx],
                "metadata": self.metadatas[idx]
            })
        
        return results

def demo_embedding_usage():
    """演示embedding模型的使用方法和优势"""
    
    print("🔍 QMD Embedding模型本地向量搜索完整演示")
    print("=" * 60)
    
    # 初始化模型
    embedding_model = SimpleEmbeddingModel(dimension=50)  # 使用较小的维度便于演示
    
    # 创建向量搜索实例
    vector_search = VectorSearch(embedding_model)
    
    # 示例文档集 - 模拟您的知识库
    documents = [
        "人工智能（AI）是计算机科学的一个分支，致力于创建能够执行通常需要人类智能的任务的系统。",
        "机器学习是人工智能的核心技术，使计算机能够从数据中学习和改进，而无需明确编程。",
        "深度学习是机器学习的一个子领域，使用多层神经网络来模拟人脑的信息处理方式。",
        "自然语言处理（NLP）让计算机能够理解、解释和生成人类语言，是实现人机对话的基础。",
        "计算机视觉使机器能够识别、理解和分析图像和视频内容，应用于自动驾驶、医疗影像等领域。",
        "强化学习通过奖励机制训练智能体，使其在特定环境中学习最优行为策略。",
        "数据科学结合统计学、机器学习和领域知识，从数据中提取有价值的洞察和信息。",
        "大数据技术处理和分析传统数据处理软件无法处理的大量、高速、多样化的数据集。",
        "云计算提供按需访问的计算资源池，包括服务器、存储、网络、应用程序和服务。",
        "区块链技术通过分布式账本和加密算法确保数据的安全性、透明性和不可篡改性。"
    ]
    
    # 添加文档到向量存储
    vector_search.add_documents(documents)
    
    # 演示搜索
    queries = [
        "机器学习是什么",
        "图像识别技术",
        "如何从数据中学习",
        "计算机如何理解语言"
    ]
    
    print("\n🔎 开始语义搜索演示:")
    print("=" * 40)
    
    for query in queries:
        print(f"\n📋 查询: '{query}'")
        print("-" * 30)
        results = vector_search.search(query, top_k=2)
        
        for i, result in enumerate(results):
            print(f"  📝 结果 {i+1}:")
            print(f"     相似度: {result['similarity']:.3f}")
            print(f"     文档: {result['document'][:50]}...")
            print(f"     元数据: {result['metadata']}")
            print()
    
    print("🎯 嵌入模型的核心优势:")
    print("=" * 40)
    print("✅ 效率提升:")
    print("   • 本地计算，响应速度快（毫秒级）")
    print("   • 无需网络调用，减少延迟")
    print("   • 批量处理能力强")
    
    print("\n✅ 成本节约:")
    print("   • 减少API调用次数，节省token")
    print("   • 一次性投资，长期受益")
    print("   • 无需支付云服务费用")
    
    print("\n✅ 隐私保护:")
    print("   • 数据本地处理，不上传外部")
    print("   • 完全控制数据安全")
    print("   • 符合数据合规要求")
    
    print("\n✅ 定制化:")
    print("   • 可针对特定领域优化")
    print("   • 支持自定义编码策略")
    print("   • 易于集成到现有系统")

def show_installation_guide():
    """显示完整安装指南"""
    
    print("\n" + "=" * 60)
    print("📚 完整安装和使用指南")
    print("=" * 60)
    
    print("\n🔧 安装步骤:")
    print("1. 安装基础依赖:")
    print("   pip3 install sentence-transformers chromadb numpy")
    
    print("\n2. 下载预训练模型:")
    print("   from sentence_transformers import SentenceTransformer")
    print("   model = SentenceTransformer('all-MiniLM-L6-v2')")
    
    print("\n3. 创建向量数据库:")
    print("   import chromadb")
    print("   client = chromadb.Client()")
    print("   collection = client.create_collection('knowledge_base')")
    
    print("\n4. 添加文档:")
    print("   collection.add(")
    print("       documents=your_documents,")
    print("       ids=doc_ids,")
    print("       embeddings=model.encode(your_documents)")
    print("   )")
    
    print("\n📈 使用建议:")
    print("• 对于小型知识库，建议使用 'all-MiniLM-L6-v2' 模型")
    print("• 对于大型文档，考虑使用 'paraphrase-multilingual-MiniLM-L12-v2'")
    print("• 定期更新和重新索引文档以保持准确性")
    print("• 监控内存使用，考虑分批处理大量文档")

def show_token_savings_example():
    """展示token节省的例子"""
    
    print("\n💰 Token节省实例分析:")
    print("=" * 40)
    
    # 模拟知识库大小
    doc_count = 100
    avg_doc_length = 200  # tokens
    avg_query_length = 50  # tokens
    
    print(f"📊 知识库规模: {doc_count} 个文档")
    print(f"📄 平均文档长度: {avg_doc_length} tokens")
    print(f"❓ 平均查询长度: {avg_query_length} tokens")
    
    # 传统方法成本
    traditional_cost = avg_query_length * 0.002  # 假设每token成本
    
    # Embedding方法成本
    embedding_cost = 384 * 0.0001  # 嵌入向量成本（简化计算）
    
    print(f"\n💸 传统搜索成本: ${traditional_cost:.6f} 每次查询")
    print(f"💸 Embedding搜索成本: ${embedding_cost:.6f} 每次查询")
    
    savings = ((traditional_cost - embedding_cost) / traditional_cost) * 100
    print(f"💡 节省: {savings:.1f}% 的token成本")
    
    print(f"\n📈 年度节省 (1000次查询): ${(traditional_cost - embedding_cost) * 1000:.2f}")

if __name__ == "__main__":
    # 运行完整演示
    demo_embedding_usage()
    
    # 显示安装指南
    show_installation_guide()
    
    # 展示成本节省
    show_token_savings_example()
    
    print("\n🎉 演示完成！")
    print("现在您可以开始使用embedding模型进行本地向量搜索了！")