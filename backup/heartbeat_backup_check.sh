#!/bin/bash

# Heartbeat配置文件备份检查脚本
# 创建时间: 2026-02-12 17:42
# 用途: 确保关键heartbeat文件都有备份

echo "=== Heartbeat配置文件备份检查 ==="
echo "检查时间: $(date)"
echo

# 备份目录
BACKUP_DIR="/Users/galthran2027/.openclaw/workspace/backup"

# 原始文件位置
MAIN_HEARTBEAT="/Users/galthran2027/.openclaw/HEARTBEAT.md"
AMAO_HEARTBEAT="/Users/galthran2027/.openclaw/workspace/agents/amao_workspace/HEARTBEAT.md"

# 备份文件位置
MAIN_BACKUP="$BACKUP_DIR/heartbeat_main_backup.md"
AMAO_BACKUP="$BACKUP_DIR/heartbeat_amao_backup.md"

echo "🔍 检查原始文件状态..."
echo

# 检查主heartbeat文件
if [ -f "$MAIN_HEARTBEAT" ]; then
    MAIN_SIZE=$(wc -c < "$MAIN_HEARTBEAT")
    MAIN_DATE=$(stat -f %Sm "$MAIN_HEARTBEAT")
    echo "✅ 主HEARTBEAT.md: 存在 (${MAIN_SIZE} bytes, ${MAIN_DATE})"
else
    echo "❌ 主HEARTBEAT.md: 不存在"
fi

# 检查阿毛专用heartbeat文件
if [ -f "$AMAO_HEARTBEAT" ]; then
    AMAO_SIZE=$(wc -c < "$AMAO_HEARTBEAT")
    AMAO_DATE=$(stat -f %Sm "$AMAO_HEARTBEAT")
    echo "✅ 阿毛HEARTBEAT.md: 存在 (${AMAO_SIZE} bytes, ${AMAO_DATE})"
else
    echo "❌ 阿毛HEARTBEAT.md: 不存在"
fi

echo
echo "🔍 检查备份文件状态..."
echo

# 检查主备份文件
if [ -f "$MAIN_BACKUP" ]; then
    MAIN_BACKUP_SIZE=$(wc -c < "$MAIN_BACKUP")
    MAIN_BACKUP_DATE=$(stat -f %Sm "$MAIN_BACKUP")
    echo "✅ 主备份文件: 存在 (${MAIN_BACKUP_SIZE} bytes, ${MAIN_BACKUP_DATE})"
else
    echo "❌ 主备份文件: 不存在"
fi

# 检查阿毛备份文件
if [ -f "$AMAO_BACKUP" ]; then
    AMAO_BACKUP_SIZE=$(wc -c < "$AMAO_BACKUP")
    AMAO_BACKUP_DATE=$(stat -f %Sm "$AMAO_BACKUP")
    echo "✅ 阿毛备份文件: 存在 (${AMAO_BACKUP_SIZE} bytes, ${AMAO_BACKUP_DATE})"
else
    echo "❌ 阿毛备份文件: 不存在"
fi

echo
echo "📊 备份状态总结..."
echo

# 计算备份完整性
TOTAL_FILES=2
BACKUP_COUNT=0

if [ -f "$MAIN_HEARTBEAT" ] && [ -f "$MAIN_BACKUP" ]; then
    BACKUP_COUNT=$((BACKUP_COUNT + 1))
    echo "✅ 主HEARTBEAT.md: 已备份"
else
    echo "❌ 主HEARTBEAT.md: 未完整备份"
fi

if [ -f "$AMAO_HEARTBEAT" ] && [ -f "$AMAO_BACKUP" ]; then
    BACKUP_COUNT=$((BACKUP_COUNT + 1))
    echo "✅ 阿毛HEARTBEAT.md: 已备份"
else
    echo "❌ 阿毛HEARTBEAT.md: 未完整备份"
fi

echo
echo "🎯 备份完整性: ${BACKUP_COUNT}/${TOTAL_FILES} (${BACKUP_COUNT}*50%)"

if [ $BACKUP_COUNT -eq $TOTAL_FILES ]; then
    echo "✅ 所有关键文件已完整备份"
    exit 0
elif [ $BACKUP_COUNT -gt 0 ]; then
    echo "⚠️ 部分文件已备份，需要完善"
    exit 1
else
    echo "❌ 没有文件被备份，需要紧急处理"
    exit 2
fi

echo
echo "🔧 建议的备份策略..."
echo
echo "1. 定期备份：每天自动备份关键配置文件"
echo "2. 版本控制：使用Git管理配置文件变更"
echo "3. 多重备份：创建多个备份副本"
echo "4. 验证机制：定期验证备份文件的完整性"
echo
echo "执行时间: $(date)"