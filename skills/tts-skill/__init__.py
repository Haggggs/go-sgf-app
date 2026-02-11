"""
TTS (Text-to-Speech) 技能实现

支持将文本转换为语音文件并播放
"""

import os
import sys
import time
import logging
from pathlib import Path
from typing import Dict, List, Optional, Union, Any
import tempfile
import subprocess

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TTSSkill:
    """
    TTS (Text-to-Speech) 技能
    
    将文本转换为语音文件并播放
    支持多种声音和语言
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """初始化TTS技能"""
        # 默认配置
        self.default_config = {
            "voice": "default",        # 声音类型
            "language": "zh",         # 语言
            "rate": 1.0,             # 语速
            "volume": 1.0,           # 音量
            "output_format": "mp3",   # 输出格式
            "auto_play": True,        # 自动播放
            "output_dir": "media/voices"  # 输出目录
        }
        
        # 合并配置
        self.config = {**self.default_config, **(config or {})}
        
        # 声音类型列表
        self.available_voices = {
            "default": "默认声音",
            "male": "男声",
            "female": "女声", 
            "child": "童声",
            "elderly": "老年声"
        }
        
        # 语言列表
        self.available_languages = {
            "zh": "中文",
            "en": "英文",
            "ja": "日文",
            "ko": "韩文",
            "fr": "法文",
            "de": "德文",
            "es": "西班牙文"
        }
        
        # 创建输出目录
        self.output_dir = Path(self.config["output_dir"])
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"🎙️ TTS技能初始化成功")
        logger.info(f"📊 可用声音: {len(self.available_voices)} 种")
        logger.info(f"🌐 可用语言: {len(self.available_languages)} 种")
    
    def get_skill_info(self) -> Dict:
        """获取技能信息"""
        return {
            "name": "TTS (Text-to-Speech) Skill",
            "version": "1.0.0",
            "description": "将文本转换为语音文件并播放",
            "author": "Voice Interaction System",
            "created": "2026-02-11",
            "supported_formats": ["mp3", "wav", "ogg"],
            "available_voices": list(self.available_voices.keys()),
            "available_languages": list(self.available_languages.keys()),
            "features": [
                "多声音支持",
                "多语言支持",
                "语速调节",
                "音量控制",
                "自动播放",
                "文件导出"
            ]
        }
    
    def text_to_speech(self, text: str, **kwargs) -> Dict:
        """将文本转换为语音"""
        start_time = time.time()
        
        try:
            # 合并参数
            options = {**self.config, **kwargs}
            
            # 参数验证
            if not text.strip():
                return {
                    "success": False,
                    "error": "文本不能为空"
                }
            
            # 生成文件名
            timestamp = int(time.time())
            filename = f"tts_{timestamp}.{options['output_format']}"
            output_path = self.output_dir / filename
            
            # 转换语音
            result = self._convert_to_speech(text, output_path, options)
            
            processing_time = time.time() - start_time
            
            if result["success"]:
                # 自动播放
                if options.get("auto_play", True):
                    play_result = self._play_audio(output_path)
                    result["played"] = play_result["success"]
                    result["play_error"] = play_result.get("error")
                
                return {
                    "success": True,
                    "text": text,
                    "output_path": str(output_path),
                    "filename": filename,
                    "format": options["output_format"],
                    "voice": options["voice"],
                    "language": options["language"],
                    "rate": options["rate"],
                    "volume": options["volume"],
                    "size": os.path.getsize(output_path),
                    "processing_time": processing_time,
                    "played": result.get("played", False),
                    "timestamp": time.time()
                }
            else:
                return {
                    "success": False,
                    "error": result["error"],
                    "processing_time": processing_time,
                    "timestamp": time.time()
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"TTS转换失败: {str(e)}",
                "processing_time": time.time() - start_time,
                "timestamp": time.time()
            }
    
    def _convert_to_speech(self, text: str, output_path: Path, options: Dict) -> Dict:
        """实际语音转换逻辑"""
        try:
            # 这里使用系统内置的TTS功能
            # 在macOS上可以使用say命令
            
            # 创建临时脚本文件
            script_content = f"""
            say -v {options.get('voice', 'default')} \
                -r {int(options.get('rate', 1.0) * 200)} \
                -o {output_path} \
                "{text}"
            """
            
            # 使用say命令
            process = subprocess.run(
                ["say", "-v", options.get('voice', 'default'), 
                 "-r", str(int(options.get('rate', 1.0) * 200)),
                 "-o", str(output_path),
                 text],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if process.returncode == 0:
                return {
                    "success": True,
                    "output_path": str(output_path),
                    "message": "语音转换成功"
                }
            else:
                return {
                    "success": False,
                    "error": f"语音转换失败: {process.stderr}"
                }
                
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": "语音转换超时"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"语音转换异常: {str(e)}"
            }
    
    def _play_audio(self, audio_path: Path) -> Dict:
        """播放音频文件"""
        try:
            # 使用afplay播放音频
            subprocess.run(
                ["afplay", str(audio_path)],
                capture_output=True,
                timeout=10
            )
            return {
                "success": True,
                "message": "音频播放成功"
            }
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": "音频播放超时"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"音频播放失败: {str(e)}"
            }
    
    def list_voices(self) -> Dict:
        """列出可用声音"""
        return {
            "success": True,
            "voices": self.available_voices,
            "current_voice": self.config["voice"]
        }
    
    def list_languages(self) -> Dict:
        """列出可用语言"""
        return {
            "success": True,
            "languages": self.available_languages,
            "current_language": self.config["language"]
        }
    
    def set_voice(self, voice: str) -> Dict:
        """设置声音"""
        if voice in self.available_voices:
            self.config["voice"] = voice
            return {
                "success": True,
                "message": f"声音已设置为: {self.available_voices[voice]}",
                "voice": voice
            }
        else:
            return {
                "success": False,
                "error": f"不支持的声音: {voice}",
                "available_voices": list(self.available_voices.keys())
            }
    
    def set_language(self, language: str) -> Dict:
        """设置语言"""
        if language in self.available_languages:
            self.config["language"] = language
            return {
                "success": True,
                "message": f"语言已设置为: {self.available_languages[language]}",
                "language": language
            }
        else:
            return {
                "success": False,
                "error": f"不支持的语言: {language}",
                "available_languages": list(self.available_languages.keys())
            }
    
    def adjust_speed(self, rate: float) -> Dict:
        """调节语速"""
        if 0.5 <= rate <= 2.0:
            self.config["rate"] = rate
            return {
                "success": True,
                "message": f"语速已设置为: {rate}x",
                "rate": rate
            }
        else:
            return {
                "success": False,
                "error": "语速必须在0.5-2.0之间"
            }
    
    def adjust_volume(self, volume: float) -> Dict:
        """调节音量"""
        if 0.0 <= volume <= 1.0:
            self.config["volume"] = volume
            return {
                "success": True,
                "message": f"音量已设置为: {volume}",
                "volume": volume
            }
        else:
            return {
                "success": False,
                "error": "音量必须在0.0-1.0之间"
            }
    
    def create_voice_message(self, text: str, filename: Optional[str] = None) -> Dict:
        """创建语音消息"""
        try:
            # 生成文件名
            if filename is None:
                timestamp = int(time.time())
                filename = f"message_{timestamp}.mp3"
            
            # 确保扩展名正确
            if not filename.endswith('.mp3'):
                filename += '.mp3'
            
            output_path = self.output_dir / filename
            
            # 转换语音
            result = self._convert_to_speech(text, output_path, self.config)
            
            if result["success"]:
                return {
                    "success": True,
                    "filename": filename,
                    "output_path": str(output_path),
                    "size": os.path.getsize(output_path),
                    "message": "语音消息创建成功"
                }
            else:
                return result
                
        except Exception as e:
            return {
                "success": False,
                "error": f"创建语音消息失败: {str(e)}"
            }
    
    def get_available_voices_for_macos(self) -> Dict:
        """获取macOS可用声音列表"""
        try:
            result = subprocess.run(
                ["say", "-v", "?"],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                voices = []
                for line in result.stdout.split('\n'):
                    if ':' in line and not line.startswith('Voice'):
                        name, desc = line.split(':', 1)
                        voices.append({
                            "name": name.strip(),
                            "description": desc.strip()
                        })
                
                return {
                    "success": True,
                    "voices": voices,
                    "count": len(voices)
                }
            else:
                return {
                    "success": False,
                    "error": "无法获取声音列表"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"获取声音列表失败: {str(e)}"
            }

# 向后兼容性
class TextToSpeechSkill(TTSSkill):
    """TextToSpeech技能的别名"""
    pass