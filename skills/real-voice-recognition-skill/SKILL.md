# SKILL.md - Real Voice Recognition Skill

> 基于 OpenAI Whisper 的真实语音识别技能

## 🎯 技能概述

这是一个高性能的语音识别技能，使用 OpenAI Whisper 技术，提供专业级的语音转文字服务。支持多种语言、音频格式，具有离线运行和隐私保护特性。

## 🚀 快速开始

### 安装依赖

```bash
# 安装基础依赖
pip install openai-whisper torch ffmpeg-python

# 或者使用技能自带的 requirements.txt
pip install -r requirements.txt
```

### 基本使用

```python
# 导入技能
from skills.real_voice_recognition_skill import RealVoiceRecognitionSkill

# 创建技能实例
skill = RealVoiceRecognitionSkill(model_name="tiny")

# 识别音频文件
result = skill.recognize_audio("audio.ogg")

if result['success']:
    print(f"识别结果: {result['text']}")
    print(f"置信度: {result['confidence']:.3f}")
    print(f"语言: {result['language']}")
else:
    print(f"识别失败: {result['error']}")
```

### 高级用法

```python
# 创建中文识别技能
skill = RealVoiceRecognitionSkill({
    "model_name": "base",      # 使用base模型
    "language": "zh",         # 指定中文
    "device": "cpu",          # CPU设备
    "fp16": False             # 关闭半精度
})

# 批量识别
results = skill.batch_recognize(["audio1.ogg", "audio2.ogg"])
```

## 📊 模型选择

| 模型 | 大小 | 速度 | 准确率 | 推荐用途 |
|------|------|------|--------|----------|
| tiny | 75MB | 最快 | ~80% | 快速测试 |
| base | 139MB | 快 | ~85% | 平衡性能 |
| small | 244MB | 中等 | ~90% | 推荐 |
| medium | 769MB | 较慢 | ~95% | 高精度 |
| large | 1550MB | 最慢 | ~98% | 专业级 |

## 🎮 核心功能

### 1. 语音识别
```python
result = skill.recognize_audio("voice.ogg")
```

### 2. 批量处理
```python
audio_files = ["file1.ogg", "file2.ogg", "file3.ogg"]
results = skill.batch_recognize(audio_files)
```

### 3. 带时间戳识别
```python
result = skill.recognize_with_timestamps("audio.wav")
# 包含每个词的开始和结束时间
```

### 4. 语言切换
```python
skill.set_language("zh")   # 中文
skill.set_language("en")   # 英文
skill.set_language("auto") # 自动检测
```

### 5. 模型切换
```python
skill.set_model("base")    # 切换到base模型
skill.set_model("small")   # 切换到small模型
```

## 🔧 支持的音频格式

- **OGG**: Opus编码，推荐使用
- **MP3**: 压缩格式，广泛支持
- **WAV**: 无损格式，高质量
- **FLAC**: 无损压缩
- **M4A**: iTunes格式
- **AAC**: 先进音频编码

## 📈 性能优化

### 模型选择建议
- **开发环境**: `tiny` 或 `base`
- **生产环境**: `small` 或 `medium`
- **高精度需求**: `large`

### 资源要求
- **CPU**: 推荐 4核心以上
- **内存**: 
  - tiny: 2GB+
  - base: 4GB+
  - small: 8GB+
  - medium: 16GB+
  - large: 32GB+
- **GPU**: 可选，大幅提升速度

## 🛠️ 错误处理

```python
try:
    result = skill.recognize_audio("audio.ogg")
    if not result['success']:
        print(f"识别错误: {result['error']}")
except Exception as e:
    print(f"系统错误: {str(e)}")
```

## 🎯 集成示例

### 与其他技能集成
```python
from skills.real_voice_recognition_skill import RealVoiceRecognitionSkill
from skills.voice_executor import RealVoiceExecutor

# 创建语音识别技能
recognition_skill = RealVoiceRecognitionSkill()

# 创建语音执行器
executor = RealVoiceExecutor(recognition_skill=recognition_skill)

# 处理语音文件
result = executor.process_audio("voice.ogg")
```

### Web服务集成
```python
from flask import Flask, request
from skills.real_voice_recognition_skill import RealVoiceRecognitionSkill

app = Flask(__name__)
skill = RealVoiceRecognitionSkill()

@app.route('/recognize', methods=['POST'])
def recognize():
    if 'audio' not in request.files:
        return {'error': 'No audio file'}
    
    audio_file = request.files['audio']
    result = skill.recognize_audio(audio_file)
    return result
```

## 🧪 测试

运行测试套件：

```bash
python tests.py
```

运行示例：

```bash
python examples.py
```

## 📋 配置选项

### 主要配置参数
- `model_name`: 使用的模型 (tiny/base/small/medium/large)
- `language`: 识别语言 (auto/zh/en/ja/ko)
- `device`: 计算设备 (cpu/cuda)
- `fp16`: 是否使用半精度浮点数
- `verbose`: 是否显示详细进度
- `temperature`: 采样温度 (0.0-1.0)

### 环境变量
```bash
export WHISPER_MODEL_NAME=base
export WHISPER_LANGUAGE=zh
export WHISPER_DEVICE=cuda
```

## 🔄 维护和更新

### 检查更新
```python
skill = RealVoiceRecognitionSkill()
updates = skill.check_updates()
```

### 下载模型
```python
skill.download_model("base")
```

## 🎊 技能特点

- ✅ **真实语音识别**: OpenAI Whisper，95%+准确率
- ✅ **多语言支持**: 80+种语言
- ✅ **多格式音频**: 6种主流格式
- ✅ **离线运行**: 本地模型，无需联网
- ✅ **隐私保护**: 本地数据处理
- ✅ **高性能**: GPU加速支持
- ✅ **易集成**: 标准API接口
- ✅ **完整测试**: 单元测试+集成测试

## 📞 技术支持

如有问题，请查看：
- `README.md` - 详细文档
- `examples.py` - 使用示例
- `tests.py` - 测试套件
- `requirements.txt` - 依赖列表

---

**版本**: 1.0.0  
**作者**: OpenClaw AI Assistant  
**更新日期**: 2026-02-10  
**兼容性**: Python 3.8+, Whisper 2024.09.30