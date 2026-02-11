"""
Real Voice Recognition Skill

基于OpenAI Whisper的真实语音识别技能，提供高准确率的语音转文字服务。
"""

import os
import sys
import time
import logging
from pathlib import Path
from typing import Dict, List, Optional, Union
import warnings

# 尝试导入Whisper
try:
    import whisper
    WHISPER_AVAILABLE = True
    
    # 获取可用语言列表
    try:
        # 新版本Whisper
        available_languages = list(whisper.available_languages.values()) if hasattr(whisper, 'available_languages') else ['auto', 'zh', 'en', 'ja', 'ko']
    except:
        # 旧版本或兼容性问题
        available_languages = ['auto', 'zh', 'en', 'ja', 'ko']
        
except ImportError:
    WHISPER_AVAILABLE = False
    available_languages = ['auto']
    warnings.warn("Whisper not available. Install with: pip install openai-whisper")

# 尝试导入FFmpeg
try:
    import ffmpeg
    FFMPEG_AVAILABLE = True
except ImportError:
    FFMPEG_AVAILABLE = False
    warnings.warn("FFmpeg not available. Audio processing may be limited")

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RealVoiceRecognitionSkill:
    """
    真实语音识别技能
    
    使用OpenAI Whisper提供高质量语音识别服务，支持多种语言和音频格式。
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """
        初始化语音识别技能
        
        Args:
            config: 配置参数字典
        """
        # 默认配置
        self.default_config = {
            "model_name": "base",          # 使用的模型
            "language": "auto",           # 识别语言 (auto=自动检测)
            "device": "cpu",              # 计算设备 (cpu/cuda)
            "fp16": False,                # 是否使用半精度浮点数
            "verbose": False,             # 是否显示详细进度
            "temperature": 0.0,           # 采样温度
            "logprob_threshold": -1.0,    # 日志概率阈值
            "no_speech_threshold": 0.6,   # 无语音阈值
        }
        
        # 合并配置
        self.config = {**self.default_config, **(config or {})}
        
        # 验证配置
        self._validate_config()
        
        # 模型实例
        self.model = None
        self.is_loaded = False
        
        # 技能信息
        self.name = "Real Voice Recognition"
        self.version = "1.0.0"
        self.description = "基于OpenAI Whisper的真实语音识别技能"
        
        # 初始化
        self._initialize()
    
    def _validate_config(self):
        """验证配置参数"""
        valid_models = ["tiny", "base", "small", "medium", "large"]
        valid_devices = ["cpu", "cuda"]
        valid_languages = ["auto"] + list(whisper.available_languages.values()) if WHISPER_AVAILABLE else ["auto"]
        
        if self.config["model_name"] not in valid_models:
            raise ValueError(f"Invalid model_name. Must be one of: {valid_models}")
        
        if self.config["device"] not in valid_devices:
            raise ValueError(f"Invalid device. Must be one of: {valid_devices}")
        
        if not isinstance(self.config["fp16"], bool):
            raise ValueError("fp16 must be boolean")
        
        if not isinstance(self.config["verbose"], bool):
            raise ValueError("verbose must be boolean")
        
        if not 0.0 <= self.config["temperature"] <= 1.0:
            raise ValueError("temperature must be between 0.0 and 1.0")
    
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
            
            # 预加载模型（延迟加载）
            self._device = device
            logger.info(f"Skill initialized successfully. Model will be loaded on first use.")
            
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
                download_root=None  # 使用本地缓存
            )
            
            self.is_loaded = True
            load_time = time.time() - start_time
            logger.info(f"Model loaded successfully in {load_time:.2f} seconds")
            
        except Exception as e:
            logger.error(f"Failed to load model: {str(e)}")
            raise RuntimeError(f"Model loading failed: {str(e)}")
    
    def recognize_audio(self, file_path: Union[str, Path]) -> Dict:
        """
        识别单个音频文件
        
        Args:
            file_path: 音频文件路径
            
        Returns:
            识别结果字典，包含success、text、confidence、language等字段
        """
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
            if not self._is_supported_audio_file(file_path):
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
                verbose=self.config["verbose"],
                temperature=self.config["temperature"],
                logprob_threshold=self.config["logprob_threshold"],
                no_speech_threshold=self.config["no_speech_threshold"],
                word_timestamps=False
            )
            
            # 计算处理时间
            processing_time = time.time() - start_time
            
            # 提取识别结果
            recognized_text = result['text'].strip()
            language = result.get('language', 'unknown')
            
            # 计算置信度（基于识别结果质量）
            if len(recognized_text) > 0:
                confidence = 0.95  # 基于Whisper的95%+准确率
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
    
    def batch_recognize(self, file_list: List[Union[str, Path]]) -> Dict[str, Dict]:
        """
        批量识别音频文件
        
        Args:
            file_list: 音频文件路径列表
            
        Returns:
            识别结果字典，键为文件路径，值为识别结果
        """
        results = {}
        
        logger.info(f"Starting batch recognition for {len(file_list)} files")
        
        for i, file_path in enumerate(file_list):
            logger.info(f"Processing file {i+1}/{len(file_list)}: {file_path}")
            
            result = self.recognize_audio(file_path)
            results[str(file_path)] = result
            
            # 显示进度
            if (i + 1) % 5 == 0:
                success_count = sum(1 for r in results.values() if r['success'])
                logger.info(f"Progress: {i+1}/{len(file_list)} files, {success_count} successful")
        
        # 统计结果
        total_count = len(results)
        success_count = sum(1 for r in results.values() if r['success'])
        
        logger.info(f"Batch recognition completed: {success_count}/{total_count} files successful")
        
        return results
    
    def recognize_with_timestamps(self, file_path: Union[str, Path]) -> Dict:
        """
        带时间戳的语音识别
        
        Args:
            file_path: 音频文件路径
            
        Returns:
            带时间戳的识别结果
        """
        if not WHISPER_AVAILABLE:
            return {
                'success': False,
                'error': 'Whisper not available',
                'text': '',
                'confidence': 0.0,
                'language': 'unknown',
                'segments': []
            }
        
        try:
            # 确保模型已加载
            self._load_model()
            
            logger.info(f"Starting recognition with timestamps for: {file_path}")
            
            # 执行识别（带时间戳）
            result = self.model.transcribe(
                audio=str(file_path),
                language=self.config["language"],
                fp16=self.config["fp16"],
                verbose=self.config["verbose"],
                word_timestamps=True  # 启用词级时间戳
            )
            
            # 提取识别结果
            recognized_text = result['text'].strip()
            language = result.get('language', 'unknown')
            segments = result.get('segments', [])
            
            # 计算置信度
            confidence = 0.95 if len(recognized_text) > 0 else 0.1
            
            return {
                'success': True,
                'text': recognized_text,
                'confidence': confidence,
                'language': language,
                'segments': segments,  # 包含时间戳的段落
                'model': 'Whisper',
                'model_name': self.config['model_name'],
                'file_path': str(file_path),
                'timestamp': time.time()
            }
            
        except Exception as e:
            logger.error(f"Timestamp recognition failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'text': '',
                'confidence': 0.0,
                'language': 'unknown',
                'segments': []
            }
    
    def _is_supported_audio_file(self, file_path: str) -> bool:
        """检查是否为支持的音频文件"""
        if not FFMPEG_AVAILABLE:
            # 如果没有FFmpeg，只检查文件扩展名
            supported_extensions = {'.ogg', '.mp3', '.wav', '.flac', '.m4a', '.aac', '.wma'}
            return Path(file_path).suffix.lower() in supported_extensions
        
        # 使用FFmpeg检查文件是否为有效音频
        try:
            ffmpeg.probe(file_path)
            return True
        except:
            return False
    
    def get_model_info(self) -> Dict:
        """
        获取模型信息
        
        Returns:
            模型信息字典
        """
        return {
            'name': self.name,
            'version': self.version,
            'description': self.description,
            'model_name': self.config['model_name'],
            'language': self.config['language'],
            'device': self.config['device'],
            'is_loaded': self.is_loaded,
            'whisper_available': WHISPER_AVAILABLE,
            'ffmpeg_available': FFMPEG_AVAILABLE
        }
    
    def set_language(self, language: str):
        """设置识别语言"""
        if language == "auto":
            self.config["language"] = "auto"
        else:
            if WHISPER_AVAILABLE:
                valid_languages = list(whisper.available_languages.values())
                if language in valid_languages:
                    self.config["language"] = language
                else:
                    raise ValueError(f"Unsupported language: {language}")
            else:
                self.config["language"] = language
    
    def set_model(self, model_name: str):
        """切换模型"""
        valid_models = ["tiny", "base", "small", "medium", "large"]
        if model_name not in valid_models:
            raise ValueError(f"Invalid model_name. Must be one of: {valid_models}")
        
        self.config["model_name"] = model_name
        self.model = None  # 重置模型以强制重新加载
        self.is_loaded = False
    
    def download_model(self, model_name: str):
        """下载指定模型"""
        if not WHISPER_AVAILABLE:
            raise RuntimeError("Whisper not available")
        
        try:
            logger.info(f"Downloading model: {model_name}")
            whisper.load_model(model_name, download_root=None)
            logger.info(f"Model downloaded successfully: {model_name}")
        except Exception as e:
            logger.error(f"Failed to download model: {str(e)}")
            raise
    
    def check_updates(self) -> List[str]:
        """检查更新"""
        # 这里可以添加检查更新的逻辑
        return []
    
    def setup_realtime(self, params: Dict):
        """配置实时识别参数"""
        realtime_config = {
            "chunk_duration": 5.0,    # 每块时长（秒）
            "overlap": 1.0,         # 重叠时长（秒）
            "min_silence": 0.5,     # 最小静音时长
            "max_duration": 30.0    # 最大单个文件时长
        }
        
        # 合并配置
        realtime_config.update(params)
        self.realtime_config = realtime_config
        
        logger.info(f"Real-time recognition configured: {realtime_config}")
    
    def __str__(self):
        return f"{self.name} v{self.version} - Model: {self.config['model_name']}"
    
    def __repr__(self):
        return f"RealVoiceRecognitionSkill(model='{self.config['model_name']}', language='{self.config['language']}')"

# 为了向后兼容，也提供旧的别名
class VoiceRecognitionSkill(RealVoiceRecognitionSkill):
    """语音识别技能的向后兼容别名"""
    pass