#!/bin/bash

# 本地记忆文件快速搜索脚本
# 专注本地安全，无需外部API密钥

set -e

MEMORY_DIR="/Users/galthran2027/.openclaw/workspace/memory"
SEARCH_TERM="$1"

if [ -z "$SEARCH_TERM" ]; then
    echo "用法: $0 <搜索关键词>"
    exit 1
fi

echo "搜索关键词: $SEARCH_TERM"
echo "搜索路径: $MEMORY_DIR"
echo "========================================"

# 使用grep进行本地搜索
grep -r -i -n "$SEARCH_TERM" "$MEMORY_DIR" --include="*.md" | head -20

echo "========================================"
echo "搜索完成。如需查看完整结果，请使用:"
echo "grep -r -i '$SEARCH_TERM' '$MEMORY_DIR' --include=\"*.md\""
