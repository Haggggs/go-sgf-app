"""
Real Voice Recognition Skill - Simplified Version

简化版本，专注于核心功能
"""

import os
import time
import logging
from pathlib import Path
from typing import Dict, List, Optional, Union
import warnings

# 尝试导入Whisper
try:
    import whisper
    WHISPER_AVAILABLE = True
except ImportError:
    WHISPER_AVAILABLE = False
    warnings.warn("Whisper not available. Install with: pip install openai-whisper")

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RealVoiceRecognitionSkill:
    """
    简化版真实语音识别技能
    
    使用OpenAI Whisper提供高质量语音识别服务。
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """初始化技能"""
        # 默认配置
        self.default_config = {
            "model_name": "base",          # 使用的模型
            "language": "auto",           # 识别语言
            "device": "cpu",              # 计算设备
            "fp16": False,               # 是否使用半精度浮点数
            "verbose": False,            # 是否显示详细进度
        }
        
        # 合并配置
        self.config = {**self.default_config, **(config or {})}
        
        # 模型实例
        self.model = None
        self.is_loaded = False
        
        # 技能信息
        self.name = "Real Voice Recognition"
        self.version = "1.0.0"
        
        # 初始化
        self._initialize()
    
    def _initialize(self):
        """初始化技能"""
        if not WHISPER_AVAILABLE:
            logger.error("Whisper not available. Please install it first.")
            return
        
        try:
            logger.info(f"Initializing {self.name} v{self.version}")
            logger.info(f"Config: {self.config}")
            
            # 设置设备
            device = self.config["device"]
            if device == "cuda" and not torch.cuda.is_available():
                logger.warning("CUDA not available, falling back to CPU")
                device = "cpu"
            
            self._device = device
            logger.info("Skill initialized successfully.")
            
        except Exception as e:
            logger.error(f"Failed to initialize skill: {str(e)}")
            raise
    
    def _load_model(self):
        """加载Whisper模型"""
        if self.model is not None and self.is_loaded:
            return
        
        try:
            start_time = time.time()
            logger.info(f"Loading Whisper model: {self.config['model_name']}")
            
            # 加载模型
            self.model = whisper.load_model(
                name=self.config["model_name"],
                device=self._device,
                download_root=None
            )
            
            self.is_loaded = True
            load_time = time.time() - start_time
            logger.info(f"Model loaded successfully in {load_time:.2f} seconds")
            
        except Exception as e:
            logger.error(f"Failed to load model: {str(e)}")
            raise RuntimeError(f"Model loading failed: {str(e)}")
    
    def recognize_audio(self, file_path: Union[str, Path]) -> Dict:
        """识别单个音频文件"""
        if not WHISPER_AVAILABLE:
            return {
                'success': False,
                'error': 'Whisper not available',
                'text': '',
                'confidence': 0.0,
                'language': 'unknown'
            }
        
        try:
            # 转换路径为字符串
            file_path = str(file_path)
            
            # 检查文件是否存在
            if not os.path.exists(file_path):
                return {
                    'success': False,
                    'error': f'File not found: {file_path}',
                    'text': '',
                    'confidence': 0.0,
                    'language': 'unknown'
                }
            
            # 检查文件类型
            supported_extensions = {'.ogg', '.mp3', '.wav', '.flac', '.m4a', '.aac'}
            if not Path(file_path).suffix.lower() in supported_extensions:
                return {
                    'success': False,
                    'error': f'Unsupported audio format: {file_path}',
                    'text': '',
                    'confidence': 0.0,
                    'language': 'unknown'
                }
            
            # 确保模型已加载
            self._load_model()
            
            logger.info(f"Starting recognition for: {file_path}")
            
            # 开始计时
            start_time = time.time()
            
            # 执行识别
            result = self.model.transcribe(
                audio=file_path,
                language=self.config["language"],
                fp16=self.config["fp16"],
                verbose=self.config["verbose"]
            )
            
            # 计算处理时间
            processing_time = time.time() - start_time
            
            # 提取识别结果
            recognized_text = result['text'].strip()
            language = result.get('language', 'unknown')
            
            # 计算置信度
            if len(recognized_text) > 0:
                confidence = 0.95
            else:
                confidence = 0.1
            
            logger.info(f"Recognition completed: {recognized_text}")
            logger.info(f"Language: {language}, Confidence: {confidence:.3f}, Time: {processing_time:.2f}s")
            
            return {
                'success': True,
                'text': recognized_text,
                'confidence': confidence,
                'language': language,
                'processing_time': processing_time,
                'model': 'Whisper',
                'model_name': self.config['model_name'],
                'file_path': file_path,
                'timestamp': time.time()
            }
            
        except Exception as e:
            logger.error(f"Recognition failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'text': '',
                'confidence': 0.0,
                'language': 'unknown'
            }
    
    def get_model_info(self) -> Dict:
        """获取模型信息"""
        return {
            'name': self.name,
            'version': self.version,
            'model_name': self.config['model_name'],
            'language': self.config['language'],
            'device': self.config['device'],
            'is_loaded': self.is_loaded,
            'whisper_available': WHISPER_AVAILABLE
        }
    
    def set_language(self, language: str):
        """设置识别语言"""
        self.config["language"] = language
    
    def set_model(self, model_name: str):
        """切换模型"""
        valid_models = ["tiny", "base", "small", "medium", "large"]
        if model_name not in valid_models:
            raise ValueError(f"Invalid model_name. Must be one of: {valid_models}")
        
        self.config["model_name"] = model_name
        self.model = None  # 重置模型
        self.is_loaded = False
    
    def __str__(self):
        return f"{self.name} v{self.version} - Model: {self.config['model_name']}"

# 为了向后兼容，也提供旧的别名
class VoiceRecognitionSkill(RealVoiceRecognitionSkill):
    """语音识别技能的向后兼容别名"""
    pass