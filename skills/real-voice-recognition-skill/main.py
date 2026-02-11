"""
Real Voice Recognition Skill - Main Interface

主要接口模块，提供简化的使用方式
"""

from .__init__ import RealVoiceRecognitionSkill
from .audio_processor import AudioProcessor

__version__ = "1.0.0"
__author__ = "OpenClaw AI Assistant"
__description__ = "基于OpenAI Whisper的真实语音识别技能"

# 导出主要类
__all__ = [
    "RealVoiceRecognitionSkill",
    "AudioProcessor"
]

# 简化的工厂函数
def create_voice_recognition_skill(model="tiny", language="auto", device="cpu"):
    """
    创建语音识别技能实例
    
    Args:
        model: 使用的模型 (tiny, base, small, medium, large)
        language: 识别语言 (auto, zh, en, etc.)
        device: 计算设备 (cpu, cuda)
    
    Returns:
        RealVoiceRecognitionSkill 实例
    """
    return RealVoiceRecognitionSkill({
        "model_name": model,
        "language": language,
        "device": device
    })

# 快速使用函数
def recognize_audio_file(file_path, model="tiny", language="auto"):
    """
    快速识别音频文件
    
    Args:
        file_path: 音频文件路径
        model: 使用的模型
        language: 识别语言
    
    Returns:
        识别结果字典
    """
    skill = create_voice_recognition_skill(model, language)
    return skill.recognize_audio(file_path)