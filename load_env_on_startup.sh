#!/bin/bash
# 系统启动时自动加载环境变量的脚本

echo "🚀 OpenClaw启动 - 自动加载环境变量..."

# 加载API配置
if [ -f "/Users/galthran2027/.openclaw/workspace/.env_api_keys" ]; then
    echo "🔑 加载API配置..."
    source "/Users/galthran2027/.openclaw/workspace/.env_api_keys"
    
    # 验证加载状态
    if [ -n "$TAVILY_API_KEY" ] && [ -n "$NEWS_API_KEY" ] && [ -n "$EXA_API_KEY" ]; then
        echo "✅ API配置加载成功"
        
        # 设置环境变量
        export TAVILY_API_KEY="$TAVILY_API_KEY"
        export NEWS_API_KEY="$NEWS_API_KEY"
        export EXA_API_KEY="$EXA_API_KEY"
        
        # 记录加载时间
        export ENV_LOADED_AT="$(date)"
        echo "API环境变量已设置于: $ENV_LOADED_AT"
    else
        echo "❌ API配置加载失败"
    fi
else
    echo "⚠️ API配置文件不存在"
fi

# 加载语言设置
if [ -f "/Users/galthran2027/.openclaw/workspace/.language_settings_memory" ]; then
    echo "🔤 加载语言设置..."
    export COMMUNICATION_LANGUAGE="zh-CN"
    export TECHNICAL_LANGUAGE="en-US"
    echo "✅ 语言设置已加载"
fi

# 加载系统规则
if [ -f "/Users/galthran2027/.openclaw/workspace/.system_rules_active" ]; then
    echo "⚙️ 加载系统规则..."
    echo "✅ 系统规则已加载"
fi

echo "🎉 环境变量自动加载完成"
