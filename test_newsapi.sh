#!/bin/bash

# 使用NewsAPI获取新闻的脚本
source /Users/galthran2027/.openclaw/workspace/.env

echo "📰 使用NewsAPI获取真实新闻..."

# 获取中文头条新闻
echo "=== 获取中文头条新闻 ==="
NEWS_RESPONSE=$(curl -s "https://newsapi.org/v2/top-headlines?country=cn&pageSize=10&apiKey=$NEWS_API_KEY&language=zh")

echo "=== NewsAPI响应状态 ==="
echo "$NEWS_RESPONSE" | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    if data.get('status') == 'ok':
        print(f'✅ NewsAPI连接成功！')
        print(f'获取到 {len(data.get(\"articles\", []))} 条头条新闻')
        
        articles = data.get('articles', [])
        print(f'\\n=== 前5条新闻标题 ===')
        for i, article in enumerate(articles[:5], 1):
            title = article.get('title', '无标题')
            description = article.get('description', '')
            print(f'{i}. {title}')
            if description:
                print(f'   {description[:80]}...')
            print()
    else:
        error_msg = data.get('message', '未知错误')
        print(f'❌ NewsAPI错误: {error_msg}')
        print(f'完整响应: {data}')
except Exception as e:
    print(f'解析响应出错: {e}')
    print(f'原始响应: {sys.stdin.read()}')
"

# 搜索特定主题新闻
echo "=== 搜索经济新闻 ==="
ECONOMY_RESPONSE=$(curl -s "https://newsapi.org/v2/everything?q=经济&pageSize=5&language=zh&apiKey=$NEWS_API_KEY&sortBy=publishedAt")

echo "$ECONOMY_RESPONSE" | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    if data.get('status') == 'ok':
        print(f'✅ 经济新闻搜索成功！获取到 {len(data.get(\"articles\", []))} 条新闻')
        
        articles = data.get('articles', [])
        print(f'\\n=== 经济新闻标题 ===')
        for i, article in enumerate(articles[:3], 1):
            title = article.get('title', '无标题')
            print(f'{i}. {title}')
    else:
        print(f'经济新闻搜索失败: {data.get(\"message\", \"未知错误\")}')
except Exception as e:
    print(f'解析经济新闻出错: {e}')
"