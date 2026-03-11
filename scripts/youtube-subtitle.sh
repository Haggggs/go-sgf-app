#!/bin/bash
# YouTube字幕提取工具
# 用法: ./youtube-subtitle.sh <YouTube视频URL>

if [ -z "$1" ]; then
    echo "
📺 YouTube字幕提取工具

用法: 
  $0 <YouTube视频URL>
  $0 <YouTube视频ID>

示例: 
  $0 https://www.youtube.com/watch?v=dQw4w9WgXcQ
  $0 dQw4w9WgXcQ
"
    exit 1
fi

VIDEO="$1"

echo "📥 正在提取字幕..."
echo "📺 视频: $VIDEO"

# 尝试提取字幕（自动选择最佳语言）
yt-dlp --write-subs --write-auto-subs --sub-lang "en,zh-CN,zh-TW,ja" \
    --skip-download --no-warnings \
    -o "/tmp/youtube_subtitle_temp" "$VIDEO" 2>&1

# 查找生成的字幕文件
SUBTITLE_FILE=$(ls -t /tmp/youtube_subtitle_temp*.vtt 2>/dev/null | head -1)

if [ -n "$SUBTITLE_FILE" ]; then
    echo ""
    echo "✅ 字幕提取成功！"
    echo "📁 原始文件: $SUBTITLE_FILE"
    
    # 输出清洁版本
    echo ""
    echo "--- 字幕内容 ---"
    # 转换为纯文本
    sed -E 's/<[^>]+>//g' "$SUBTITLE_FILE" | \
        sed '/^$/d' | \
        sed 's/^.*-->.*$//' | \
        sed '/^$/d' | \
        head -500
    
    echo ""
    echo "--- 结束 ---"
else
    echo "❌ 无法提取字幕，可能该视频没有字幕"
fi
