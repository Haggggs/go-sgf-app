#!/bin/bash

# NewsAPI连接诊断脚本
# 专门用于诊断NewsAPI连接问题

echo "🔍 NewsAPI连接深度诊断开始..."

# 确保API密钥已设置
export NEWS_API_KEY=509cf83cad714347a2c319ff227b16fe

echo "📊 API密钥状态:"
echo "NEWS_API_KEY长度: ${#NEWS_API_KEY}"
echo "NEWS_API_KEY前缀: ${NEWS_API_KEY:0:10}..."

echo ""
echo "🌐 测试1: 基础HTTP连接..."
HTTP_STATUS=$(curl -s -o /dev/null -w "%{http_code}" "https://newsapi.org/v2/top-headlines?country=cn&pageSize=1")
echo "HTTP状态码: $HTTP_STATUS"

echo ""
echo "🔍 测试2: 带API密钥的完整请求..."
curl -s "https://newsapi.org/v2/top-headlines?country=cn&pageSize=1&apiKey=$NEWS_API_KEY" > /tmp/newsapi_response.json 2>&1

if [ $? -eq 0 ]; then
    echo "✅ 请求成功，检查响应内容..."
    echo "响应文件大小: $(wc -c < /tmp/newsapi_response.json) 字节"
    
    # 尝试解析JSON
    if python3 -c "import json; data=json.load(open('/tmp/newsapi_response.json')); print('JSON解析成功')" 2>/dev/null; then
        echo "✅ JSON解析成功"
        python3 -c "import json; data=json.load(open('/tmp/newsapi_response.json')); print('状态:', data.get('status')); print('消息:', data.get('message', '无消息'))"
    else
        echo "❌ JSON解析失败"
        echo "响应内容预览:"
        head -3 /tmp/newsapi_response.json
    fi
else
    echo "❌ 请求失败"
    echo "错误信息:"
    cat /tmp/newsapi_response.json
fi

echo ""
echo "🛠️ 测试3: 测试不同参数..."
echo "测试US地区新闻:"
curl -s "https://newsapi.org/v2/top-headlines?country=us&pageSize=1&apiKey=$NEWS_API_KEY" > /tmp/us_response.json 2>&1
echo "美国新闻响应状态: $?"

echo "测试technology分类:"
curl -s "https://newsapi.org/v2/top-headlines?country=cn&category=technology&pageSize=1&apiKey=$NEWS_API_KEY" > /tmp/tech_response.json 2>&1
echo "科技新闻响应状态: $?"

echo ""
echo "📋 诊断报告总结:"
echo "===================="
echo "文件列表:"
ls -la /tmp/newsapi_response* 2>/dev/null || echo "没有生成响应文件"

# 清理临时文件
rm -f /tmp/newsapi_response.json /tmp/us_response.json /tmp/tech_response.json

echo "✅ NewsAPI诊断完成"