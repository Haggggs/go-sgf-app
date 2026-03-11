#!/bin/bash
# 雪球数据自动采集脚本
# 配合 OpenClaw cron job 使用

# 配置
DATA_DIR="$HOME/.openclaw/workspace/knowledge/情绪数据"
TODAY=$(date +%Y-%m-%d)
LOG_FILE="$DATA_DIR/collector.log"

# 确保目录存在
mkdir -p "$DATA_DIR"

echo "$(date '+%Y-%m-%d %H:%M:%S') - 开始采集雪球数据" >> "$LOG_FILE"

# 使用 Python 脚本采集数据
python3 "$DATA_DIR/collector_xueqiu.py" >> "$LOG_FILE" 2>&1

echo "$(date '+%Y-%m-%d %H:%M:%S') - 采集完成" >> "$LOG_FILE"
