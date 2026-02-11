#!/bin/bash
# 快速加载API环境变量

echo "🚀 快速加载API环境变量..."

# 检查并加载API配置
if [ -f "/Users/galthran2027/.openclaw/workspace/.env_api_keys" ]; then
    source "/Users/galthran2027/.openclaw/workspace/.env_api_keys"
    export TAVILY_API_KEY="$TAVILY_API_KEY"
    export NEWS_API_KEY="$NEWS_API_KEY"
    export EXA_API_KEY="$EXA_API_KEY"
    
    echo "✅ API环境变量已快速加载"
    echo "Tavily: ${TAVILY_API_KEY:0:10}..."
    echo "NewsAPI: ${NEWS_API_KEY:0:10}..."
    echo "Exa: ${EXA_API_KEY:0:10}..."
else
    echo "❌ API配置文件不存在"
    exit 1
fi
