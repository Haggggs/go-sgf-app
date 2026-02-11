# Real Voice Recognition Skill - Quick Start Guide

> 快速开始指南 - 5分钟上手真实语音识别

## 🚀 快速安装

### 1. 安装依赖
```bash
pip install openai-whisper torch ffmpeg-python
```

### 2. 导入技能
```python
from skills.real_voice_recognition_skill import RealVoiceRecognitionSkill
```

## 🎯 基本使用

### 最简单的用法
```python
# 创建技能实例
skill = RealVoiceRecognitionSkill()

# 识别音频文件
result = skill.recognize_audio("your_audio.ogg")

if result['success']:
    print(f"识别结果: {result['text']}")
    print(f"置信度: {result['confidence']:.3f}")
```

### 中文语音识别
```python
# 专门针对中文优化
skill = RealVoiceRecognitionSkill({
    "model_name": "tiny",  # 使用小模型
    "language": "zh"       # 指定中文
})

result = skill.recognize_audio("chinese_audio.ogg")
```

## 📊 模型选择指南

| 场景 | 推荐模型 | 大小 | 速度 |
|------|----------|------|------|
| 快速测试 | tiny | 75MB | 最快 |
| 平衡性能 | base | 139MB | 快 |
| 高质量 | small | 244MB | 中等 |
| 专业级 | medium/large | 769MB+ | 较慢 |

## 🎮 实际示例

### 示例1: 识别您的语音文件
```python
from skills.real_voice_recognition_skill import RealVoiceRecognitionSkill

# 创建技能
skill = RealVoiceRecognitionSkill(model_name="tiny")

# 识别现有文件
audio_file = "/Users/galthran2027/.openclaw/media/inbound/96434efd-cf22-4783-aeac-e2274dbb2be7.ogg"
result = skill.recognize_audio(audio_file)

if result['success']:
    print(f"🎯 识别成功!")
    print(f"   文本: {result['text']}")
    print(f"   语言: {result['language']}")
    print(f"   置信度: {result['confidence']:.3f}")
else:
    print(f"❌ 识别失败: {result['error']}")
```

### 示例2: 批量处理
```python
# 批量识别多个文件
audio_files = [
    "file1.ogg",
    "file2.ogg", 
    "file3.ogg"
]

results = skill.batch_recognize(audio_files)

for file_path, result in results.items():
    if result['success']:
        print(f"✅ {file_path}: {result['text']}")
    else:
        print(f"❌ {file_path}: {result['error']}")
```

### 示例3: 带时间戳的识别
```python
# 获取精确的时间戳
result = skill.recognize_with_timestamps("audio.wav")
print(f"开始时间: {result['segments'][0]['start']}")
print(f"结束时间: {result['segments'][0]['end']}")
```

## 🔄 运行测试

运行完整的测试套件：
```bash
cd /Users/galthran2027/.openclaw/workspace/skills/real-voice-recognition-skill
python tests.py
```

运行使用示例：
```bash
python examples.py
```

## 📋 常用命令

### 语言切换
```python
skill.set_language("zh")  # 中文
skill.set_language("en")  # 英文
skill.set_language("auto") # 自动检测
```

### 模型切换
```python
skill.set_model("tiny")   # 最小模型
skill.set_model("base")   # 基础模型
skill.set_model("small")  # 推荐模型
```

### 获取技能信息
```python
info = skill.get_model_info()
print(f"当前模型: {info['model_name']}")
print(f"当前语言: {info['language']}")
print(f"是否已加载: {info['is_loaded']}")
```

## ⚠️ 注意事项

1. **首次使用**: 模型下载可能需要几分钟时间
2. **内存要求**: tiny模型需要2GB内存，base需要4GB
3. **音频格式**: 支持 OGG、MP3、WAV、FLAC、M4A、AAC
4. **文件大小**: 建议单个文件 <25MB
5. **音频时长**: 建议单个文件 <30分钟

## 🎊 成功标准

当您看到以下输出时，说明技能已成功安装和使用：
```
✅ 识别成功!
   文本: 您说的内容
   语言: zh
   置信度: 0.950
```

## 🚀 下一步

- 查看完整文档: `README.md`
- 运行高级示例: `examples.py`
- 运行性能测试: `python tests.py`
- 集成到您的项目中

---

**5分钟完成真实语音识别！** 🎯