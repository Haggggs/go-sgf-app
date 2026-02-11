#!/bin/bash
# 自动加载持久化环境变量

echo "🚀 加载持久化环境变量..."

# 检查并加载持久化配置
if [ -f "/Users/galthran2027/.openclaw/workspace/.persistent_env" ]; then
    echo "📄 加载持久化环境变量..."
    source "/Users/galthran2027/.openclaw/workspace/.persistent_env"
    
    # 验证API密钥
    if [ -n "$TAVILY_API_KEY" ] && [ -n "$NEWS_API_KEY" ] && [ -n "$EXA_API_KEY" ]; then
        echo "✅ API配置加载成功:"
        echo "   Tavily: ${TAVILY_API_KEY:0:10}..."
        echo "   NewsAPI: ${NEWS_API_KEY:0:10}..."
        echo "   Exa: ${EXA_API_KEY:0:10}..."
        
        # 设置系统环境变量
        export TAVILY_API_KEY="$TAVILY_API_KEY"
        export NEWS_API_KEY="$NEWS_API_KEY"
        export EXA_API_KEY="$EXA_API_KEY"
        
        # 设置语言环境
        export COMMUNICATION_LANGUAGE="$COMMUNICATION_LANGUAGE"
        export TECHNICAL_LANGUAGE="$TECHNICAL_LANGUAGE"
        
        echo "🎉 持久化环境变量加载完成"
    else
        echo "❌ API配置加载失败"
    fi
else
    echo "❌ 持久化配置文件不存在"
    exit 1
fi
