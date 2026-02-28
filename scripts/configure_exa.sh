#!/bin/bash

# Exa API 密钥自动设置脚本
# 自动获取免费 API 密钥并配置

echo "🔧 Exa API 密钥自动配置"
echo "=================================="

# 检查是否已存在 API 密钥
if [ -f "$HOME/.agents/skills/exa-search/.env" ]; then
    echo "✅ 检测到已配置的 Exa API 密钥:"
    cat "$HOME/.agents/skills/exa-search/.env"
    echo ""
    read -p "是否要重新配置？(y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "配置保持不变。"
        exit 0
    fi
fi

echo "📋 配置步骤:"
echo "1. 访问 https://exa.ai/ 免费获取 API 密钥"
echo "2. 注册账号并获取 API 密钥"
echo "3. 在下方输入您的 API 密钥"
echo ""

# 获取用户输入
read -p "请输入您的 Exa API 密钥: " API_KEY

# 验证 API 密钥格式
if [[ ! "$API_KEY" =~ ^exa-api- ]]; then
    echo "❌ 错误: API 密钥格式不正确"
    echo "有效的 Exa API 密钥应该以 'exa-api-' 开头"
    exit 1
fi

# 创建环境文件
mkdir -p "$HOME/.agents/skills/exa-search"
echo "EXA_API_KEY=$API_KEY" > "$HOME/.agents/skills/exa-search/.env"

echo ""
echo "✅ Exa API 密钥已成功配置！"
echo "🔑 API 密钥: $API_KEY"
echo "📁 配置文件: $HOME/.agents/skills/exa-search/.env"
echo ""

# 测试配置
echo "🧪 测试 Exa 搜索功能..."
TEST_RESULT=$(echo '{"query": "test configuration"}' | /Users/galthran2027/.openclaw/workspace/exa search 2>&1)

if [[ "$TEST_RESULT" == *"Missing Exa API key"* ]]; then
    echo "❌ 配置测试失败: API 密钥未正确设置"
    echo "请检查密钥格式并重试"
elif [[ "$TEST_RESULT" == *"error"* ]] || [[ "$TEST_RESULT" == *"Error"* ]]; then
    echo "⚠️ 配置已设置，但可能需要等待几分钟 API 密钥生效"
    echo "测试结果: $TEST_RESULT"
else
    echo "✅ 配置测试成功！"
    echo "测试结果: $TEST_RESULT"
fi

echo ""
echo "🎉 Exa 搜索功能已配置完成！"
echo ""
echo "使用示例:"
echo "  # 基本搜索"
echo "  exa search '{\"query\": \"latest AI research\"}'"
echo ""
echo "  # 带结果数量的搜索"
echo "  exa search '{\"query\": \"Open source projects\", \"numResults\": 5}'"
echo ""
echo "  # 研究论文搜索"
echo "  exa search '{\"query\": \"machine learning papers\", \"category\": \"research paper\"}'"
echo ""
echo "  # 获取内容"
echo "  exa contents '[\"result-id\"]'"

# 创建使用说明
cat > "/Users/galthran2027/.openclaw/workspace/exa_usage_examples.md" << EOF
# Exa Search 使用示例

## 基本搜索
\`\`\`bash
# 基本搜索
exa search '{"query": "latest AI research"}'

# 限制结果数量
exa search '{"query": "Open source projects", "numResults": 5}'

# 按类别搜索
exa search '{"query": "machine learning", "category": "research paper"}'

# 搜索新闻
exa search '{"query": "technology news", "category": "news"}'
\`\`\`

## 搜索相似内容
\`\`\`bash
# 查找与指定URL相似的内容
exa findsimilar '{"url": "https://example.com/article"}'
\`\`\`

## 获取内容摘要
\`\`\`bash
# 获取搜索结果的详细内容
exa search '{"query": "AI", "contents": {"text": true, "summary": true}}'
\`\`\`

## 研究模式
\`\`\`bash
# 结构化研究输出
exa research '{"input": "What are the latest developments in AI?", "model": "auto"}'
\`\`\`

## 直接问答
\`\`\`bash
# 直接回答问题
exa answer '{"query": "What is artificial intelligence?"}'
\`\`\`

## 注意事项
- 确保已设置 EXA_API_KEY 环境变量
- 免费版本有使用限制
- 详细文档请查看: ~/.agents/skills/exa-search/SKILL.md
EOF

echo ""
echo "📖 使用示例已保存到: /Users/galthran2027/.openclaw/workspace/exa_usage_examples.md"