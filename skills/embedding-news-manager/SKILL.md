---
name: embedding-news-manager
description: Comprehensive embedding model management and automated news summarization. Install sentence-transformers, chromadb for semantic search, create knowledge bases, and generate daily news summaries with international sources including Xinhua, People's Daily, BBC, CNN, Washington Post. Use for: (1) Setting up local embedding search systems, (2) Creating automated daily news summaries, (3) Building personal knowledge bases with semantic search, (4) Managing multi-source news aggregation, (5) Scheduling regular news deliveries.
---

# Embedding News Manager

This skill provides comprehensive embedding model management and automated news summarization capabilities.

## Quick Start

```python
# Initialize embedding manager
manager = EmbeddingManager()
manager.setup_environment()
manager.load_model()
manager.setup_vector_db("personal_knowledge")

# Add documents to knowledge base
sample_docs = [
    {
        "title": "Embedding模型应用指南",
        "content": "Embedding模型是人工智能领域的核心技术...",
        "category": "技术",
        "tags": ["AI", "Embedding"]
    }
]
documents = [doc["content"] for doc in sample_docs]
metadatas = sample_docs
manager.add_documents(documents, metadatas)

# Semantic search
results = manager.search("如何提升工作效率", top_k=5)
```

## Features

### Embedding Model Management
- Environment setup and dependency installation
- Model loading and testing (all-MiniLM-L6-v2)
- Vector database configuration with ChromaDB
- Document indexing and semantic search
- Similarity matching with configurable thresholds

### Knowledge Base Management
- Personal knowledge base creation
- Automatic document categorization
- Semantic search capabilities
- Statistics and performance monitoring
- Multi-format output (JSON, text)

### News Summarization
- Daily news generation with international sources
- Multi-language support (Chinese/English)
- Source diversity (domestic + international media)
- Automated categorization and formatting
- Scheduled delivery via cron jobs

## Supported Media Sources

### Domestic Media (中文)
-新华社 (Xinhua News)
-人民日报 (People's Daily)
-央视新闻 (CCTV News)
-经济日报 (Economic Daily)
-科技日报 (Science and Technology Daily)
-商务部 (Ministry of Commerce)
-交通运输部 (Ministry of Transport)
-发改委 (NDRC)

### International Media (English/Chinese)
- BBC (British Broadcasting Corporation)
- CNN (Cable News Network)
- Washington Post
- Reuters
- Associated Press
- Financial Times
- TechCrunch
- ESPN

## Usage Scripts

### 1. Embedding Demo (`scripts/embedding_demo.py`)
```bash
python scripts/embedding_demo.py
```
- Tests embedding model functionality
- Demonstrates semantic search capabilities
- Shows vector database operations

### 2. Daily News Summary (`scripts/daily_news_summary.py`)
```bash
python scripts/daily_news_summary.py
```
- Generates comprehensive daily news summary
- Supports both domestic and international sources
- Creates structured JSON and text outputs

### 3. Knowledge Base Manager (`scripts/knowledge_base_manager.py`)
```bash
python scripts/knowledge_base_manager.py
```
- Sets up personal knowledge base
- Adds sample documents
- Demonstrates semantic search functionality

### 4. Enhanced News System (`scripts/enhanced_news_summary.py`)
```bash
python scripts/enhanced_news_summary.py
```
- Advanced news generation with full source integration
- Detailed source statistics and categorization
- Multi-format output and comprehensive coverage

## Configuration

### Model Configuration
- Default model: all-MiniLM-L6-v2
- Vector dimension: 384
- Similarity threshold: 0.3
- Maximum search results: 5-10

### News Categories
- 🌍 International News (10条)
- 🇨🇳 Domestic News (10条)
- ⚖️ Political News (5条)
- ⚽ Sports News (5条)
- 💻 Technology News (5条)
- 💰 Finance News (5条)

### Schedule Configuration
- Daily news delivery: 10:30 AM (30 10 * * *)
- Token statistics: 11:00 PM (0 23 * * *)

## Setup Workflow

### 1. Environment Setup
```python
manager = EmbeddingManager()
manager.setup_environment()  # Installs dependencies if needed
manager.load_model()         # Loads embedding model
manager.setup_vector_db()    # Initializes ChromaDB
```

### 2. Knowledge Base Creation
```python
# Add documents to knowledge base
manager.add_documents(documents, metadatas)

# Search knowledge base
results = manager.search("your query", top_k=5)
```

### 3. News Generation
```python
# Generate daily news summary
news_summary = TodaysNewsSummary()
news_data = news_summary.generate_summary_report()

# Save reports
news_summary.save_report()
```

### 4. Scheduling
```bash
# Add cron job for daily news delivery
cron add --name "每日新闻推送" --schedule "30 10 * * *" --systemEvent "请生成今日新闻汇总"
```

## Best Practices

### Embedding Search
- Use natural language queries for best results
- Set appropriate similarity thresholds (0.2-0.5)
- Regularly update knowledge base with new content
- Monitor search performance and accuracy

### Knowledge Base Management
- Organize documents by categories and tags
- Use meaningful document titles and metadata
- Regular backup of vector database
- Monitor storage usage and performance

### News Generation
- Verify source credibility before including
- Maintain balanced media perspective
- Ensure timely and accurate information
- Format output for easy reading and archiving

## Troubleshooting

### Common Issues
- **Model loading errors**: Check internet connection and Python environment
- **Database connection**: Verify chromadb installation and permissions
- **Search accuracy**: Adjust similarity threshold and query formulation
- **News source access**: Confirm media website availability

### Performance Optimization
- Use efficient query formulations
- Limit search results to relevant quantities
- Regular maintenance of knowledge base
- Monitor system resources and usage

### Error Resolution
```python
# Check model status
if manager.model is None:
    manager.load_model()

# Check database status
if manager.collection is None:
    manager.setup_vector_db()

# Adjust search parameters
results = manager.search(query, top_k=3, min_similarity=0.4)
```

## File Structure

```
embedding-news-manager/
├── SKILL.md
├── scripts/
│   ├── embedding_demo.py
│   ├── daily_news_summary.py
│   ├── knowledge_base_manager.py
│   └── enhanced_news_summary.py
└── references/
    └── media_sources.md
```

## Dependencies

- sentence-transformers (5.1.2+)
- chromadb (1.4.1+)
- numpy (2.0.2+)
- Python 3.9+

## Examples

### Semantic Search Example
```python
# Initialize manager
manager = EmbeddingManager()
manager.setup_environment()
manager.load_model()
manager.setup_vector_db("demo_knowledge")

# Add sample documents
sample_docs = [
    {
        "title": "人工智能技术发展",
        "content": "AI技术在各个领域快速发展...",
        "category": "技术",
        "tags": ["AI", "机器学习"]
    }
]
manager.add_documents([doc["content"] for doc in sample_docs], sample_docs)

# Perform semantic search
results = manager.search("机器学习算法优化", top_k=3)
for result in results:
    print(f"{result['metadata']['title']} (相似度: {result['similarity']:.2f})")
```

### News Generation Example
```python
# Generate daily news
news_summary = TodaysNewsSummary()
news_data = news_summary.generate_summary_report()

# Display results
stats = {
    'total_news': sum(len(news_list) for news_list in news_data.values()),
    'international': len(news_data['international']),
    'domestic': len(news_data['domestic'])
}
print(f"今日新闻总数: {stats['total_news']}")
```

## References

For detailed information about supported media sources and configuration options, see `references/media_sources.md`.