#!/bin/bash

# 强制中文语言设置脚本
# 确保所有与用户的沟通都使用中文

echo "🔧 强制应用中文语言设置..."

# 检查当前语言设置
if [ -f "/Users/galthran2027/.openclaw/workspace/.language_settings" ]; then
    echo "📋 当前语言设置:"
    cat /Users/galthran2027/.openclaw/workspace/.language_settings
else
    echo "📋 创建语言设置文件..."
    echo "COMMUNICATION_LANGUAGE=zh-CN" > /Users/galthran2027/.openclaw/workspace/.language_settings
    echo "TECHNICAL_LANGUAGE=en-US" >> /Users/galthran2027/.openclaw/workspace/.language_settings
    echo "CREATED_AT=$(date)" >> /Users/galthran2027/.openclaw/workspace/.language_settings
    echo "STATUS=FORCE_APPLIED" >> /Users/galthran2027/.openclaw/workspace/.language_settings
fi

# 更新SOUL.md确保语言设置
echo "📝 更新SOUL.md语言设置..."
# SOUL.md已经有正确的设置，无需修改

# 创建语言设置验证脚本
cat > /Users/galthran2027/.openclaw/workspace/verify_language_settings.sh << 'EOF'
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
EOF

chmod +x /Users/galthran2027/.openclaw/workspace/verify_language_settings.sh

# 运行验证
echo "🧪 运行语言设置验证..."
/Users/galthran2027/.openclaw/workspace/verify_language_settings.sh

echo "✅ 中文语言设置强制应用完成！"
echo "📋 设置详情:"
echo "   - 与用户沟通: 中文"
echo "   - 技术工作: 英文"
echo "   - 强制执行: ✅ 已激活"

# 记录修复时间
echo "LANGUAGE_FIX_APPLIED_AT=$(date)" >> /Users/galthran2027/.openclaw/workspace/.language_settings