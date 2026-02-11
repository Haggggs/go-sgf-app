#!/bin/bash

# 测试新的NewsAPI密钥
echo "🔍 测试新的NewsAPI密钥..."

# 设置新的API密钥
NEWS_API_KEY="9zsSCblY6ywMGH4xyglXthLjtjutG3ju"

echo "测试API密钥: ${NEWS_API_KEY:0:10}..."

# 测试基础连接
echo "🌐 测试基础连接..."
curl -s "https://newsapi.org/v2/top-headlines?country=cn&pageSize=2&apiKey=$NEWS_API_KEY" > /tmp/test_newsapi.json 2>&1

if [ $? -eq 0 ]; then
    echo "✅ 请求成功，检查响应内容..."
    
    # 检查文件大小
    FILE_SIZE=$(wc -c < /tmp/test_newsapi.json)
    echo "响应文件大小: $FILE_SIZE 字节"
    
    if [ "$FILE_SIZE" -gt 0 ]; then
        echo "✅ 响应不为空，尝试解析JSON..."
        
        # 尝试解析JSON
        if python3 -c "
import json, sys
try:
    with open('/tmp/test_newsapi.json', 'r') as f:
        data = json.load(f)
    
    if data.get('status') == 'ok':
        print('🎉 新NewsAPI密钥工作正常！')
        print(f'状态: {data.get(\"status\")}')
        print(f'文章数: {len(data.get(\"articles\", []))}')
        
        # 显示前几条新闻
        articles = data.get('articles', [])[:2]
        for i, article in enumerate(articles, 1):
            title = article.get('title', '')
            print(f'{i}. {title[:50]}...')
    else:
        print('❌ 状态不正确:', data.get('message', '未知错误'))
except Exception as e:
    print('❌ JSON解析错误:', str(e))
" 2>/dev/null; then
            echo "✅ JSON解析成功，新密钥有效！"
        else
            echo "❌ JSON解析失败"
            echo "响应内容:"
            head -3 /tmp/test_newsapi.json
        fi
    else
        echo "❌ 响应为空"
    fi
else
    echo "❌ 请求失败"
    echo "错误信息:"
    cat /tmp/test_newsapi.json
fi

# 清理临时文件
rm -f /tmp/test_newsapi.json

echo "🔍 测试完成"