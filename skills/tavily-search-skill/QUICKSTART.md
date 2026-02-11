# Tavily Search Skill - 快速开始指南

> 5分钟上手Tavily搜索技能

## 🚀 快速安装

### 1. 获取API密钥
1. 访问 https://tavily.com
2. 注册免费账户
3. 获取API密钥

### 2. 设置环境变量
```bash
export TAVILY_API_KEY="your-api-key-here"
```

### 3. 安装依赖
```bash
pip install requests tavily-python
```

## 🎯 基本使用

### 最简单的用法
```python
from skills.tavily_search_skill import TavilySearchSkill

# 创建技能实例
skill = TavilySearchSkill()

# 搜索信息
result = skill.search("人工智能发展")

if result['success']:
    print(f"🔍 找到 {result['results_count']} 个结果")
    for item in result['results'][:3]:
        print(f"📄 {item['title']}")
        print(f"🔗 {item['url']}")
        print(f"💬 {item['snippet'][:100]}...")
```

### 新闻搜索
```python
# 搜索新闻
news = skill.news_search("今日科技新闻")
print(f"📰 找到 {news['results_count']} 条新闻")
```

### 学术搜索
```python
# 搜索学术资源
academic = skill.academic_search("机器学习")
print(f"🔬 找到 {academic['results_count']} 个学术资源")
```

## 📊 支持功能
- ✅ **网络搜索**: 实时网络信息搜索
- ✅ **新闻搜索**: 最新新闻资讯
- ✅ **学术搜索**: 学术论文和研究
- ✅ **热门话题**: 实时热门话题
- ✅ **多语言**: 支持80+种语言
- ✅ **结构化结果**: JSON格式，易于解析

## 🔧 快速测试

### 运行示例代码
```bash
cd /Users/galthran2027/.openclaw/workspace/skills/tavily-search-skill
python examples.py
```

### 运行交互界面
```bash
python main.py
```

### 运行测试套件
```bash
python tests.py
```

## 🎊 5分钟完成搜索！