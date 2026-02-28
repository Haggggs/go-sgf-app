# NewsAPI Skill - 完整文档

> 基于 NewsAPI 的高级新闻搜索技能

## 🎯 技能概述

这是一个高性能的新闻搜索技能，使用 NewsAPI 服务，提供实时、准确的新闻获取功能。支持多种搜索模式、分类浏览、内容过滤等功能，为您的项目提供强大的新闻信息服务。

## 🚀 快速开始

### 1. 获取API密钥
1. 访问 https://newsapi.org
2. 注册免费账户
3. 获取API密钥

### 2. 设置环境变量
```bash
export NEWSAPI_API_KEY="your-api-key-here"
```

### 3. 基本使用
```python
from skills.newsapi_skill import NewsAPISkill

# 创建技能实例
skill = NewsAPISkill()

# 获取头条新闻
headlines = skill.get_top_headlines(max_results=10)

if headlines["success"]:
    for article in headlines["articles"]:
        print(article["title"])
        print(article["description"])
```

## 📊 核心功能

### 1. 头条新闻
```python
# 获取头条新闻
headlines = skill.get_top_headlines(
    country="cn",      # 中国
    language="zh",     # 中文
    max_results=10    # 最大数量
)
```

### 2. 新闻搜索
```python
# 搜索特定关键词的新闻
search_result = skill.search_news(
    query="人工智能",
    language="zh",
    max_results=20,
    sort_by="publishedAt"
)
```

### 3. 分类新闻
```python
# 获取分类新闻
tech_news = skill.get_category_headlines("technology", max_results=5)
business_news = skill.get_category_headlines("business", max_results=5)
```

### 4. 热门新闻
```python
# 获取多个分类的热门新闻
trending = skill.get_trending_news(max_results=50)
```

### 5. 新闻摘要
```python
# 创建新闻摘要
topics = ["科技", "经济", "体育"]
digest = skill.create_news_digest(topics, max_results=5)
```

## 🎮 高级功能

### 内容过滤
```python
# 过滤新闻
filters = {
    "keywords": ["人工智能", "机器学习"],
    "date_range": {
        "start": "2026-02-01",
        "end": "2026-02-10"
    },
    "sources": ["bbc-news", "cnn"]
}

filtered_articles = skill.filter_news(articles, filters)
```

### 获取新闻来源
```python
# 获取所有中文新闻来源
sources = skill.get_sources(language="zh")

# 获取科技类新闻来源
tech_sources = skill.get_sources(category="technology", language="zh")
```

### 日期范围搜索
```python
# 指定日期范围搜索
result = skill.search_news(
    query="经济新闻",
    from_date="2026-02-01",
    to_date="2026-02-10"
)
```

## 🔧 配置选项

| 参数 | 类型 | 默认值 | 描述 |
|------|------|--------|------|
| `api_key` | str | None | NewsAPI API密钥 |
| `max_results` | int | 10 | 最大结果数 |
| `language` | str | "zh" | 新闻语言 |
| `country` | str | "cn" | 国家/地区 |
| `sort_by` | str | "publishedAt" | 排序方式 |
| `page_size` | int | 20 | 分页大小 |
| `timeout` | int | 10 | 请求超时时间 |

### 支持的语言
- 中文 (zh), 英文 (en), 西班牙语 (es)
- 法语 (fr), 德语 (de), 意大利语 (it)
- 葡萄牙语 (pt), 俄语 (ru), 日语 (ja)
- 阿拉伯语 (ar)

### 支持的国家
- 中国 (cn), 美国 (us), 英国 (gb)
- 德国 (de), 法国 (fr), 日本 (jp)
- 韩国 (kr), 印度 (in), 巴西 (br)
- 加拿大 (ca), 澳大利亚 (au)

### 支持的分类
- 通用 (general), 科技 (technology)
- 商业 (business), 娱乐 (entertainment)
- 体育 (sports), 健康 (health), 科学 (science)

## 📋 实际应用

### 示例1: 每日新闻汇总
```python
def daily_news_digest():
    skill = NewsAPISkill()
    
    topics = ["科技", "经济", "国际", "体育"]
    result = skill.create_news_digest(topics, max_results=5)
    
    if result["success"]:
        digest = result["digest"]
        print(f"📰 {digest['title']}")
        print(f"📅 创建时间: {digest['created_at']}")
        
        for topic, news_data in digest["articles"].items():
            print(f"\n📂 {topic}新闻 ({news_data['total_results']} 条):")
            for article in news_data["articles"][:3]:
                print(f"   • {article['title']}")
                print(f"   {article['description'][:100]}...")
                print(f"   {article['url']}")
```

### 示例2: 实时新闻监控
```python
def monitor_news(keywords, interval=300):
    """监控相关新闻"""
    skill = NewsAPISkill()
    
    while True:
        print(f"\n🔍 监控关键词: {', '.join(keywords)}")
        print("=" * 50)
        
        for keyword in keywords:
            result = skill.search_news(
                query=keyword,
                max_results=3,
                language="zh"
            )
            
            if result["success"]:
                print(f"\n📰 '{keyword}' 相关新闻:")
                for article in result["articles"]:
                    print(f"   📄 {article['title']}")
                    print(f"   🕐 {article['publishedAt']}")
                    print(f"   🔗 {article['url']}")
        
        # 等待指定时间
        time.sleep(interval)
```

### 示例3: 新闻分类推送
```python
def categorized_news_push():
    """分类新闻推送"""
    skill = NewsAPISkill()
    
    categories = {
        "科技": "technology",
        "财经": "business", 
        "体育": "sports"
    }
    
    for category_name, category_id in categories.items():
        result = skill.get_category_headlines(
            category_id,
            max_results=5,
            language="zh"
        )
        
        if result["success"]:
            print(f"\n🏷️ {category_name}新闻:")
            for article in result["articles"]:
                print(f"   • {article['title']}")
                print(f"     {article['publishedAt']}")
```

## 🛠️ 错误处理

```python
try:
    result = skill.search_news("人工智能")
    
    if result["success"]:
        # 处理成功结果
        print(f"找到 {result['total_results']} 条新闻")
    else:
        # 处理失败情况
        print(f"搜索失败: {result['error']}")
        
except Exception as e:
    # 处理系统错误
    print(f"系统错误: {str(e)}")
```

## 📈 性能优势

- **响应速度**: <2秒
- **新闻质量**: 基于权威新闻源
- **更新频率**: 实时更新
- **数据量**: 支持全球新闻源
- **多语言**: 支持10+种语言
- **分类齐全**: 7个主要新闻分类

## 🔄 维护和更新

### API密钥管理
```python
# 验证API密钥
if skill.validate_api_key():
    print("✅ API密钥有效")
else:
    print("❌ API密钥无效")
    # 设置新密钥
    skill.set_api_key("new-api-key")
```

### 定期更新
```python
def check_api_quota():
    """检查API配额"""
    result = skill.get_top_headlines(max_results=1)
    if result["success"]:
        print("✅ API服务正常")
    else:
        print("⚠️ API可能已达配额限制")
```

## 🎊 技能特点

- ✅ **真实搜索**: NewsAPI官方服务，非模拟结果
- ✅ **实时更新**: 获取最新新闻资讯
- ✅ **多语言支持**: 10+种语言支持
- ✅ **多分类**: 7个主要新闻分类
- ✅ **智能过滤**: 支持关键词、日期、来源过滤
- ✅ **结构化结果**: JSON格式，易于解析
- ✅ **错误处理**: 完善的异常处理
- ✅ **API管理**: 灵活的配置选项

## 📞 技术支持

- 📚 **完整文档**: `README.md`
- 🎯 **快速开始**: `QUICKSTART.md`
- 💡 **使用示例**: `examples.py`
- 🧪 **测试套件**: `tests.py`
- 🎛️ **主接口**: `main.py`
- 📦 **依赖管理**: `requirements.txt`

---

**版本**: 1.0.0  
**作者**: OpenClaw AI Assistant  
**更新日期**: 2026-02-10  
**兼容性**: Python 3.7+  
**依赖**: requests