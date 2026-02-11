#!/bin/bash

# 简化版持久化环境变量配置
echo "🚀 设置持久化环境变量..."

# 创建持久化环境变量文件
cat > "/Users/galthran2027/.openclaw/workspace/.persistent_env" << EOF
# 持久化环境变量配置
# 创建时间: $(date)
# 目的: 确保系统重启后自动加载API配置

export TAVILY_API_KEY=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
export NEWS_API_KEY=509cf83cad714347a2c319ff227b16fe
export EXA_API_KEY=1d85c212-e535-4606-a452-1625f85820e3

export COMMUNICATION_LANGUAGE=zh-CN
export TECHNICAL_LANGUAGE=en-US

# 系统状态标记
export ENV_PERSISTENCE_ENABLED=true
export ENV_LOADED_AT=$(date)
EOF

# 创建自动加载脚本
cat > "/Users/galthran2027/.openclaw/workspace/load_persistent_env.sh" << 'EOF'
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
EOF

chmod +x "/Users/galthran2027/.openclaw/workspace/load_persistent_env.sh"

# 创建系统启动环境变量（macOS）
if [ -f "/Users/galthran2027/.zshrc" ]; then
    echo "📝 添加到系统启动配置..."
    
    # 检查是否已经添加过
    if ! grep -q "load_persistent_env" /Users/galthran2027/.zshrc; then
        echo "# OpenClaw持久化环境变量" >> /Users/galthran2027/.zshrc
        echo "/Users/galthran2027/.openclaw/workspace/load_persistent_env.sh" >> /Users/galthran2027/.zshrc
        echo "echo \"✅ OpenClaw环境变量已自动加载\"" >> /Users/galthran2027/.zshrc
        echo "已添加到 ~/.zshrc"
    else
        echo "⚠️ 已存在OpenClaw环境变量配置"
    fi
fi

# 创建备用加载脚本
cat > "/Users/galthran2027/.openclaw/workspace/quick_env_setup.sh" << 'EOF'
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
EOF

chmod +x "/Users/galthran2027/.openclaw/workspace/quick_env_setup.sh"

# 立即测试加载
echo "🧪 测试环境变量加载..."
source /Users/galthran2027/.openclaw/workspace/load_persistent_env.sh

echo ""
echo "🎉 持久化环境变量系统配置完成！"
echo "📋 配置详情:"
echo "   - 持久化文件: .persistent_env"
echo "   - 加载脚本: load_persistent_env.sh"
echo "   - 快速脚本: quick_env_setup.sh"
echo "   - 系统启动: 已添加到 ~/.zshrc"
echo ""
echo "🚀 使用方法:"
echo "   1. 系统重启后自动加载"
echo "   2. 手动加载: source load_persistent_env.sh"
echo "   3. 快速设置: ./quick_env_setup.sh"
echo ""
echo "✅ 现在系统重启后会自动加载所有API配置！"