"""
TTS技能 README
"""

# TTS (Text-to-Speech) 技能

## 🎯 技能概述

TTS (Text-to-Speech) 技能是将文本转换为语音文件并播放的技能。
支持多语言、多声音、语速调节等功能。

## ✅ 功能特性

- 🎙️ **文本转语音**: 将任意文本转换为语音文件
- 🌐 **多语言支持**: 中文、英文、日文等多种语言
- 👥 **多声音**: 男声、女声、童声等多种声音选择
- ⚡ **语速调节**: 支持0.5x-2.0x语速调节
- 🔊 **音量控制**: 支持0.0-1.0音量调节
- 📁 **格式支持**: MP3、WAV、OGG等音频格式
- ▶️ **自动播放**: 生成语音后自动播放
- 📱 **文件导出**: 可导出音频文件供其他应用使用

## 🚀 安装和使用

### 基本使用

```python
from skills.tts_skill import TTSSkill

# 创建TTS技能实例
tts = TTSSkill()

# 转换文本为语音
result = tts.text_to_speech("您好！这是语音测试。")

if result["success"]:
    print(f"语音文件已生成: {result['filename']}")
else:
    print(f"转换失败: {result['error']}")
```

### 高级功能

```python
# 设置声音
tts.set_voice("default")

# 设置语言
tts.set_language("zh")

# 调节语速
tts.adjust_speed(1.2)

# 调节音量
tts.adjust_volume(0.8)

# 创建语音消息
message = tts.create_voice_message("这是一条语音消息")
```

### 查看可用选项

```python
# 查看可用声音
voices = tts.list_voices()
print(voices["voices"])

# 查看可用语言
languages = tts.list_languages()
print(languages["languages"])
```

## 📊 参数说明

### text_to_speech 参数

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| text | str | - | 要转换的文本 |
| voice | str | "default" | 声音类型 |
| language | str | "zh" | 语言代码 |
| rate | float | 1.0 | 语速 (0.5-2.0) |
| volume | float | 1.0 | 音量 (0.0-1.0) |
| output_format | str | "mp3" | 输出格式 |
| auto_play | bool | True | 是否自动播放 |

### 可用声音

- `default`: 默认声音
- `male`: 男声
- `female`: 女声
- `child`: 童声
- `elderly`: 老年声

### 可用语言

- `zh`: 中文
- `en`: 英文
- `ja`: 日文
- `ko`: 韩文
- `fr`: 法文
- `de`: 德文
- `es`: 西班牙文

## 🎮 使用示例

### 1. 基本语音合成

```python
from skills.tts_skill import TTSSkill

tts = TTSSkill()

# 中文语音
result = tts.text_to_speech(
    "你好，世界！",
    language="zh",
    voice="female"
)

# 英文语音
result = tts.text_to_speech(
    "Hello, World!",
    language="en",
    voice="male"
)
```

### 2. 语音消息创建

```python
# 创建语音通知
notification = tts.create_voice_message(
    "您有新的消息，请注意查收。"
)

# 创建语音播报
announcement = tts.create_voice_message(
    "会议即将开始，请各位同事做好准备。",
    rate=1.2
)
```

### 3. 个性化设置

```python
# 设置声音类型
tts.set_voice("female")  # 女声
tts.set_language("en")   # 英文
tts.adjust_speed(0.8)    # 较慢语速
tts.adjust_volume(0.9)   # 较大声量

# 使用设置转换语音
result = tts.text_to_speech("This is a personalized voice message.")
```

## 📁 文件输出

默认输出目录：`/Users/galthran2027/.openclaw/media/voices/`

生成的文件格式：`tts_{timestamp}.{format}`

## 🔧 故障排除

### 常见问题

1. **语音生成失败**
   - 检查文本是否为空
   - 确认系统音频正常
   - 检查输出目录权限

2. **播放失败**
   - 检查系统音量设置
   - 确认音频文件完整性
   - 检查音频播放器兼容性

3. **声音选择失败**
   - 查看可用声音列表
   - 确认声音名称正确
   - 在macOS上使用`say -v ?`查看可用声音

### 系统要求

- macOS系统 (使用内置say命令)
- Python 3.6+
- 音频输出设备

## 🎊 技能信息

- **技能名称**: TTS (Text-to-Speech) Skill
- **版本**: 1.0.0
- **创建时间**: 2026-02-11
- **支持系统**: macOS
- **依赖**: 无外部依赖 (使用系统内置TTS)

## 📈 性能指标

- **转换速度**: 通常1-3秒
- **文件大小**: 根据文本长度和格式变化
- **播放延迟**: 立即播放
- **语言支持**: 7种语言
- **声音类型**: 5种基本声音

## 💡 使用建议

1. **文本优化**: 使用清晰、简洁的文本
2. **语速调节**: 根据内容调整语速
3. **声音选择**: 根据场景选择合适声音
4. **文件管理**: 定期清理生成的音频文件

---

🎙️ **开始使用TTS技能，让您的应用具备语音输出能力！**