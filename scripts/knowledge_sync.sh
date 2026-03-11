#!/bin/bash
# 知识库自动同步脚本
# 将本地知识库同步到 Obsidian

DATE=$(date +%Y-%m-%d)
OBSIDIAN_DIR="$HOME/Obsidian/DeviKnowledge"
LOCAL_KNOWLEDGE="$HOME/.openclaw/workspace/knowledge"

echo "=== 知识库同步开始 ==="
echo "时间: $(date)"

# 1. 本地 → Obsidian (排除OCR分页结果)
echo "[1] 同步本地 → Obsidian..."
sync_to_obsidian() {
    local src="$1"
    local rel_path="${src#$LOCAL_KNOWLEDGE/}"
    local dest="$OBSIDIAN_DIR/$rel_path"
    local dest_dir=$(dirname "$dest")
    
    # 跳过OCR分页结果
    if [[ "$rel_path" == "电子书/book1_page_"*".txt" ]]; then
        return 0
    fi
    
    mkdir -p "$dest_dir"
    cp -f "$src" "$dest"
}

export -f sync_to_obsidian
find "$LOCAL_KNOWLEDGE" -type f ! -path "*/.*" | while read -r f; do sync_to_obsidian "$f"; done

# 2. Obsidian → 本地 (补充缺失)
echo "[2] 同步 Obsidian → 本地..."
sync_from_obsidian() {
    local src="$1"
    local rel_path="${src#$OBSIDIAN_DIR/}"
    local dest="$LOCAL_KNOWLEDGE/$rel_path"
    local dest_dir=$(dirname "$dest")
    
    # 跳过临时文件
    if [[ "$rel_path" == *.tmp ]]; then
        return 0
    fi
    
    if [ ! -f "$dest" ]; then
        mkdir -p "$dest_dir"
        cp -f "$src" "$dest"
        echo "  新增: $rel_path"
    fi
}

export -f sync_from_obsidian
find "$OBSIDIAN_DIR" -type f ! -path "*/.*" | while read -r f; do sync_from_obsidian "$f"; done

echo "=== 知识库同步完成 ==="
