#!/usr/bin/env python3
"""
QMD Embedding模型本地向量搜索示例
用于提高效率，节省token
"""

import numpy as np
import os
from typing import List, Dict, Any

class SimpleEmbeddingModel:
    """简化的embedding模型，可用于演示"""
    
    def __init__(self, dimension: int = 384):
        self.dimension = dimension
        print(f"🚀 初始化简易embedding模型，维度: {dimension}")
    
    def encode(self, texts: List[str]) -> np.ndarray:
        """将文本编码为向量"""
        # 这里使用简化的编码方法用于演示
        vectors = []
        for text in texts:
            # 基于文本长度和字符的简单编码
            vec = np.random.rand(self.dimension)
            # 根据文本内容调整向量（简化演示）
            for i, char in enumerate(text):
                vec[int(i % self.dimension)] += ord(char) % 100
            vectors.append(vec / np.linalg.norm(vec))  # 归一化
        
        return np.array(vectors)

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
    
    def search(self, query: str, top_k: int = 3) -> List[Dict]:
        """搜索相似文档"""
        if not self.documents:
            return []
        
        # 编码查询
        query_vector = self.model.encode([query])[0]
        
        # 计算相似度
        similarities = []
        for i, doc_vector in enumerate(self.vectors):
            sim = np.dot(query_vector, doc_vector)  # 余弦相似度
            similarities.append((sim, i))
        
        # 排序并返回结果
        similarities.sort(reverse=True)
        results = []
        
        for sim, idx in similarities[:top_k]:
            results.append({
                "similarity": float(sim),
                "document": self.documents[idx],
                "metadata": self.metadatas[idx]
            })
        
        return results

def main():
    """主函数演示"""
    print("🔍 QMD Embedding模型本地向量搜索演示")
    print("=" * 50)
    
    # 初始化模型
    embedding_model = SimpleEmbeddingModel(dimension=384)
    
    # 创建向量搜索实例
    vector_search = VectorSearch(embedding_model)
    
    # 示例文档集
    documents = [
        "人工智能是计算机科学的重要分支",
        "机器学习让计算机能够从数据中学习",
        "深度神经网络模拟人脑的工作方式",
        "自然语言处理让机器理解人类语言",
        "计算机视觉使机器能够识别图像",
        "强化学习通过试错来学习最优策略",
        "数据科学结合统计与机器学习方法",
        "大数据技术处理海量信息",
        "云计算提供可扩展的计算资源",
        "区块链技术确保数据安全性"
    ]
    
    # 添加文档到向量存储
    vector_search.add_documents(documents)
    
    # 演示搜索
    queries = [
        "机器学习是什么",
        "图像识别技术",
        "数据科学应用",
        "计算机如何理解语言"
    ]
    
    print("\n🔎 开始搜索演示:")
    print("=" * 30)
    
    for query in queries:
        print(f"\n📋 查询: '{query}'")
        results = vector_search.search(query, top_k=2)
        
        for i, result in enumerate(results):
            print(f"  {i+1}. 相似度: {result['similarity']:.3f}")
            print(f"     文档: {result['document']}")
            print(f"     元数据: {result['metadata']}")
    
    print("\n✅ 嵌入模型搜索演示完成！")
    print("\n💡 使用此方法的优点:")
    print("  • 本地运行，无需网络连接")
    print("  • 搜索速度快，响应及时")
    print("  • 节省token，降低API调用成本")
    print("  • 保护数据隐私，信息不上传")
    print("  • 可自定义优化，适应特定领域")

if __name__ == "__main__":
    main()