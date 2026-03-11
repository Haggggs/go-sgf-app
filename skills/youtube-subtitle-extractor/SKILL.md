# YouTube字幕提取 Skill

## 功能

自动化完成以下流程：
1. 使用 agent Browser 打开 YouTube 并搜索视频
2. 使用 yt-dlp 脚本提取字幕
3. 清理字幕（去除时间戳和重复）
4. 发送字幕给用户

## 前置要求

1. 安装 agent-browser: `npm install -g agent-browser`
2. 安装 yt-dlp: `brew install yt-dlp`
3. 字幕提取脚本：`~/.openclaw/workspace/scripts/youtube-subtitle.sh`

## 使用方法

### 1. 搜索视频

```bash
agent-browser open "https://www.youtube.com/results?search_query=关键词"
```

### 2. 获取视频URL

从页面快照中获取视频链接，或者让用户提供视频链接

### 3. 提取字幕

```bash
~/.openclaw/workspace/scripts/youtube-subtitle.sh "视频URL"
```

### 4. 清理字幕

```bash
# 去除时间戳和重复
yt-dlp --write-subs --write-auto-subs --sub-lang en --skip-download -o "/tmp/subtitle" "视频URL"
```

## 自动化脚本

### youtube-subtitle.sh

位置：`~/.openclaw/workspace/scripts/youtube-subtitle.sh`

```bash
#!/bin/bash
# YouTube字幕提取工具

VIDEO="$1"

if [ -z "$1" ]; then
    echo "用法: $0 <YouTube视频URL>"
    exit 1
fi

echo "📥 正在提取字幕..."

yt-dlp --write-subs --write-auto-subs --sub-lang "en,zh-CN,zh-TW,ja" \
    --skip-download --no-warnings \
    -o "/tmp/youtube_subtitle_temp" "$VIDEO"

SUBTITLE_FILE=$(ls -t /tmp/youtube_subtitle_temp*.vtt 2>/dev/null | head -1)

if [ -n "$SUBTITLE_FILE" ]; then
    echo "✅ 字幕提取成功！"
    echo "📁 文件: $SUBTITLE_FILE"
else
    echo "❌ 无法提取字幕"
fi
```

## 完整工作流

1. **打开YouTube搜索**
   ```bash
   agent-browser open "https://www.youtube.com/results?search_query=关键词"
   ```

2. **获取视频链接**（用户指定或从页面获取）

3. **提取字幕**
   ```bash
   ~/.openclaw/workspace/scripts/youtube-subtitle.sh "视频URL"
   ```

4. **清理并发送**
   - 使用 yt-dlp 获取清洁版字幕
   - 去除时间戳和重复内容
   - 分段发送到飞书

## 注意事项

- YouTube可能有地区限制
- 需要处理字幕语言选择
- 视频长度影响提取时间
- 飞书有字数限制，需分段发送

## 示例

提取"US Iran war"相关视频字幕：
1. `agent-browser open "https://www.youtube.com/results?search_query=US+Iran+war+latest"`
2. 点击第一个视频
3. 运行字幕提取脚本
4. 发送清理后的字幕给用户
