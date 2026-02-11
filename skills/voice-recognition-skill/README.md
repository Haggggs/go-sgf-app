# 语音识别技能 (Voice Recognition Skill)

> 高精度语音识别与音频处理技能，支持多种音频格式，提供完整的语音转文字解决方案

## 🎯 功能特性

### 🎵 音频处理
- **多格式支持**: OGG、MP3、WAV、FLAC、M4A、AAC
- **格式转换**: 自动转换音频为标准WAV格式
- **音频优化**: 标准化、降噪、音量调节
- **音频分段**: 长音频自动分段处理
- **信息提取**: 获取音频时长、采样率、编码等详细信息

### 🗣️ 语音识别
- **高精度识别**: 支持多种语言的语音转文字
- **批量处理**: 并行处理多个音频文件
- **实时反馈**: 处理进度和结果实时显示
- **智能优化**: 自动修正标点符号和文本优化
- **置信度评估**: 提供识别结果的置信度评分

### 📝 结果处理
- **文本优化**: 自动清理和优化识别文本
- **时间戳支持**: 可选的词级时间戳标记
- **格式导出**: 支持多种输出格式
- **质量监控**: 识别准确率和性能统计

### 🔧 系统集成
- **模块化设计**: 易于集成到现有系统
- **配置管理**: 灵活的配置选项
- **性能监控**: 实时性能统计和监控
- **错误处理**: 完善的错误处理和恢复机制

## 🚀 快速开始

### 基本使用
```python
from voice_recognition import VoiceRecognitionSkill

# 创建技能实例
skill = VoiceRecognitionSkill()

# 识别音频文件
result = skill.recognize_audio("audio.ogg")
print(f"识别结果: {result['text']}")
print(f"置信度: {result['confidence']:.2f}")
```

### 批量处理
```python
# 批量识别多个文件
audio_files = ["audio1.ogg", "audio2.mp3", "audio3.wav"]
results = skill.batch_recognize(audio_files)

for i, result in enumerate(results):
    print(f"文件 {i+1}: {result['text'][:50]}...")
```

### 配置选项
```python
# 自定义配置
skill = VoiceRecognitionSkill(
    language="zh-CN",
    model_type="conversation"
)

# 获取性能统计
stats = skill.get_performance_stats()
print(f"成功率: {stats['success_rate']:.2%}")
print(f"平均处理时间: {stats['avg_processing_time']:.2f}s")
```

## 📁 项目结构

```
voice-recognition-skill/
├── SKILL.md                    # 技能文档
├── voice_recognition.py        # 主技能模块
├── audio_processor.py          # 音频处理模块
├── speech_to_text.py           # 语音转文字模块
├── config/
│   └── voice_recognition_config.py  # 配置管理模块
├── examples/                   # 使用示例
│   ├── basic_usage.py         # 基本使用示例
│   └── test_voice_recognition.py  # 测试脚本
├── tests/                     # 测试文件（可选）
└── README.md                  # 项目说明
```

## ⚙️ 配置选项

### 音频配置
```python
audio_config = {
    "sample_rate": 16000,      # 采样率
    "channels": 1,             # 声道数
    "bit_depth": 16,           # 位深度
    "max_file_size": 52428800, # 最大文件大小（50MB）
    "max_duration": 3600,      # 最大时长（1小时）
    "supported_formats": ["ogg", "mp3", "wav", "flac", "m4a"]
}
```

### 识别配置
```python
recognition_config = {
    "model": "general",        # 模型类型
    "language": "zh-CN",       # 语言设置
    "optimization": "standard", # 优化级别
    "enable_punctuation": True, # 启用标点符号
    "enable_timestamps": False, # 启用时间戳
    "max_words": 10000         # 最大词数
}
```

## 🌍 支持的语言

| 语言代码 | 语言名称 | 支持状态 |
|---------|---------|---------|
| zh-CN   | 中文（简体） | ✅ 完全支持 |
| zh-TW   | 中文（繁体） | ✅ 完全支持 |
| en-US   | 英语（美国） | ✅ 完全支持 |
| en-GB   | 英语（英国） | ✅ 完全支持 |
| ja-JP   | 日语 | ✅ 完全支持 |
| ko-KR   | 韩语 | ✅ 完全支持 |
| es-ES   | 西班牙语 | ✅ 完全支持 |
| fr-FR   | 法语 | ✅ 完全支持 |
| de-DE   | 德语 | ✅ 完全支持 |

## 🏗️ 模型类型

| 模型类型 | 适用场景 | 特点 |
|---------|---------|------|
| general | 通用场景 | 平衡的准确度和速度 |
| conversation | 对话场景 | 优化口语化表达 |
| meeting | 会议场景 | 处理多人对话 |
| custom | 自定义场景 | 可根据需求定制 |

## 📊 性能监控

### 实时统计
```python
# 获取性能统计
stats = skill.get_performance_stats()

print(f"总请求数: {stats['total_files']}")
print(f"成功数: {stats['successful_files']}")
print(f"成功率: {stats['success_rate']:.2%}")
print(f"平均处理时间: {stats['avg_processing_time']:.2f}s")
print(f"平均置信度: {stats['avg_confidence']:.3f}")
```

### 性能优化
- **多线程处理**: 支持并行处理多个文件
- **内存管理**: 智能内存使用优化
- **缓存机制**: 可选的结果缓存
- **批量处理**: 减少单文件处理开销

## 🔧 技术架构

### 核心模块
1. **VoiceRecognitionSkill**: 主要技能接口
2. **AudioProcessor**: 音频处理和格式转换
3. **SpeechToTextManager**: 语音转文字管理
4. **ConfigManager**: 配置和参数管理

### 处理流程
```
音频文件 → 格式验证 → 音频预处理 → 语音识别 → 结果优化 → 输出
```

### 错误处理
- 文件格式验证
- 音频质量检查
- 网络异常处理
- 系统资源监控
- 优雅的降级处理

## 🎯 使用场景

### 个人应用
- **会议记录**: 自动转录会议内容
- **语音备忘**: 将语音转换为文字记录
- **学习助手**: 音频课程转文字笔记

### 企业应用
- **客服系统**: 自动转录客户通话
- **会议系统**: 实时会议记录
- **培训系统**: 音频培训内容转换

### 开发集成
- **API服务**: 提供语音识别API
- **插件扩展**: 可扩展的插件系统
- **批量处理**: 大规模音频处理

## 🚀 部署指南

### 环境要求
- Python 3.8+
- FFmpeg（用于音频处理）
- 可选的GPU支持（加速识别）

### 安装依赖
```bash
# 基础依赖
pip install -r requirements.txt

# 音频处理依赖
brew install ffmpeg  # macOS
# 或使用包管理器安装FFmpeg
```

### 快速部署
```bash
# 1. 克隆或下载技能
git clone <repository>
cd voice-recognition-skill

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置设置
python examples/basic_usage.py

# 4. 运行测试
python examples/test_voice_recognition.py
```

## 📈 扩展开发

### 添加新的语音引擎
```python
from speech_to_text import SpeechToTextEngine

class CustomEngine(SpeechToTextEngine):
    def recognize_audio(self, audio_path, **kwargs):
        # 实现自定义识别逻辑
        pass

# 注册引擎
manager = SpeechToTextManager()
manager.register_engine("custom", CustomEngine())
```

### 自定义音频处理
```python
from audio_processor import AudioProcessor

class CustomProcessor(AudioProcessor):
    def custom_processing(self, audio_path):
        # 实现自定义处理逻辑
        pass
```

## 🎊 更新日志

### v1.0.0 (2026-02-10)
- ✅ 初始版本发布
- ✅ 基础语音识别功能
- ✅ 多格式音频支持
- ✅ 批量处理能力
- ✅ 配置管理系统
- ✅ 性能监控统计
- ✅ 完整的测试套件

## 🤝 贡献指南

### 开发环境设置
1. Fork 项目
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

### 代码规范
- 遵循 PEP 8 规范
- 添加适当的注释
- 编写测试用例
- 更新文档

## 📞 支持与反馈

- 📧 **问题反馈**: 提交 Issue
- 💬 **功能建议**: 在 Issues 中讨论
- 📚 **文档**: 查看详细文档
- 🧪 **测试**: 运行测试套件

## 📄 许可证

本项目采用 MIT 许可证。详见 LICENSE 文件。

---

**🎙️ 让语音识别为您的应用赋能！**