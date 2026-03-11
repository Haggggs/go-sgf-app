#!/bin/bash
# 批量转换电子书到 TXT
# 电子书目录

EBOOK_DIR="$HOME/Downloads/readlist 2024P1"
OUTPUT_DIR="$HOME/Downloads/电子书_txt"
CALIBRE="/Applications/calibre.app/Contents/MacOS/ebook-convert"

mkdir -p "$OUTPUT_DIR"

# 转换函数
convert_ebook() {
    local input="$1"
    local filename=$(basename "$input")
    local name_without_ext="${filename%.*}"
    
    # 清理文件名（去掉作者等多余信息）
    local clean_name=$(echo "$name_without_ext" | sed 's/（.*//' | sed 's/(.*//' | sed 's/【.*】//' | sed 's/\[.*\]//' | cut -c1-50)
    
    local output="$OUTPUT_DIR/${clean_name}.txt"
    
    if [ -f "$output" ]; then
        echo "  已存在: $clean_name"
        return 0
    fi
    
    echo "  转换: $clean_name"
    "$CALIBRE" "$input" "$output" --txt-line-length 0 2>/dev/null
}

# 遍历所有电子书
echo "开始转换电子书到 TXT..."
echo "源目录: $EBOOK_DIR"
echo "输出目录: $OUTPUT_DIR"
echo ""

count=0
for file in "$EBOOK_DIR"/*.mobi "$EBOOK_DIR"/*.epub "$EBOOK_DIR"/*.azw3; do
    if [ -f "$file" ]; then
        convert_ebook "$file"
        count=$((count + 1))
    fi
done

echo ""
echo "转换完成! 共处理 $count 本书"
echo "输出目录: $OUTPUT_DIR"

# 列出转换结果
echo ""
echo "转换结果:"
ls -la "$OUTPUT_DIR/" | head -20
