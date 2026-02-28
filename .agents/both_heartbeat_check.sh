#!/bin/bash

# 统一Heartbeat检查脚本 - Main和Amao Agent
# 创建时间: 2026-02-12 18:08
# 功能: 检查并验证main和amao agent的30分钟tick interval设置

set -e

echo "=== 统一Heartbeat检查 - Main & Amao Agent ==="
echo "检查时间: $(date)"
echo

# 配置文件路径
MAIN_AGENT="/Users/galthran2027/.openclaw/agents/main/agent/auth-profiles.json"
AMAO_AGENT="/Users/galthran2027/.openclaw/agents/amao/agent/auth-profiles.json"
AMAO_WORKSPACE="/Users/galthran2027/.openclaw/workspace/agents/amao_workspace/heartbeat_config.json"

echo "🔍 检查Main Agent配置..."
echo

# 检查main agent配置
if [ -f "$MAIN_AGENT" ]; then
    MAIN_SIZE=$(wc -c < "$MAIN_AGENT")
    MAIN_DATE=$(stat -f %Sm "$MAIN_AGENT")
    echo "✅ Main Agent配置: 存在 (${MAIN_SIZE} bytes, ${MAIN_DATE})"
    
    # 提取main agent配置
    MAIN_TICK=$(grep -o '"tickInterval":[0-9]*' "$MAIN_AGENT" | cut -d: -f2)
    MAIN_CHECK=$(grep -o '"checkInterval":[0-9]*' "$MAIN_AGENT" | cut -d: -f2)
    MAIN_ENABLED=$(grep -c '"enabled":true' "$MAIN_AGENT")
    
    echo "📊 Main Agent详情:"
    echo "   - tickInterval: ${MAIN_TICK:-'未设置'}ms"
    echo "   - checkInterval: ${MAIN_CHECK:-'未设置'}ms"
    echo "   - enabled: ${MAIN_ENABLED:-'未设置'}"
    
    # 验证30分钟设置
    if [ "$MAIN_TICK" = "1800000" ]; then
        echo "✅ Main Agent tickInterval: 30分钟 (1800000ms) - 正确"
    else
        echo "❌ Main Agent tickInterval: 不是30分钟"
    fi
    
    if [ "$MAIN_CHECK" = "1800000" ]; then
        echo "✅ Main Agent checkInterval: 30分钟 (1800000ms) - 正确"
    else
        echo "❌ Main Agent checkInterval: 不是30分钟"
    fi
else
    echo "❌ Main Agent配置: 不存在"
fi

echo
echo "🔍 检查Amao Agent配置..."
echo

# 检查amao agent配置
if [ -f "$AMAO_AGENT" ]; then
    AMAO_SIZE=$(wc -c < "$AMAO_AGENT")
    AMAO_DATE=$(stat -f %Sm "$AMAO_AGENT")
    echo "✅ Amao Agent配置: 存在 (${AMAO_SIZE} bytes, ${AMAO_DATE})"
    
    # 提取amao agent配置
    AMAO_TICK=$(grep -o '"tickInterval":[0-9]*' "$AMAO_AGENT" | cut -d: -f2)
    AMAO_CHECK=$(grep -o '"checkInterval":[0-9]*' "$AMAO_AGENT" | cut -d: -f2)
    AMAO_ENABLED=$(grep -c '"enabled":true' "$AMAO_AGENT")
    
    echo "📊 Amao Agent详情:"
    echo "   - tickInterval: ${AMAO_TICK:-'未设置'}ms"
    echo "   - checkInterval: ${AMAO_CHECK:-'未设置'}ms"
    echo "   - enabled: ${AMAO_ENABLED:-'未设置'}"
    
    # 验证30分钟设置
    if [ "$AMAO_TICK" = "1800000" ]; then
        echo "✅ Amao Agent tickInterval: 30分钟 (1800000ms) - 正确"
    else
        echo "❌ Amao Agent tickInterval: 不是30分钟"
    fi
    
    if [ "$AMAO_CHECK" = "1800000" ]; then
        echo "✅ Amao Agent checkInterval: 30分钟 (1800000ms) - 正确"
    else
        echo "❌ Amao Agent checkInterval: 不是30分钟"
    fi
else
    echo "❌ Amao Agent配置: 不存在"
fi

echo
echo "🔍 检查Amao Workspace配置..."
echo

# 检查amao workspace配置
if [ -f "$AMAO_WORKSPACE" ]; then
    WORKSPACE_SIZE=$(wc -c < "$AMAO_WORKSPACE")
    WORKSPACE_DATE=$(stat -f %Sm "$AMAO_WORKSPACE")
    echo "✅ Amao Workspace配置: 存在 (${WORKSPACE_SIZE} bytes, ${WORKSPACE_DATE})"
    
    # 提取workspace配置
    WORKSPACE_TICK=$(grep -o '"tickInterval":[0-9]*' "$AMAO_WORKSPACE" | cut -d: -f2)
    WORKSPACE_CHECK=$(grep -o '"checkInterval":[0-9]*' "$AMAO_WORKSPACE" | cut -d: -f2)
    WORKSPACE_ENABLED=$(grep -c '"enabled":true' "$AMAO_WORKSPACE")
    
    echo "📊 Amao Workspace详情:"
    echo "   - tickInterval: ${WORKSPACE_TICK:-'未设置'}ms"
    echo "   - checkInterval: ${WORKSPACE_CHECK:-'未设置'}ms"
    echo "   - enabled: ${WORKSPACE_ENABLED:-'未设置'}"
    
    # 验证30分钟设置
    if [ "$WORKSPACE_TICK" = "1800000" ]; then
        echo "✅ Workspace tickInterval: 30分钟 (1800000ms) - 正确"
    else
        echo "❌ Workspace tickInterval: 不是30分钟"
    fi
    
    if [ "$WORKSPACE_CHECK" = "1800000" ]; then
        echo "✅ Workspace checkInterval: 30分钟 (1800000ms) - 正确"
    else
        echo "❌ Workspace checkInterval: 不是30分钟"
    fi
else
    echo "❌ Amao Workspace配置: 不存在"
fi

echo
echo "🎯 统一配置状态总结..."
echo

# 计算配置完整性
TOTAL=3
CORRECT=0

# 检查main agent
if [ -f "$MAIN_AGENT" ] && [ "$(grep -o '"tickInterval":[0-9]*' "$MAIN_AGENT" | cut -d: -f2)" = "1800000" ]; then
    echo "✅ Main Agent: 30分钟tick interval已正确设置"
    CORRECT=$((CORRECT + 1))
else
    echo "❌ Main Agent: tick interval设置不正确"
fi

# 检查amao agent
if [ -f "$AMAO_AGENT" ] && [ "$(grep -o '"tickInterval":[0-9]*' "$AMAO_AGENT" | cut -d: -f2)" = "1800000" ]; then
    echo "✅ Amao Agent: 30分钟tick interval已正确设置"
    CORRECT=$((CORRECT + 1))
else
    echo "❌ Amao Agent: tick interval设置不正确"
fi

# 检查workspace配置
if [ -f "$AMAO_WORKSPACE" ] && [ "$(grep -o '"tickInterval":[0-9]*' "$AMAO_WORKSPACE" | cut -d: -f2)" = "1800000" ]; then
    echo "✅ Workspace配置: 30分钟tick interval已正确设置"
    CORRECT=$((CORRECT + 1))
else
    echo "❌ Workspace配置: tick interval设置不正确"
fi

echo
echo "📊 完整性: ${CORRECT}/${TOTAL} (${CORRECT}*33%)"

if [ $CORRECT -eq $TOTAL ]; then
    echo "✅ 所有Agent的30分钟tick interval已正确设置"
    echo "🎉 现在重启服务后，heartbeat机制将每30分钟检查一次！"
    exit 0
elif [ $CORRECT -gt 0 ]; then
    echo "⚠️ 部分Agent已正确设置，需要继续完善"
    echo "建议: 继续修复剩余配置或重启服务"
    exit 1
else
    echo "❌ 没有Agent正确设置，需要紧急处理"
    exit 2
fi

echo
echo "🔧 后续步骤..."
echo
echo "1. 重启OpenClaw服务使新配置生效"
echo "2. 验证heartbeat机制正常运行"
echo "3. 确认所有Agent的正常工作状态"
echo
echo "执行完成时间: $(date)"