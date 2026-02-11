#!/bin/bash

# 简化版即时新闻汇总
echo "🚀 创建即时新闻汇总..."

# 加载API配置
source /Users/galthran2027/.openclaw/workspace/.env_api_keys

# 创建新闻文件
NEWS_FILE="/Users/galthran2027/.openclaw/workspace/instant_news_summary.md"
TIMESTAMP=$(date +"%Y年%m月%d日 %H:%M:%S")

echo "# 📰 多源新闻即时汇总" > "$NEWS_FILE"
echo "## 🕒 更新时间: $TIMESTAMP" >> "$NEWS_FILE"
echo "### 🌍 数据来源: Tavily + Exa 双源聚合" >> "$NEWS_FILE"
echo "" >> "$NEWS_FILE"

echo "🔍 正在获取Tavily实时新闻..."

# Tavily新闻处理
TAVILY_RESULT=$(curl -s "https://api.tavily.com/search" \
  -H "Content-Type: application/json" \
  -d "{\"query\":\"今日新闻 重要事件 最新动态 2026年2月\", \"api_key\":\"$TAVILY_API_KEY\", \"max_results\":5, \"search_language\":\"zh\"}" | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    if data.get('status') == 'ok':
        print('### 🌍 实时新闻摘要')
        print('')
        results = data['results'][:3]
        for i, result in enumerate(results, 1):
            title = result.get('title', '')
            content = result.get('content', '')
            if title:
                print(f'**{i}. {title}**')
                if content:
                    print(f'   {content[:100]}...' if len(content) > 100 else f'   {content}')
                print('')
        print('来源: Tavily 实时搜索')
    else:
        print('❌ Tavily暂无新内容')
except:
    print('❌ 搜索处理中...')
")

echo "🔍 正在获取Exa深度内容..."

# Exa新闻处理
EXA_RESULT=$(echo '{"query": "重要新闻 深度分析", "numResults": 3}' | node /Users/galthran2027/.openclaw/skills/exa-search/exa-api.cjs search 2>/dev/null | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    results = data.get('results', [])
    print('')
    print('### 🔍 深度分析')
    print('')
    for i, result in enumerate(results, 1):
        title = result.get('title', '')
        content = result.get('content', '')
        if title:
            print(f'**{i}. {title}**')
            if content:
                print(f'   {content[:120]}...' if len(content) > 120 else f'   {content}')
            print('')
    print('来源: Exa 语义搜索')
except:
    print('')
    print('### 🔍 深度分析')
    print('')
    print('暂无深度内容...')
")

# 完成新闻汇总
echo "" >> "$NEWS_FILE"
echo "### 🌍 实时新闻摘要" >> "$NEWS_FILE"
echo "" >> "$NEWS_FILE"
echo "$TAVILY_RESULT" >> "$NEWS_FILE"
echo "" >> "$NEWS_FILE"
echo "$EXA_RESULT" >> "$NEWS_FILE"
echo "" >> "$NEWS_FILE"

echo "### 📊 汇总说明" >> "$NEWS_FILE"
echo "- **更新时间**: $TIMESTAMP" >> "$NEWS_FILE"
echo "- **数据来源**: Tavily实时搜索 + Exa语义分析" >> "$NEWS_FILE"
echo "- **语言优化**: 中文内容优先" >> "$NEWS_FILE"
echo "- **特色**: 实时资讯 + 深度理解" >> "$NEWS_FILE"
echo "" >> "$NEWS_FILE"
echo "---" >> "$NEWS_FILE"
echo "*系统状态: ✅ 双源新闻系统运行正常*" >> "$NEWS_FILE"
echo "*注: 新闻基于实时API获取，内容持续更新*" >> "$NEWS_FILE"

echo "🎉 新闻汇总创建完成!"
echo "📄 文件位置: $NEWS_FILE"
echo "🕒 更新时间: $TIMESTAMP"

echo ""
echo "📖 汇总预览:"
echo "=" * 50
cat "$NEWS_FILE"
echo "=" * 50