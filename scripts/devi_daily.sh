#!/bin/bash
# Devi 每日主动任务 - 每晚10点运行
# 功能：知识库整理 + 双向同步 + 搜索最新信息

echo "========================================="
echo "Devi 每日主动任务开始 - $(date)"
echo "========================================="

WORKDIR="/Users/galthran2027/.openclaw/workspace"
LOGFILE="$WORKDIR/logs/devi_daily.log"
REPORTFILE="$WORKDIR/devi_daily_report_$(date +%Y%m%d).md"

OBSIDIAN_DIR="$HOME/Obsidian/DeviKnowledge"
LOCAL_KNOWLEDGE="$WORKDIR/knowledge"

# ============================================
# 1. 知识库整理 - 双向同步
# ============================================
echo "[1] 知识库整理 (双向同步)..."

# 1.1 本地 → Obsidian (排除OCR分页结果)
echo "  [1.1] 本地 → Obsidian..."
sync_to_obsidian() {
    local src="$1"
    local filename=$(basename "$src")
    
    # 跳过OCR分页结果 book1_page_*.txt
    if [[ "$filename" == "book1_page_"*".txt" ]]; then
        return 0
    fi
    
    case "$filename" in
        *四种疾病*|*医学*|*临床*|*DCT*|*patient*|*recruitment*)
            dest="$OBSIDIAN_DIR/devi/plans/"
            ;;
        *角色*|*roles*|*配合工作*|*画像*)
            dest="$OBSIDIAN_DIR/devi/"
            ;;
        2026-*)
            dest="$OBSIDIAN_DIR/"
            ;;
        *)
            dest="$OBSIDIAN_DIR/"
            ;;
    esac
    
    mkdir -p "$dest"
    if [ ! -f "$dest$filename" ] || [ "$src" -nt "$dest$filename" ]; then
        cp -f "$src" "$dest" 2>/dev/null
        echo "    → $dest"
        return 1
    fi
    return 0
}

# 同步根目录
for file in "$LOCAL_KNOWLEDGE"/*.md; do
    [ -f "$file" ] && sync_to_obsidian "$file"
done

# 1.2 Obsidian → 本地 (补充缺失内容)
echo "  [1.2] Obsidian → 本地 (补充缺失)..."

# 同步 devi/plans
if [ -d "$OBSIDIAN_DIR/devi/plans" ]; then
    mkdir -p "$LOCAL_KNOWLEDGE/devi/plans"
    for file in "$OBSIDIAN_DIR/devi/plans"/*.md; do
        [ -f "$file" ] && cp -f "$file" "$LOCAL_KNOWLEDGE/devi/plans/" 2>/dev/null
    done
    echo "    已同步 devi/plans ($(ls "$OBSIDIAN_DIR/devi/plans"/*.md 2>/dev/null | wc -l) 个文件)"
fi

# 同步 devi/notes
if [ -d "$OBSIDIAN_DIR/devi/notes" ]; then
    mkdir -p "$LOCAL_KNOWLEDGE/devi/notes"
    for file in "$OBSIDIAN_DIR/devi/notes"/*; do
        [ -f "$file" ] && cp -f "$file" "$LOCAL_KNOWLEDGE/devi/notes/" 2>/dev/null
    done
    echo "    已同步 devi/notes"
fi

# 1.3 同步四种疾病报告
echo "  [1.3] 同步四种疾病报告..."
[ -f "$WORKDIR/四种疾病最新医学研究进展报告2024-2026.md" ] && \
    cp -f "$WORKDIR/四种疾病最新医学研究进展报告2024-2026.md" "$OBSIDIAN_DIR/devi/" 2>/dev/null

# 1.4 同步当天日记
if [ -d "$WORKDIR/memory" ]; then
    TODAY=$(date +%Y-%m-%d)
    for file in "$WORKDIR/memory"/${TODAY}*.md; do
        [ -f "$file" ] && cp -f "$file" "$OBSIDIAN_DIR/" 2>/dev/null
    done
fi

# 1.5 清理临时文件
echo "  [1.5] 清理临时文件..."
find "$WORKDIR" -name "*.tmp" -delete 2>/dev/null

echo "  知识库整理完成"

# ============================================
# 2. 搜索最新信息
# ============================================
echo "[2] 搜索最新信息..."

QUERIES=(
    "AI agent workflow automation"
    "OCR EasyOCR document recognition" 
    "decentralized clinical trial DCT"
    "weather trading quantitative finance"
    "knowledge management Obsidian"
)

TITLES=(
    "AI Agents 工作流自动化"
    "OCR 文档识别技术"
    "去中心化临床试验 DCT"
    "量化交易天气策略"
    "知识管理 Obsidian"
)

echo "# Devi 每日资讯报告 - $(date '+%Y年%m月%d日')" > "$REPORTFILE"
echo "" >> "$REPORTFILE"
echo "## 知识库同步" >> "$REPORTFILE"
echo "" >> "$REPORTFILE"
echo "- 双向同步完成" >> "$REPORTFILE"
echo "" >> "$REPORTFILE"
echo "## 今日关注领域最新进展" >> "$REPORTFILE"
echo "" >> "$REPORTFILE"

search_github() {
    local title="$1"
    local query="$2"
    echo "### $title" >> "$REPORTFILE"
    echo "" >> "$REPORTFILE"
    echo "**GitHub 热门项目:**" >> "$REPORTFILE"
    result=$(gh search repos "$query" --limit 3 --sort stars --order desc 2>/dev/null)
    if [ -n "$result" ]; then
        echo '```' >> "$REPORTFILE"
        echo "$result" >> "$REPORTFILE"
        echo '```' >> "$REPORTFILE"
    else
        echo "暂无数据" >> "$REPORTFILE"
    fi
    echo "" >> "$REPORTFILE"
}

i=0
for query in "${QUERIES[@]}"; do
    title="${TITLES[$i]}"
    search_github "$title" "$query"
    i=$((i+1))
done

echo "---" >> "$REPORTFILE"
echo "" >> "$REPORTFILE"
echo "## 时间线" >> "$REPORTFILE"
echo "" >> "$REPORTFILE"
echo "- $(date '+%Y-%m-%d %H:%M'): 知识库双向同步完成" >> "$REPORTFILE"
echo "" >> "$REPORTFILE"
echo "*由 Devi 自动生成 - $(date)*" >> "$REPORTFILE"

echo "[3] 报告已生成: $REPORTFILE"

# 记录日志
echo "$(date): Daily task completed" >> $LOGFILE

echo "========================================="
echo "Devi 每日任务完成 - $(date)"
echo "========================================="
