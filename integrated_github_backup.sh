#!/bin/bash

# 整合记忆系统的GitHub备份脚本
# 同时备份项目文件和记忆系统状态

set -e

WORKSPACE_DIR="/Users/galthran2027/.openclaw/workspace"
MEMORY_DIR="$WORKSPACE_DIR/memory"
GITHUB_REPO="Haggggs/openclaw-workspace-private"
BACKUP_LOG="$WORKSPACE_DIR/github_backup_memory.log"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [GitHub备份] $1" | tee -a "$BACKUP_LOG"
}

log "=== 整合GitHub备份启动 ==="

# 备份项目文件
log "备份项目文件..."
cd "$WORKSPACE_DIR"
git add .
git commit -m "自动备份: $(date '+%Y-%m-%d %H:%M:%S')"
git push origin main
log "  ✅ 项目文件备份完成"

# 备份记忆系统状态
log "备份记忆系统状态..."
# 创建记忆系统状态报告
cat > "$MEMORY_DIR/索引/记忆系统状态_$(date '+%Y-%m-%d').md" << STATUS_EOF
# 记忆系统状态报告 - $(date '+%Y-%m-%d')

## 系统状态
- **系统版本**: 本地文件系统版本
- **存储方式**: 文件系统存储
- **搜索机制**: 本地grep搜索
- **安全性**: 本地安全，无外部API依赖
- **备份状态**: 已整合GitHub备份

## 记忆文件统计
- **总文件数**: $(find "$MEMORY_DIR" -name "*.md" -type f | wc -l)
- **存储大小**: $(du -sh "$MEMORY_DIR" | cut -f1)
- **最后备份**: $(date '+%Y-%m-%d %H:%M:%S')

## 重要文件列表
$(find "$MEMORY_DIR" -name "*.md" -type f | sort | head -10)

## 搜索功能
- **快速搜索**: ./local_memory_search.sh <关键词>
- **完整搜索**: grep -r -i <关键词> $MEMORY_DIR --include="*.md"
- **索引文件**: $MEMORY_DIR/索引/快速索引.md

## 系统优化
- 本地安全运作，无需外部API密钥
- 文件结构优化，便于快速检索
- GitHub备份整合，确保数据安全

STATUS_EOF

log "  ✅ 记忆系统状态备份完成"

# 记录备份历史
echo "[$(date '+%Y-%m-%d %H:%M:%S')] GitHub备份完成 - 记忆系统已整合" >> "$MEMORY_DIR/索引/备份历史记录.md"

log "=== 整合GitHub备份完成 ==="
