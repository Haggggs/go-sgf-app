#!/bin/bash
# 自动图片分析脚本

INBOUND_DIR="$HOME/.openclaw/media/inbound"
PROCESSED_DIR="$HOME/.openclaw/media/processed"
SKILL_SCRIPT="$HOME/.openclaw/workspace/skills/ocr-minimax/ocr_handler.py"

# 检查是否有新图片（过去5分钟内创建）
find "$INBOUND_DIR" -type f -mmin -5 \( -name "*.jpg" -o -name "*.png" -o -name "*.jpeg" -o -name "*.gif" \) | while read img; do
    echo "发现新图片: $img"
    
    # 使用MiniMax分析
    result=$(python3 "$SKILL_SCRIPT" -i "$img" -m minimax 2>&1)
    
    echo "$result"
    
    # 移至已处理目录
    mv "$img" "$PROCESSED_DIR/"
done
