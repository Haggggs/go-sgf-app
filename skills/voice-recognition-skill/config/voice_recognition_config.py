"""
语音识别配置管理模块
处理技能的各种配置选项和参数设置
"""

import os
import json
import logging
from typing import Dict, List, Optional, Any, Union
from pathlib import Path
from dataclasses import dataclass, asdict
from enum import Enum

logger = logging.getLogger(__name__)


class AudioFormat(Enum):
    """支持的音频格式"""
    OGG = "ogg"
    MP3 = "mp3"
    WAV = "wav"
    FLAC = "flac"
    M4A = "m4a"
    AAC = "aac"


class RecognitionModel(Enum):
    """识别模型类型"""
    GENERAL = "general"           # 通用模型
    CONVERSATION = "conversation"  # 对话模型
    MEETING = "meeting"           # 会议模型
    CUSTOM = "custom"             # 自定义模型


class OptimizationLevel(Enum):
    """优化级别"""
    BASIC = "basic"          # 基础优化
    STANDARD = "standard"    # 标准优化
    ADVANCED = "advanced"    # 高级优化
    MAX = "max"              # 最高优化


@dataclass
class AudioConfig:
    """音频处理配置"""
    sample_rate: int = 16000
    channels: int = 1
    bit_depth: int = 16
    max_file_size: int = 50 * 1024 * 1024  # 50MB
    max_duration: int = 3600  # 1小时
    supported_formats: List[str] = None
    
    def __post_init__(self):
        if self.supported_formats is None:
            self.supported_formats = [fmt.value for fmt in AudioFormat]
    
    def to_dict(self) -> Dict:
        """转换为字典"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'AudioConfig':
        """从字典创建实例"""
        return cls(**data)


@dataclass
class RecognitionConfig:
    """识别配置"""
    model: str = RecognitionModel.GENERAL.value
    language: str = "zh-CN"
    optimization: str = OptimizationLevel.STANDARD.value
    enable_punctuation: bool = True
    enable_timestamps: bool = False
    enable_confidence: bool = True
    max_words: int = 10000
    batch_size: int = 10
    
    def to_dict(self) -> Dict:
        """转换为字典"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'RecognitionConfig':
        """从字典创建实例"""
        return cls(**data)


@dataclass
class PerformanceConfig:
    """性能配置"""
    max_workers: int = 4
    timeout: int = 300  # 5分钟
    enable_cache: bool = True
    cache_size: int = 1000
    memory_limit: int = 1024 * 1024 * 1024  # 1GB
    
    def to_dict(self) -> Dict:
        """转换为字典"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'PerformanceConfig':
        """从字典创建实例"""
        return cls(**data)


@dataclass
class LoggingConfig:
    """日志配置"""
    level: str = "INFO"
    format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    file_path: Optional[str] = None
    max_file_size: int = 10 * 1024 * 1024  # 10MB
    backup_count: int = 5
    
    def to_dict(self) -> Dict:
        """转换为字典"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'LoggingConfig':
        """从字典创建实例"""
        return cls(**data)


@dataclass
class VoiceRecognitionConfig:
    """语音识别完整配置"""
    audio: AudioConfig = None
    recognition: RecognitionConfig = None
    performance: PerformanceConfig = None
    logging: LoggingConfig = None
    
    def __post_init__(self):
        if self.audio is None:
            self.audio = AudioConfig()
        if self.recognition is None:
            self.recognition = RecognitionConfig()
        if self.performance is None:
            self.performance = PerformanceConfig()
        if self.logging is None:
            self.logging = LoggingConfig()
    
    def to_dict(self) -> Dict:
        """转换为字典"""
        return {
            'audio': self.audio.to_dict(),
            'recognition': self.recognition.to_dict(),
            'performance': self.performance.to_dict(),
            'logging': self.logging.to_dict()
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'VoiceRecognitionConfig':
        """从字典创建实例"""
        return cls(
            audio=AudioConfig.from_dict(data.get('audio', {})),
            recognition=RecognitionConfig.from_dict(data.get('recognition', {})),
            performance=PerformanceConfig.from_dict(data.get('performance', {})),
            logging=LoggingConfig.from_dict(data.get('logging', {}))
        )
    
    def validate(self) -> List[str]:
        """验证配置有效性"""
        errors = []
        
        # 验证音频配置
        if self.audio.sample_rate < 8000 or self.audio.sample_rate > 48000:
            errors.append("采样率应在8000-48000之间")
        
        if self.audio.channels not in [1, 2]:
            errors.append("声道数应为1或2")
        
        if self.audio.max_file_size < 1024 * 1024:  # 1MB
            errors.append("最大文件大小应至少为1MB")
        
        # 验证识别配置
        if self.recognition.model not in [m.value for m in RecognitionModel]:
            errors.append(f"不支持的模型类型: {self.recognition.model}")
        
        if self.recognition.language not in self.get_supported_languages():
            errors.append(f"不支持的语言: {self.recognition.language}")
        
        if self.recognition.optimization not in [o.value for o in OptimizationLevel]:
            errors.append(f"不支持的优化级别: {self.recognition.optimization}")
        
        # 验证性能配置
        if self.performance.max_workers < 1 or self.performance.max_workers > 16:
            errors.append("最大工作线程数应在1-16之间")
        
        if self.performance.timeout < 30 or self.performance.timeout > 3600:
            errors.append("超时时间应在30-3600秒之间")
        
        return errors
    
    @staticmethod
    def get_supported_languages() -> Dict[str, str]:
        """获取支持的语言"""
        return {
            'zh-CN': '中文（简体）',
            'zh-TW': '中文（繁体）', 
            'en-US': '英语（美国）',
            'en-GB': '英语（英国）',
            'ja-JP': '日语',
            'ko-KR': '韩语',
            'es-ES': '西班牙语',
            'fr-FR': '法语',
            'de-DE': '德语'
        }
    
    @staticmethod
    def get_supported_models() -> Dict[str, str]:
        """获取支持的模型"""
        return {
            RecognitionModel.GENERAL.value: '通用模型',
            RecognitionModel.CONVERSATION.value: '对话模型',
            RecognitionModel.MEETING.value: '会议模型',
            RecognitionModel.CUSTOM.value: '自定义模型'
        }


class ConfigManager:
    """配置管理器"""
    
    def __init__(self, config_dir: Optional[str] = None):
        self.config_dir = config_dir or os.path.join(os.getcwd(), 'config')
        self.config_file = os.path.join(self.config_dir, 'voice_recognition_config.json')
        self.config = VoiceRecognitionConfig()
        self._ensure_config_dir()
    
    def _ensure_config_dir(self):
        """确保配置目录存在"""
        os.makedirs(self.config_dir, exist_ok=True)
    
    def load_config(self, config_path: Optional[str] = None) -> VoiceRecognitionConfig:
        """
        加载配置
        
        Args:
            config_path: 配置文件路径（可选）
        
        Returns:
            配置对象
        """
        try:
            path = config_path or self.config_file
            
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                self.config = VoiceRecognitionConfig.from_dict(data)
                
                # 验证配置
                errors = self.config.validate()
                if errors:
                    logger.warning(f"配置验证发现问题: {errors}")
                
                logger.info(f"配置加载成功: {path}")
            else:
                logger.info(f"配置文件不存在，使用默认配置: {path}")
                self.save_config()
                
        except Exception as e:
            logger.error(f"加载配置失败: {str(e)}")
            self.config = VoiceRecognitionConfig()  # 使用默认配置
        
        return self.config
    
    def save_config(self, config_path: Optional[str] = None):
        """
        保存配置
        
        Args:
            config_path: 配置文件路径（可选）
        """
        try:
            path = config_path or self.config_file
            
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(self.config.to_dict(), f, indent=2, ensure_ascii=False)
            
            logger.info(f"配置保存成功: {path}")
            
        except Exception as e:
            logger.error(f"保存配置失败: {str(e)}")
    
    def get_config(self) -> VoiceRecognitionConfig:
        """获取当前配置"""
        return self.config
    
    def update_config(self, **kwargs):
        """
        更新配置
        
        Args:
            **kwargs: 配置参数
        """
        try:
            # 深度更新配置
            for key, value in kwargs.items():
                if hasattr(self.config, key):
                    if key == 'audio' and isinstance(value, dict):
                        setattr(self.config, key, AudioConfig.from_dict(value))
                    elif key == 'recognition' and isinstance(value, dict):
                        setattr(self.config, key, RecognitionConfig.from_dict(value))
                    elif key == 'performance' and isinstance(value, dict):
                        setattr(self.config, key, PerformanceConfig.from_dict(value))
                    elif key == 'logging' and isinstance(value, dict):
                        setattr(self.config, key, LoggingConfig.from_dict(value))
                    else:
                        setattr(self.config, key, value)
            
            # 验证配置
            errors = self.config.validate()
            if errors:
                raise ValueError(f"配置验证失败: {errors}")
            
            self.save_config()
            logger.info("配置更新成功")
            
        except Exception as e:
            logger.error(f"更新配置失败: {str(e)}")
            raise
    
    def reset_config(self):
        """重置为默认配置"""
        self.config = VoiceRecognitionConfig()
        self.save_config()
        logger.info("配置已重置为默认值")
    
    def export_config(self, export_path: str):
        """
        导出配置到文件
        
        Args:
            export_path: 导出文件路径
        """
        try:
            with open(export_path, 'w', encoding='utf-8') as f:
                json.dump(self.config.to_dict(), f, indent=2, ensure_ascii=False)
            
            logger.info(f"配置导出成功: {export_path}")
            
        except Exception as e:
            logger.error(f"导出配置失败: {str(e)}")
            raise
    
    def import_config(self, import_path: str):
        """
        从文件导入配置
        
        Args:
            import_path: 导入文件路径
        """
        try:
            with open(import_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.config = VoiceRecognitionConfig.from_dict(data)
            
            # 验证配置
            errors = self.config.validate()
            if errors:
                raise ValueError(f"导入的配置验证失败: {errors}")
            
            self.save_config()
            logger.info(f"配置导入成功: {import_path}")
            
        except Exception as e:
            logger.error(f"导入配置失败: {str(e)}")
            raise
    
    def get_config_summary(self) -> Dict:
        """获取配置摘要"""
        return {
            'config_file': self.config_file,
            'audio_config': self.config.audio.to_dict(),
            'recognition_config': self.config.recognition.to_dict(),
            'performance_config': self.config.performance.to_dict(),
            'logging_config': self.config.logging.to_dict(),
            'supported_languages': VoiceRecognitionConfig.get_supported_languages(),
            'supported_models': VoiceRecognitionConfig.get_supported_models()
        }


# 工具函数
def create_default_config() -> VoiceRecognitionConfig:
    """创建默认配置"""
    return VoiceRecognitionConfig()

def create_config_manager(config_dir: Optional[str] = None) -> ConfigManager:
    """创建配置管理器"""
    return ConfigManager(config_dir)

# 使用示例
if __name__ == "__main__":
    # 创建配置管理器
    manager = ConfigManager()
    
    # 加载配置
    config = manager.load_config()
    
    # 打印配置摘要
    summary = manager.get_config_summary()
    print("配置摘要:")
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    
    # 更新配置
    manager.update_config(
        recognition__language="en-US",
        recognition__model=RecognitionModel.CONVERSATION.value,
        performance__max_workers=8
    )
    
    # 导出配置
    manager.export_config("exported_config.json")
    print("配置已导出到 exported_config.json")