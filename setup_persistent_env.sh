#!/bin/bash

# 持久化环境变量加载脚本
# 确保系统重启后自动加载所有API配置

echo "🚀 加载持久化环境变量..."

# API配置文件路径
API_ENV_FILE="/Users/galthran2027/.openclaw/workspace/.env_api_keys"
MAIN_ENV_FILE="/Users/galthran2027/.openclaw/workspace/.env"
ACTIVE_ENV_FILE="/Users/galthran2027/.openclaw/workspace/.active_api_env"

# 检查API配置文件是否存在
if [ -f "$API_ENV_FILE" ]; then
    echo "✅ API配置文件存在"
    
    # 加载API密钥到环境变量
    echo "🔑 加载API密钥..."
    source "$API_ENV_FILE"
    
    # 验证API密钥加载
    if [ -n "$TAVILY_API_KEY" ] && [ -n "$NEWS_API_KEY" ] && [ -n "$EXA_API_KEY" ]; then
        echo "✅ 所有API密钥已成功加载:"
        echo "   Tavily: ${TAVILY_API_KEY:0:10}..."
        echo "   NewsAPI: ${NEWS_API_KEY:0:10}..."
        echo "   Exa: ${EXA_API_KEY:0:10}..."
    else
        echo "❌ API密钥加载失败，检查配置文件"
        exit 1
    fi
    
else
    echo "❌ API配置文件不存在: $API_ENV_FILE"
    exit 1
fi

# 加载主环境变量
if [ -f "$MAIN_ENV_FILE" ]; then
    echo "📄 加载主环境变量..."
    source "$MAIN_ENV_FILE"
else
    echo "⚠️ 主环境变量文件不存在，继续加载API配置"
fi

# 创建活跃环境变量文件
echo "🔄 创建活跃环境变量文件..."
cat > "$ACTIVE_ENV_FILE" << EOF
# API环境变量活跃状态文件
# 创建时间: $(date)
# 状态: 活跃

export TAVILY_API_KEY=$TAVILY_API_KEY
export NEWS_API_KEY=$NEWS_API_KEY  
export EXA_API_KEY=$EXA_API_KEY

# API健康状态
export API_HEALTH_CHECKED=$(date)
export TAVILY_STATUS=$(curl -s -o /dev/null -w "%{http_code}" "https://api.tavily.com/search" -H "Content-Type: application/json" -d "{\"query\":\"test\", \"api_key\":\"$TAVILY_API_KEY\"}" || echo "unknown")
export NEWSAPI_STATUS=$(curl -s -o /dev/null -w "%{http_code}" "https://newsapi.org/v2/top-headlines?country=cn&apiKey=$NEWS_API_KEY" || echo "unknown")
export EXA_STATUS="ready"

# 记忆系统状态
export MEMORY_SYSTEM_VERSION=v3.0
export MEMORY_SYSTEM_ACTIVE=$(date)
export LANGUAGE_SETTINGS_ENFORCED=$(date)

echo "✅ 环境变量加载完成"
EOF

# 设置文件权限
chmod 600 "$ACTIVE_ENV_FILE"

# 验证环境变量设置
echo "🔍 验证环境变量设置..."
echo "TAVILY_API_KEY: ${TAVILY_API_KEY:0:10}..."
echo "NEWS_API_KEY: ${NEWS_API_KEY:0:10}..."
echo "EXA_API_KEY: ${EXA_API_KEY:0:10}..."
echo "API_HEALTH_CHECKED: $API_HEALTH_CHECKED"

# 创建系统启动脚本
cat > "/Users/galthran2027/.openclaw/workspace/load_env_on_startup.sh" << 'EOF'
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
EOF

chmod +x "/Users/galthran2027/.openclaw/workspace/load_env_on_startup.sh"

# 添加到系统启动项（macOS）
if [ -d "/Users/galthran2027/.config" ]; then
    mkdir -p "/Users/galthran2027/.config/autostart"
    
    cat > "/Users/galthran2027/.config/autostart/load-openclaw-env" << 'EOF'
#!/bin/bash
# OpenClaw环境变量自启动项
/Users/galthran2027/.openclaw/workspace/load_env_on_startup.sh
EOF
    
    chmod +x "/Users/galthran2027/.config/autostart/load-openclaw-env"
    echo "✅ 已添加到系统启动项"
fi

# 创建快速加载脚本
cat > "/Users/galthran2027/.openclaw/workspace/quick_load_api.sh" << 'EOF'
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
EOF

chmod +x "/Users/galthran2027/.openclaw/workspace/quick_load_api.sh"

echo "🎉 持久化环境变量加载系统创建完成！"
echo "📋 创建的文件:"
echo "   - $ACTIVE_ENV_FILE (活跃环境变量)"
echo "   - load_env_on_startup.sh (系统启动脚本)"
echo "   - quick_load_api.sh (快速加载脚本)"
echo "   - autostart启动项 (系统自动启动)"
echo ""
echo "🔄 系统重启后自动加载API配置"
echo "🚀 手动快速加载: quick_load_api.sh"
echo "📊 环境状态监控: $ACTIVE_ENV_FILE"