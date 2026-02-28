#!/bin/bash

# 飞书配置备份脚本
# 创建时间: 2026年2月11日 10:52
# 用途: 自动备份飞书配置信息

BACKUP_DIR="/Users/galthran2027/.openclaw/workspace/backup/feishu"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")

# 创建备份目录
mkdir -p "$BACKUP_DIR"

# 备份配置文件
echo "开始备份飞书配置..."

# 复制主配置文件
cp /Users/galthran2027/.openclaw/workspace/.env "$BACKUP_DIR/.env_$TIMESTAMP.bak"
cp /Users/galthran2027/.openclaw/workspace/.feishu_credentials.json "$BACKUP_DIR/feishu_credentials_$TIMESTAMP.bak"
cp /Users/galthran2027/.openclaw/workspace/skills/feishu_doc/config.json "$BACKUP_DIR/feishu_doc_config_$TIMESTAMP.bak"
cp /Users/galthran2027/.openclaw/workspace/skills/feishu_wiki/config.json "$BACKUP_DIR/feishu_wiki_config_$TIMESTAMP.bak"
cp /Users/galthran2027/.openclaw/workspace/feishu_config_record.md "$BACKUP_DIR/feishu_config_record_$TIMESTAMP.bak"

# 生成备份报告
cat > "$BACKUP_DIR/backup_report_$TIMESTAMP.txt" << EOF
飞书配置备份报告
==================
备份时间: $(date +"%Y-%m-%d %H:%M:%S")
备份位置: $BACKUP_DIR
备份文件列表:
- .env_$TIMESTAMP.bak
- feishu_credentials_$TIMESTAMP.bak
- feishu_doc_config_$TIMESTAMP.bak
- feishu_wiki_config_$TIMESTAMP.bak
- feishu_config_record_$TIMESTAMP.bak
配置状态: 已完成
==================
EOF

echo "✅ 飞书配置备份完成"
echo "备份位置: $BACKUP_DIR"
echo "备份文件数: 5"
echo "备份时间: $TIMESTAMP"