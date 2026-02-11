#!/bin/bash

# 直接测试新的API密钥
NEWS_API_KEY="9zsSCblY6ywMGH4xyglXthLjtjutG3ju"

echo "🔍 直接测试NewsAPI新密钥..."
echo "密钥: $NEWS_API_KEY"
echo "长度: ${#NEWS_API_KEY}"

# 测试连接
echo "🌐 测试连接..."
RESPONSE=$(curl -s "https://newsapi.org/v2/top-headlines?country=cn&pageSize=1&apiKey=$NEWS_API_KEY")

# 检查响应
if echo "$RESPONSE" | grep -q "status.*ok"; then
    echo "🎉 新NewsAPI密钥工作正常！"
    echo "响应示例:"
    echo "$RESPONSE" | python3 -c "
import json, sys
try:
    data = json.load(sys.stdin)
    print('状态:', data.get('status'))
    print('文章数:', len(data.get('articles', [])))
    for i, article in enumerate(data.get('articles', [])[:1], 1):
        print(f'{i}. {article.get(\"title\", \"\")[:60]}...')
except:
    print('原始响应:', data[:100] if 'data' in locals() else '解析失败')
" 2>/dev/null | head -5
elif echo "$RESPONSE" | grep -q "apiKey"; then
    echo "❌ API密钥错误或无效"
    echo "错误响应:"
    echo "$RESPONSE" | head -3
else
    echo "❌ 未知错误"
    echo "响应内容:"
    echo "$RESPONSE" | head -3
fi