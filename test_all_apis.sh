#!/bin/bash

# 测试所有搜索API连接
source /Users/galthran2027/.openclaw/workspace/.env_api_keys

echo "🚀 测试所有搜索API连接..."
echo "=================================="

# 测试Exa API
echo "📊 测试Exa API (语义搜索)"
echo "使用Exa API进行语义搜索测试..."
EXA_RESPONSE=$(echo '{"query": "今日新闻 最新动态", "numResults": 3}' | node /Users/galthran2027/.openclaw/skills/exa-search/exa-api.cjs search 2>/dev/null)

if [ $? -eq 0 ]; then
    echo "✅ Exa API连接成功！"
    echo "测试查询: 今日新闻 最新动态"
else
    echo "❌ Exa API连接失败"
fi

echo ""

# 测试NewsAPI
echo "📰 测试NewsAPI (专业新闻API)"
NEWS_RESPONSE=$(curl -s "https://newsapi.org/v2/top-headlines?country=cn&pageSize=3&apiKey=$NEWS_API_KEY&language=zh" 2>/dev/null)

echo "$NEWS_RESPONSE" | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    if data.get('status') == 'ok':
        print('✅ NewsAPI连接成功！')
        print(f'获取到 {len(data.get(\"articles\", []))} 条新闻')
    else:
        print(f'❌ NewsAPI连接失败: {data.get(\"message\", \"未知错误\")}')
except:
    print('❌ NewsAPI响应解析失败')
"

echo ""
echo "=================================="
echo "🎯 API工具对比"
echo "=================================="
echo "📊 Exa API: 语义搜索，适合深度研究和内容发现"
echo "📰 NewsAPI: 专业新闻API，适合实时新闻和分类内容"
echo "🔍 Tavily API: 综合搜索，适合网络内容搜索"
echo ""
echo "🎉 现在拥有3个强大的搜索工具！"