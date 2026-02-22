#!/bin/bash

# Heartbeat配置文件存档验证脚本
# 创建时间: 2026-02-12 18:19
# 功能: 验证存档的配置文件完整性

echo "=== Heartbeat配置文件存档验证 ==="
echo "验证时间: $(date)"
echo

# 存档目录
ARCHIVE_DIR="/Users/galthran2027/.openclaw/workspace/heartbeat_config_archive"
MAIN_BACKUP="$ARCHIVE_DIR/main_agent_1800000_tickInterval_backup.json"
AMAO_BACKUP="$ARCHIVE_DIR/amao_agent_1800000_tickInterval_backup.json"
CHANGE_LOG="$ARCHIVE_DIR/2026-02-12_tick_interval_config_changes.md"

echo "🔍 检查存档文件完整性..."
echo

# 检查存档目录
if [ -d "$ARCHIVE_DIR" ]; then
    echo "✅ 存档目录: 存在"
else
    echo "❌ 存档目录: 不存在"
fi

# 检查main agent备份
if [ -f "$MAIN_BACKUP" ]; then
    MAIN_SIZE=$(wc -c < "$MAIN_BACKUP")
    MAIN_DATE=$(stat -f %Sm "$MAIN_BACKUP")
    echo "✅ Main Agent备份: 存在 (${MAIN_SIZE} bytes, ${MAIN_DATE})"
    
    # 验证tickInterval设置
    MAIN_TICK=$(grep -o '"tickInterval":[0-9]*' "$MAIN_BACKUP" | cut -d: -f2)
    if [ "$MAIN_TICK" = "1800000" ]; then
        echo "✅ Main Agent tickInterval: 30分钟 (1800000ms) - 正确存档"
    else
        echo "❌ Main Agent tickInterval: 存档不正确"
    fi
else
    echo "❌ Main Agent备份: 不存在"
fi

# 检查amao agent备份
if [ -f "$AMAO_BACKUP" ]; then
    AMAO_SIZE=$(wc -c < "$AMAO_BACKUP")
    AMAO_DATE=$(stat -f %Sm "$AMAO_BACKUP")
    echo "✅ Amao Agent备份: 存在 (${AMAO_SIZE} bytes, ${AMAO_DATE})"
    
    # 验证tickInterval设置
    AMAO_TICK=$(grep -o '"tickInterval":[0-9]*' "$AMAO_BACKUP" | cut -d: -f2)
    if [ "$AMAO_TICK" = "1800000" ]; then
        echo "✅ Amao Agent tickInterval: 30分钟 (1800000ms) - 正确存档"
    else
        echo "❌ Amao Agent tickInterval: 存档不正确"
    fi
else
    echo "❌ Amao Agent备份: 不存在"
fi

# 检查变更日志
if [ -f "$CHANGE_LOG" ]; then
    LOG_SIZE=$(wc -c < "$CHANGE_LOG")
    LOG_DATE=$(stat -f %Sm "$CHANGE_LOG")
    echo "✅ 变更日志: 存在 (${LOG_SIZE} bytes, ${LOG_DATE})"
else
    echo "❌ 变更日志: 不存在"
fi

echo
echo "📊 存档完整性验证..."
echo

# 计算存档完整性
TOTAL=4
COMPLETE=0

[ -d "$ARCHIVE_DIR" ] && COMPLETE=$((COMPLETE + 1))
[ -f "$MAIN_BACKUP" ] && COMPLETE=$((COMPLETE + 1))
[ -f "$AMAO_BACKUP" ] && COMPLETE=$((COMPLETE + 1))
[ -f "$CHANGE_LOG" ] && COMPLETE=$((COMPLETE + 1))

echo "存档完整性: ${COMPLETE}/${TOTAL} (${COMPLETE}*25%)"

if [ $COMPLETE -eq $TOTAL ]; then
    echo "✅ 所有存档文件完整性验证通过"
    echo "🎉 Heartbeat配置文件变更已完整存档！"
    echo "📁 存档位置: $ARCHIVE_DIR"
    exit 0
elif [ $COMPLETE -ge 2 ]; then
    echo "⚠️ 部分存档文件完整，需要继续完善"
    exit 1
else
    echo "❌ 存档不完整，需要紧急处理"
    exit 2
fi

echo
echo "🔧 存档文件列表:"
ls -la "$ARCHIVE_DIR/" | tail -5
echo
echo "验证完成时间: $(date)"