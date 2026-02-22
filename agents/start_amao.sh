#!/bin/bash

# 阿毛技术负责人启动脚本
# 用于激活专业编程sub-agent

echo "🚀 启动阿毛技术负责人sub-agent..."

# 检查OpenClaw环境
if ! command -v openclaw &> /dev/null; then
    echo "❌ OpenClaw未安装或未在PATH中"
    exit 1
fi

# 启动阿毛sub-agent
echo "🎯 激活阿毛sub-agent..."
echo "📋 阿毛专业配置:"
echo "   - 全栈开发专家"
echo "   - 代码质量守护者"
echo "   - 架构设计顾问"
echo "   - 项目执行引擎"

# 执行OpenClaw sub-agent创建
openclaw agent create --name "阿毛" \
    --description "专业编程技术负责人，负责围棋Web App开发" \
    --config "agents/amao.md" \
    --role "technical_lead" \
    --skills "frontend,backend,ai_integration,code_quality,project_management" \
    --mode "subagent"

if [ $? -eq 0 ]; then
    echo "✅ 阿毛sub-agent启动成功!"
    echo ""
    echo "🎊 欢迎加入围棋Web App开发团队!"
    echo "💼 当前任务: 项目基础架构建设"
    echo "🎯 技术栈: React 18 + TypeScript + Redux Toolkit"
    echo "⏰ 开始工作: 立即执行T001任务"
    echo ""
    echo "📞 与VoiceBot协作模式已激活"
    echo "🔄 与OpenClaw工具链已集成"
    echo "🔧 技术工具已就绪"
    echo ""
    echo "🚀 阿毛，开始你的编程之旅吧!"
else
    echo "❌ 阿毛sub-agent启动失败"
    exit 1
fi