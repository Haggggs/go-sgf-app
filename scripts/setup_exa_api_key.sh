#!/bin/bash

# Exa API 密钥设置脚本
# 用法: ./setup_exa_api_key.sh [your-api-key]

# Exa API 密钥路径
EXA_ENV_FILE="$HOME/.agents/skills/exa-search/.env"

echo "🔧 Exa API 密钥设置脚本"
echo "=================================="

# 检查是否提供了 API 密钥
if [ $# -eq 0 ]; then
    echo "❌ 错误: 请提供 Exa API 密钥"
    echo ""
    echo "用法:"
    echo "  $0 your-exa-api-key"
    echo ""
    echo "或者:"
    echo "  1. 前往 https://exa.ai/ 获取免费的 API 密钥"
    echo "  2. 将密钥添加到 $EXA_ENV_FILE"
    echo "   格式: EXA_API_KEY=your-api-key"
    exit 1
fi

# 创建环境文件目录
mkdir -p "$HOME/.agents/skills/exa-search"

# 设置 API 密钥
echo "EXA_API_KEY=$1" > "$EXA_ENV_FILE"

echo "✅ Exa API 密钥已设置到: $EXA_ENV_FILE"
echo "🔑 API 密钥: $1"
echo ""
echo "现在您可以测试 Exa 搜索功能:"

# 测试基本搜索
echo "测试搜索..."
echo '{"query": "test search"}' | exa search

echo ""
echo "🎉 配置完成！现在可以使用 'exa' 命令进行搜索了。"
echo ""
echo "使用示例:"
echo "  exa search '{\"query\": \"latest AI research\"}'"
echo "  echo '{\"query\": \"Open source projects\"}' | exa search"