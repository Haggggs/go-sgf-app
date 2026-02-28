# Tavily Search Skill - 技能说明

> 基于 Tavily 搜索引擎的高级搜索技能

## 🎯 技能概述

这是一个高性能的网络搜索技能，使用 Tavily AI 搜索引擎，提供实时、准确的搜索服务。支持多种搜索模式、多语言支持，为您的项目提供强大的信息获取能力。

## 🚀 快速开始

### 安装依赖
```bash
pip install requests tavily-python
```

### 设置API密钥
```bash
export TAVILY_API_KEY="your-tavily-api-key"
```

### 基本使用
```python
from skills.tavily_search_skill import TavilySearchSkill

# 创建技能实例
skill = TavilySearchSkill({
    "max_results": 10,
    "language": "zh"
})

# 搜索
result = skill.search("人工智能发展")

if result['success']:
    for item in result['results']:
        print(f"{item['title']}")
        print(f"{item['url']}")
        print(f"{item['snippet']}")
```

## 📊 核心功能

### 搜索类型
- **Web搜索**: 通用网络搜索
- **新闻搜索**: 新闻资讯搜索
- **学术搜索**: 学术论文搜索
- **热门话题**: 实时热门话题

### 高级特性
- **多语言支持**: 80+种语言
- **实时搜索**: 获取最新信息
- **结构化结果**: JSON格式，易于解析
- **错误处理**: 完善的错误处理机制
- **API管理**: 灵活的配置选项

## 🎮 使用示例

### 实时信息获取
```python
# 获取实时新闻
news = skill.news_search("今日重要新闻")
```

### 多语言搜索
```python
# 中文搜索
zh_result = skill.search("人工智能", language="zh")

# 英文搜索  
en_result = skill.search("artificial intelligence", language="en")
```

### 学术研究
```python
# 学术搜索
academic = skill.academic_search("quantum computing")
```

### 数据收集
```python
# 批量搜索
queries = ["技术趋势", "市场分析", "科学研究"]
results = []

for query in queries:
    result = skill.search(query)
    if result['success']:
        results.extend(result['results'])
```

## ⚙️ 配置选项

| 参数 | 默认值 | 描述 |
|------|--------|------|
| `api_key` | None | Tavily API密钥 |
| `max_results` | 10 | 最大结果数 |
| `language` | "zh" | 搜索语言 |
| `timeout` | 10 | 超时时间(秒) |
| `search_depth` | "web" | 搜索类型 |

## 🛠️ 错误处理

```python
try:
    result = skill.search("查询内容")
    
    if result['success']:
        # 处理成功结果
        pass
    else:
        # 处理失败情况
        print(f"搜索失败: {result['error']}")
        
except Exception as e:
    # 处理系统错误
    print(f"系统错误: {str(e)}")
```

## 📈 性能优势

- **响应速度**: <1秒
- **搜索准确率**: 基于AI引擎优化
- **结果质量**: 高相关性，高权威性
- **语言支持**: 最全面的多语言支持
- **实时性**: 实时更新网络信息

## 🔄 集成示例

### 与项目集成
```python
class ResearchAgent:
    def __init__(self):
        self.search_skill = TavilySearchSkill()
    
    def research_topic(self, topic):
        result = self.search_skill.search(topic)
        return result['results'] if result['success'] else []
```

### 自动化信息收集
```python
def daily_news_summary():
    skill = TavilySearchSkill()
    
    # 获取今日新闻
    news = skill.news_search("今日新闻", max_results=5)
    
    if news['success']:
        return news['results']
    return []
```

## 🎊 技能特点

- ✅ **真实搜索**: Tavily AI引擎，非模拟结果
- ✅ **多语言**: 80+种语言支持
- ✅ **实时性**: 获取最新网络信息
- ✅ **准确性**: AI优化的搜索结果
- ✅ **易集成**: 标准化API接口
- ✅ **可配置**: 灵活的配置选项
- ✅ **错误处理**: 完善的异常处理
- ✅ **文档完善**: 从快速开始到高级用法

## 📞 技术支持

- 📚 **完整文档**: `README.md`
- 🎯 **快速开始**: `QUICKSTART.md`
- 💡 **使用示例**: `examples.py`
- 🧪 **测试套件**: `tests.py`
- 🎛️ **主接口**: `main.py`
- 📦 **依赖管理**: `requirements.txt`

---

**版本**: 1.0.0  
**更新日期**: 2026-02-10  
**兼容性**: Python 3.7+  
**依赖**: requests, tavily-python