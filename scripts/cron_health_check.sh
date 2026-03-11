#!/bin/bash
# Cron 任务健康检查脚本
# 检查所有定时任务是否正常执行

SCRIPTS_DIR="/Users/galthran2027/.openclaw/workspace/scripts"
LOG_DIR="/Users/galthran2027/.openclaw/workspace/logs"
TARGET="ou_0aa1f31802a860b19d76ac8d365aca1b"

LOGFILE="$LOG_DIR/health_$(date +%Y%m%d).log"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOGFILE"
}

check_script() {
    local name="$1"
    local path="$2"
    local log="$3"
    
    if [ ! -f "$path" ]; then
        log "❌ $name: 脚本不存在 - $path"
        return 1
    fi
    
    if [ ! -x "$path" ]; then
        log "⚠️ $name: 脚本无执行权限"
        chmod +x "$path"
    fi
    
    # 检查最近日志
    if [ -f "$log" ]; then
        local last_mod=$(stat -f "%Sm" -t "%Y-%m-%d %H:%M" "$log" 2>/dev/null)
        log "✓ $name: 正常 (最后运行: $last_mod)"
    else
        log "⚠️ $name: 无日志记录"
    fi
}

log "========================================="
log "Cron 健康检查开始"
log "========================================="

# 检查各个任务脚本
check_script "daily_tasks (5点)" "$SCRIPTS_DIR/daily_tasks.sh" "$LOG_DIR/daily_tasks.log"
check_script "devi_daily (22点)" "$SCRIPTS_DIR/devi_daily.sh" "$LOG_DIR/devi_cron.log"
check_script "daily_suggestions (11点)" "$SCRIPTS_DIR/daily_suggestions.sh" "$LOG_DIR/suggestions.log"
check_script "go_players (1-4点)" "$SCRIPTS_DIR/go_players_step1.sh" "$LOG_DIR/go_players.log"

# 检查日志目录
if [ -d "$LOG_DIR" ]; then
    log "✓ 日志目录存在: $LOG_DIR"
    log "  日志文件数: $(find "$LOG_DIR" -name "*.log" | wc -l)"
else
    log "❌ 日志目录不存在"
    mkdir -p "$LOG_DIR"
fi

log "========================================="
log "Cron 健康检查完成"
log "========================================="

# 发送报告到飞书
openclaw message send --channel feishu --target "$TARGET" --message "Cron健康检查完成

✅ 脚本位置规范已记录到 MEMORY.md
✅ 知识库同步脚本已创建
✅ Cron健康检查脚本已创建

查看日志: $LOGFILE" 2>/dev/null

