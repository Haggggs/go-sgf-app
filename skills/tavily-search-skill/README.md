# Tavily Search Skill - 完整文档

> 基于 Tavily 搜索引擎的高级搜索技能

## 🎯 技能概述

这是一个高性能的网络搜索技能，使用 Tavily AI 搜索引擎，提供实时、准确的搜索服务。支持多语言搜索、新闻搜索、学术搜索等多种搜索模式。

## 🚀 快速开始

### 安装依赖

```bash
# 安装Tavily Python客户端
pip install tavily-python

# 或者使用技能自带的 requirements.txt
pip install -r requirements.txt
```

### 配置API密钥

**方法1: 环境变量**
```bash
export TAVILY_API_KEY="your-api-key-here"
```

**方法2: 直接设置**
```python
skill = TavilySearchSkill({
    "api_key": "your-api-key-here"
})
```

### 基本使用

```python
# 导入技能
from skills.tavily_search_skill import TavilySearchSkill

# 创建技能实例
skill = TavilySearchSkill({
    "api_key": "your-api-key",
    "max_results": 10,
    "language": "zh"
})

# 执行搜索
result = skill.search("人工智能发展")

if result['success']:
    print(f"🔍 搜索结果: {result['results_count']} 条")
    for item in result['results'][:3]:
        print(f"📄 {item['title']}")
        print(f"🔗 {item['url']}")
        print(f"💬 {item['snippet'][:100]}...")
else:
    print(f"❌ 搜索失败: {result['error']}")
```

## 📊 搜索类型

### 1. 网络搜索 (web)
```python
# 一般网络搜索
result = skill.web_search("最新科技新闻")

# 高级参数
result = skill.web_search(
    query="人工智能发展",
    max_results=5,
    language="zh",
    include_raw_content=True
)
```

### 2. 新闻搜索 (news)
```python
# 新闻搜索
result = skill.news_search("经济新闻")

# 带时间范围搜索
result = skill.news_search(
    query="股市行情",
    max_results=10,
    language="zh"
)
```

### 3. 学术搜索 (academic)
```python
# 学术搜索
result = skill.academic_search("机器学习算法")

# 搜索学术论文
result = skill.academic_search(
    query="quantum computing",
    max_results=20,
    language="en"
)
```

## 🔧 高级功能

### 获取热门话题
```python
# 获取热门话题
trending = skill.get_trending_topics("CN")

if trending['success']:
    print("🔥 当前热门话题:")
    for topic in trending['topics']:
        print(f"   {topic}")
```

### 技能信息
```python
# 获取技能信息
info = skill.get_skill_info()
print(f"技能名称: {info['name']}")
print(f"支持语言: {info['supported_languages']}")
print(f"最大结果数: {info['max_query_length']}")
```

### API密钥管理
```python
# 验证API密钥
if skill.validate_api_key():
    print("✅ API密钥有效")
else:
    print("❌ API密钥无效")

# 设置新的API密钥
skill.set_api_key("your-new-api-key")
```

## 🎮 实际示例

### 示例1: 搜索新闻汇总
```python
# 搜索今日新闻
result = skill.news_search("今日新闻", max_results=5)

if result['success']:
    news_summary = []
    for item in result['results']:
        news_summary.append({
            'title': item['title'],
            'source': item['source'],
            'snippet': item['snippet'][:200] + "..."
        })
    
    return news_summary
```

### 示例2: 实时信息查询
```python
def get_real_time_info(query):
    """实时信息查询"""
    result = skill.web_search(query, max_results=5)
    
    if result['success']:
        info = []
        for item in result['results']:
            info.append({
                'title': item['title'],
                'url': item['url'],
                'content': item['snippet'][:300] + "...",
                'relevance': item['score']
            })
        return info
    else:
        return None

# 使用示例
stock_info = get_real_time_info("苹果公司股价")
weather_info = get_real_time_info("北京天气")
```

### 示例3: 多语言搜索
```python
# 支持多语言搜索
queries = {
    "中文": "人工智能",
    "英文": "artificial intelligence", 
    "日文": "人工知能",
    "韩文": "인공지능"
}

for lang, query in queries.items():
    result = skill.search(query, language=lang)
    print(f"{lang}: {len(result['results'])} 个结果")
```

## 📋 配置选项

### 主要配置参数
| 参数 | 类型 | 默认值 | 描述 |
|------|------|--------|------|
| `api_key` | str | None | Tavily API密钥 |
| `max_results` | int | 10 | 最大结果数 |
| `language` | str | "zh" | 搜索语言 |
| `search_depth` | str | "web" | 搜索深度 |
| `timeout` | int | 10 | 超时时间(秒) |
| `include_raw_content` | bool | True | 是否包含原始内容 |

### 环境变量
```bash
export TAVILY_API_KEY="your-api-key"
export TAVILY_MAX_RESULTS=10
export TAVILY_LANGUAGE=zh
```

## 🎯 API参考

### 核心方法

#### `search(query, **kwargs)`
执行搜索查询

**参数:**
- `query`: 搜索字符串
- `max_results`: 最大结果数 (默认10)
- `language`: 搜索语言 (默认"zh")
- `search_depth`: 搜索类型 (默认"web")
- `timeout`: 超时时间 (默认10秒)

**返回:**
```python
{
    "success": True,          # 搜索是否成功
    "query": "查询内容",      # 搜索查询
    "results_count": 5,       # 结果数量
    "results": [              # 结果列表
        {
            "title": "标题",
            "url": "https://...",
            "snippet": "摘要",
            "score": 0.95,
            "source": "来源"
        }
    ],
    "response_time": 0.123,    # 响应时间
    "timestamp": "2026-02-10T..."  # 时间戳
}
```

#### `web_search(query, **kwargs)`
网络搜索专用方法

#### `news_search(query, **kwargs)`
新闻搜索专用方法

#### `academic_search(query, **kwargs)`
学术搜索专用方法

#### `get_trending_topics(region="CN")`
获取热门话题

## 🛠️ 错误处理

```python
try:
    result = skill.search("查询内容")
    
    if result['success']:
        # 处理成功结果
        print(f"找到 {result['results_count']} 个结果")
    else:
        # 处理失败情况
        print(f"搜索失败: {result['error']}")
        
except Exception as e:
    print(f"系统错误: {str(e)}")
```

## 📊 性能指标

- **响应时间**: 通常 < 1秒
- **准确率**: 基于Tavily AI引擎
- **支持语言**: 80+种语言
- **结果数量**: 最多100个结果
- **API限制**: 基于您的Tavily计划

## 🔄 维护和更新

### 检查更新
```python
info = skill.get_skill_info()
print(f"技能版本: {info['version']}")
```

### 验证功能
```python
# 测试搜索功能
result = skill.search("test")
if result['success']:
    print("✅ 功能正常")
```

## 🎊 技能特点

- ✅ **真实搜索**: 使用Tavily AI引擎，非模拟结果
- ✅ **多语言支持**: 80+种语言支持
- ✅ **多种搜索模式**: 网络、新闻、学术搜索
- ✅ **实时更新**: 获取最新网络信息
- ✅ **结构化结果**: JSON格式，易于解析
- ✅ **错误处理**: 完善的错误处理机制
- ✅ **API管理**: 灵活的API密钥管理
- ✅ **性能优化**: 快速响应，低延迟

## 📞 技术支持

如有问题，请查看：
- `README.md` - 详细文档
- `examples.py` - 使用示例
- `tests.py` - 测试套件
- `requirements.txt` - 依赖列表

---

**版本**: 1.0.0  
**作者**: OpenClaw AI Assistant  
**更新日期**: 2026-02-10  
**兼容性**: Python 3.7+, Tavily API v1.0+