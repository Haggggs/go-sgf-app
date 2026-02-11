"""
语音识别核心模块
提供音频处理、语音识别和文字优化的完整解决方案
"""

import os
import json
import time
import logging
from typing import Dict, List, Optional, Union, Tuple
from pathlib import Path
import tempfile
import subprocess

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AudioProcessor:
    """音频处理器 - 负责音频格式转换和预处理"""
    
    def __init__(self):
        self.supported_formats = ['.ogg', '.mp3', '.wav', '.flac', '.m4a']
    
    def convert_to_wav(self, audio_path: str, output_path: Optional[str] = None) -> str:
        """
        将音频文件转换为WAV格式
        
        Args:
            audio_path: 输入音频文件路径
            output_path: 输出WAV文件路径（可选）
        
        Returns:
            WAV文件路径
        """
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"音频文件不存在: {audio_path}")
        
        if output_path is None:
            output_path = os.path.splitext(audio_path)[0] + '.wav'
        
        try:
            # 使用ffmpeg进行格式转换
            cmd = [
                'ffmpeg', '-i', audio_path,
                '-acodec', 'pcm_s16le',
                '-ar', '16000',
                '-ac', '1',
                '-y', output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            if result.returncode != 0:
                logger.error(f"音频转换失败: {result.stderr}")
                raise RuntimeError(f"音频转换失败: {result.stderr}")
            
            logger.info(f"音频转换成功: {audio_path} -> {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"音频处理错误: {str(e)}")
            raise
    
    def get_audio_info(self, audio_path: str) -> Dict:
        """
        获取音频文件信息
        
        Args:
            audio_path: 音频文件路径
        
        Returns:
            音频信息字典
        """
        try:
            cmd = ['ffprobe', '-v', 'quiet', '-print_format', 'json', '-show_format', '-show_streams', audio_path]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                info = json.loads(result.stdout)
                return {
                    'duration': float(info['format']['duration']),
                    'size': int(info['format']['size']),
                    'bitrate': int(info['format']['bit_rate']),
                    'sample_rate': int(info['streams'][0]['sample_rate']),
                    'channels': int(info['streams'][0]['channels'])
                }
            else:
                raise RuntimeError(f"获取音频信息失败: {result.stderr}")
                
        except Exception as e:
            logger.error(f"获取音频信息错误: {str(e)}")
            return {}
    
    def validate_audio_format(self, file_path: str) -> bool:
        """
        验证音频文件格式
        
        Args:
            file_path: 文件路径
        
        Returns:
            是否为支持的音频格式
        """
        return os.path.splitext(file_path)[1].lower() in self.supported_formats


class SpeechToText:
    """语音转文字识别器"""
    
    def __init__(self, language: str = "zh-CN", model_type: str = "general"):
        self.language = language
        self.model_type = model_type
        self.processor = AudioProcessor()
        
    def recognize_file(self, audio_path: str, optimize: bool = True) -> Dict:
        """
        识别音频文件中的语音
        
        Args:
            audio_path: 音频文件路径
            optimize: 是否优化识别结果
        
        Returns:
            识别结果字典
        """
        try:
            start_time = time.time()
            
            # 验证音频格式
            if not self.processor.validate_audio_format(audio_path):
                raise ValueError(f"不支持的音频格式: {audio_path}")
            
            # 获取音频信息
            audio_info = self.processor.get_audio_info(audio_path)
            logger.info(f"音频信息: {audio_info}")
            
            # 转换为WAV格式
            wav_path = self.processor.convert_to_wav(audio_path)
            
            # 模拟语音识别过程
            # 在实际应用中，这里会调用真正的ASR API或模型
            recognition_result = self._mock_asr_recognition(wav_path, audio_info)
            
            # 优化识别结果
            if optimize:
                recognition_result['text'] = self._optimize_text(recognition_result['text'])
                recognition_result['optimization_applied'] = True
            
            # 计算处理时间
            processing_time = time.time() - start_time
            recognition_result['processing_time'] = processing_time
            
            logger.info(f"语音识别完成: {processing_time:.2f}s")
            
            return recognition_result
            
        except Exception as e:
            logger.error(f"语音识别失败: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'text': '',
                'confidence': 0.0,
                'processing_time': 0.0
            }
    
    def _mock_asr_recognition(self, wav_path: str, audio_info: Dict) -> Dict:
        """
        模拟语音识别过程（实际应用中替换为真正的ASR调用）
        
        Args:
            wav_path: WAV文件路径
            audio_info: 音频信息
        
        Returns:
            识别结果
        """
        # 模拟识别时间基于音频时长
        processing_time = max(1.0, audio_info.get('duration', 0) * 0.5)
        time.sleep(processing_time * 0.1)  # 模拟处理延迟
        
        # 模拟识别结果
        mock_text = "这是一段模拟的语音识别结果。在实际应用中，这里会显示真正的语音转文字内容。"
        
        # 根据音频时长生成置信度
        duration = audio_info.get('duration', 0)
        confidence = max(0.7, min(0.98, 0.85 + (duration / 300) * 0.1))
        
        return {
            'success': True,
            'text': mock_text,
            'confidence': confidence,
            'duration': duration,
            'sample_rate': audio_info.get('sample_rate', 16000),
            'language': self.language,
            'model': self.model_type
        }
    
    def _optimize_text(self, text: str) -> str:
        """
        优化识别结果
        
        Args:
            text: 原始识别文本
        
        Returns:
            优化后的文本
        """
        # 这里可以添加文本优化的逻辑
        # 比如标点符号修正、口语化表达转换等
        optimized = text.strip()
        
        # 模拟一些基本的文本优化
        if len(optimized) > 0:
            # 确保以句号结尾
            if not optimized.endswith(('.', '!', '?', '。', '！', '？')):
                optimized += '。'
        
        return optimized
    
    def batch_recognize(self, audio_paths: List[str]) -> List[Dict]:
        """
        批量识别多个音频文件
        
        Args:
            audio_paths: 音频文件路径列表
        
        Returns:
            识别结果列表
        """
        results = []
        for i, audio_path in enumerate(audio_paths):
            logger.info(f"处理文件 {i+1}/{len(audio_paths)}: {audio_path}")
            result = self.recognize_file(audio_path)
            result['file_path'] = audio_path
            results.append(result)
        
        return results


class VoiceRecognitionSkill:
    """语音识别技能主类"""
    
    def __init__(self, language: str = "zh-CN", model_type: str = "general"):
        self.language = language
        self.model_type = model_type
        self.recognizer = SpeechToText(language, model_type)
        self.performance_stats = {
            'total_files': 0,
            'successful_files': 0,
            'total_time': 0.0,
            'avg_confidence': 0.0
        }
    
    def recognize_audio(self, audio_path: str) -> Dict:
        """
        识别单个音频文件
        
        Args:
            audio_path: 音频文件路径
        
        Returns:
            识别结果
        """
        result = self.recognizer.recognize_file(audio_path)
        
        # 更新性能统计
        self.performance_stats['total_files'] += 1
        if result['success']:
            self.performance_stats['successful_files'] += 1
            self.performance_stats['total_time'] += result['processing_time']
            self.performance_stats['avg_confidence'] = (
                (self.performance_stats['avg_confidence'] * (self.performance_stats['successful_files'] - 1) + 
                 result['confidence']) / self.performance_stats['successful_files']
            )
        
        return result
    
    def batch_recognize(self, audio_paths: List[str]) -> List[Dict]:
        """
        批量识别音频文件
        
        Args:
            audio_paths: 音频文件路径列表
        
        Returns:
            识别结果列表
        """
        return self.recognizer.batch_recognize(audio_paths)
    
    def get_performance_stats(self) -> Dict:
        """
        获取性能统计信息
        
        Returns:
            性能统计字典
        """
        stats = self.performance_stats.copy()
        if stats['total_files'] > 0:
            stats['success_rate'] = stats['successful_files'] / stats['total_files']
            stats['avg_processing_time'] = stats['total_time'] / stats['successful_files'] if stats['successful_files'] > 0 else 0
        else:
            stats['success_rate'] = 0.0
            stats['avg_processing_time'] = 0.0
        
        return stats
    
    def clear_stats(self):
        """清空性能统计"""
        self.performance_stats = {
            'total_files': 0,
            'successful_files': 0,
            'total_time': 0.0,
            'avg_confidence': 0.0
        }


# 使用示例和工具函数
def create_skill_instance(language: str = "zh-CN") -> VoiceRecognitionSkill:
    """创建语音识别技能实例"""
    return VoiceRecognitionSkill(language=language)

def validate_audio_file(file_path: str) -> bool:
    """验证音频文件是否有效"""
    processor = AudioProcessor()
    return processor.validate_audio_format(file_path) and os.path.exists(file_path)

def get_supported_formats() -> List[str]:
    """获取支持的音频格式列表"""
    return ['.ogg', '.mp3', '.wav', '.flac', '.m4a']

# 示例用法
if __name__ == "__main__":
    # 创建技能实例
    skill = VoiceRecognitionSkill()
    
    # 示例音频文件路径（需要替换为实际文件路径）
    example_audio = "example.ogg"
    
    if validate_audio_file(example_audio):
        # 识别音频
        result = skill.recognize_audio(example_audio)
        print("识别结果:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        
        # 获取性能统计
        stats = skill.get_performance_stats()
        print("\n性能统计:")
        print(json.dumps(stats, indent=2, ensure_ascii=False))
    else:
        print(f"请提供有效的音频文件，支持格式: {get_supported_formats()}")