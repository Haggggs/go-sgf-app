#!/bin/bash
# 快速环境变量设置

echo "🚀 快速环境变量设置..."

if [ -f "/Users/galthran2027/.openclaw/workspace/.persistent_env" ]; then
    source "/Users/galthran2027/.openclaw/workspace/.persistent_env"
    export TAVILY_API_KEY="$TAVILY_API_KEY"
    export NEWS_API_KEY="$NEWS_API_KEY"
    export EXA_API_KEY="$EXA_API_KEY"
    echo "✅ 环境变量快速设置完成"
else
    echo "❌ 持久化配置文件不存在"
    exit 1
fi
