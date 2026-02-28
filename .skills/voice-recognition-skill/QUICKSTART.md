# 语音识别技能快速开始指南

## 🚀 3分钟快速上手

### 1. 基础使用
```python
from voice_recognition import VoiceRecognitionSkill

# 创建技能实例
skill = VoiceRecognitionSkill()

# 识别音频文件
result = skill.recognize_audio("your_audio.ogg")
print("识别结果:", result['text'])
print("置信度:", result['confidence'])
```

### 2. 批量处理
```python
# 批量识别多个文件
audio_files = ["audio1.ogg", "audio2.mp3", "audio3.wav"]
results = skill.batch_recognize(audio_files)

for i, result in enumerate(results):
    print(f"文件{i+1}: {result['text'][:50]}...")
```

### 3. 配置自定义
```python
# 自定义语言和模型类型
skill = VoiceRecognitionSkill(
    language="zh-CN",        # 中文
    model_type="conversation" # 对话模型
)

# 获取性能统计
stats = skill.get_performance_stats()
print("成功率:", f"{stats['success_rate']:.1%}")
```

## 📋 支持的音频格式

- **OGG** - 推荐格式，文件小音质好
- **MP3** - 最常用的音频格式
- **WAV** - 无损音频格式
- **FLAC** - 高保真音频格式
- **M4A** - Apple音频格式
- **AAC** - 高级音频编码

## 🔧 环境准备

### 安装依赖
```bash
# 安装基础依赖
pip install -r requirements.txt

# 安装音频处理工具
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get install ffmpeg

# Windows
# 下载并添加ffmpeg到PATH
```

### 验证安装
```bash
# 运行测试脚本
python examples/test_voice_recognition.py

# 运行演示
python examples/basic_usage.py
```

## 🎯 常见问题

### Q1: 如何提高识别准确率？
- 使用高质量的音频文件
- 确保环境安静，减少背景噪音
- 选择合适的模型类型（/general / /conversation / /meeting）

### Q2: 支持哪些语言？
- 中文（简体/繁体）
- 英语（美式/英式）
- 日语、韩语
- 西班牙语、法语、德语

### Q3: 如何处理长音频？
技能会自动分段处理长音频文件，支持最长1小时的音频。

### Q4: 有哪些配置选项？
- 语言设置
- 模型类型
- 优化级别
- 输出格式
- 性能参数

## 📊 性能优化

### 多线程处理
```python
# 自定义并行度
skill = VoiceRecognitionSkill()
skill.performance_config.max_workers = 8  # 默认为4
```

### 缓存配置
```python
# 启用缓存提高重复处理速度
skill.performance_config.enable_cache = True
```

## 🎊 下一步

- 查看 `examples/` 目录获取更多示例
- 阅读 `README.md` 了解完整功能
- 查看 `config/` 目录了解配置选项
- 运行测试验证功能正常

**🎙️ 开始您的语音识别之旅吧！**