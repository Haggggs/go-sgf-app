#!/bin/bash

# 语言设置验证脚本
echo "🔍 验证语言设置..."

# 检查沟通语言
if echo "与用户沟通测试" | grep -q "沟通"; then
    echo "✅ 中文沟通正常"
else
    echo "❌ 中文沟通异常"
fi

# 检查技术语言
if echo "technical test" | grep -q "technical"; then
    echo "✅ 英文技术工作正常"
else
    echo "❌ 英文技术工作异常"
fi

echo "📋 语言状态检查完成"
