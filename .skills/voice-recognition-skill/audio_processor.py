"""
音频处理器模块
专注于音频文件的格式转换、预处理和分析
"""

import os
import json
import subprocess
import tempfile
import logging
from typing import Dict, List, Optional, Tuple, Union
from pathlib import Path

logger = logging.getLogger(__name__)

class AudioProcessor:
    """音频处理器 - 负责音频格式转换和预处理"""
    
    def __init__(self):
        self.supported_formats = ['.ogg', '.mp3', '.wav', '.flac', '.m4a', '.aac']
        self.ffmpeg_available = self._check_ffmpeg()
        if not self.ffmpeg_available:
            logger.warning("FFmpeg not found. Some audio processing features may not work.")
    
    def _check_ffmpeg(self) -> bool:
        """检查FFmpeg是否可用"""
        try:
            result = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True)
            return result.returncode == 0
        except (subprocess.SubprocessError, FileNotFoundError):
            return False
    
    def convert_to_wav(self, audio_path: str, output_path: Optional[str] = None, 
                      sample_rate: int = 16000, channels: int = 1) -> str:
        """
        将音频文件转换为WAV格式
        
        Args:
            audio_path: 输入音频文件路径
            output_path: 输出WAV文件路径（可选）
            sample_rate: 目标采样率
            channels: 目标声道数
        
        Returns:
            WAV文件路径
        """
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"音频文件不存在: {audio_path}")
        
        if output_path is None:
            output_path = os.path.splitext(audio_path)[0] + '_converted.wav'
        
        try:
            # 使用ffmpeg进行格式转换
            cmd = [
                'ffmpeg', '-i', audio_path,
                '-acodec', 'pcm_s16le',
                '-ar', str(sample_rate),
                '-ac', str(channels),
                '-y', output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            if result.returncode != 0:
                logger.error(f"音频转换失败: {result.stderr}")
                raise RuntimeError(f"音频转换失败: {result.stderr}")
            
            logger.info(f"音频转换成功: {audio_path} -> {output_path}")
            return output_path
            
        except subprocess.TimeoutExpired:
            logger.error("音频转换超时")
            raise RuntimeError("音频转换超时")
        except Exception as e:
            logger.error(f"音频处理错误: {str(e)}")
            raise
    
    def normalize_audio(self, audio_path: str, output_path: Optional[str] = None) -> str:
        """
        音频标准化处理
        
        Args:
            audio_path: 输入音频文件路径
            output_path: 输出文件路径（可选）
        
        Returns:
            处理后的音频文件路径
        """
        if output_path is None:
            output_path = os.path.splitext(audio_path)[0] + '_normalized.wav'
        
        try:
            # 音频标准化
            cmd = [
                'ffmpeg', '-i', audio_path,
                '-filter:a', 'loudnorm=I=-16:TP=-1.5:LRA=11',
                '-y', output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            if result.returncode != 0:
                logger.error(f"音频标准化失败: {result.stderr}")
                raise RuntimeError(f"音频标准化失败: {result.stderr}")
            
            logger.info(f"音频标准化成功: {audio_path} -> {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"音频标准化错误: {str(e)}")
            raise
    
    def reduce_noise(self, audio_path: str, output_path: Optional[str] = None) -> str:
        """
        降噪处理
        
        Args:
            audio_path: 输入音频文件路径
            output_path: 输出文件路径（可选）
        
        Returns:
            降噪后的音频文件路径
        """
        if output_path is None:
            output_path = os.path.splitext(audio_path)[0] + '_denoised.wav'
        
        try:
            # 简单的降噪处理
            cmd = [
                'ffmpeg', '-i', audio_path,
                '-af', 'highpass=200,lowpass=3000',
                '-y', output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            if result.returncode != 0:
                logger.error(f"降噪处理失败: {result.stderr}")
                raise RuntimeError(f"降噪处理失败: {result.stderr}")
            
            logger.info(f"降噪处理成功: {audio_path} -> {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"降噪处理错误: {str(e)}")
            raise
    
    def get_audio_info(self, audio_path: str) -> Dict:
        """
        获取音频文件详细信息
        
        Args:
            audio_path: 音频文件路径
        
        Returns:
            音频信息字典
        """
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"音频文件不存在: {audio_path}")
        
        try:
            cmd = [
                'ffprobe', '-v', 'quiet', 
                '-print_format', 'json', 
                '-show_format', 
                '-show_streams',
                audio_path
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                info = json.loads(result.stdout)
                
                # 提取关键信息
                format_info = info.get('format', {})
                stream_info = info.get('streams', [{}])[0]
                
                audio_info = {
                    'duration': float(format_info.get('duration', 0)),
                    'size': int(format_info.get('size', 0)),
                    'bitrate': int(format_info.get('bit_rate', 0)),
                    'format': format_info.get('format_name', 'unknown'),
                    'sample_rate': int(stream_info.get('sample_rate', 0)),
                    'channels': int(stream_info.get('channels', 0)),
                    'codec': stream_info.get('codec_name', 'unknown'),
                    'bits_per_sample': int(stream_info.get('bits_per_sample', 0))
                }
                
                logger.info(f"音频信息获取成功: {audio_path}")
                return audio_info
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
    
    def get_audio_duration(self, audio_path: str) -> float:
        """
        获取音频时长（秒）
        
        Args:
            audio_path: 音频文件路径
        
        Returns:
            音频时长（秒）
        """
        info = self.get_audio_info(audio_path)
        return info.get('duration', 0.0)
    
    def get_file_size(self, audio_path: str) -> int:
        """
        获取音频文件大小（字节）
        
        Args:
            audio_path: 音频文件路径
        
        Returns:
            文件大小（字节）
        """
        info = self.get_audio_info(audio_path)
        return info.get('size', 0)
    
    def segment_audio(self, audio_path: str, segment_duration: int = 30, 
                     output_dir: Optional[str] = None) -> List[str]:
        """
        将长音频分割成多个片段
        
        Args:
            audio_path: 输入音频文件路径
            segment_duration: 每个片段的时长（秒）
            output_dir: 输出目录（可选）
        
        Returns:
            分割后的音频文件路径列表
        """
        if output_dir is None:
            output_dir = os.path.dirname(audio_path)
        
        # 获取音频时长
        duration = self.get_audio_duration(audio_path)
        if duration <= 0:
            raise ValueError(f"无法获取音频时长或音频为空: {audio_path}")
        
        # 计算分割片段数量
        num_segments = int(duration // segment_duration) + (1 if duration % segment_duration > 0 else 0)
        
        segment_paths = []
        
        try:
            for i in range(num_segments):
                start_time = i * segment_duration
                output_path = os.path.join(output_dir, 
                                         f"{os.path.splitext(os.path.basename(audio_path))[0]}_segment_{i+1}.wav")
                
                cmd = [
                    'ffmpeg', '-i', audio_path,
                    '-ss', str(start_time),
                    '-t', str(segment_duration),
                    '-c', 'copy',
                    '-y', output_path
                ]
                
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
                if result.returncode == 0:
                    segment_paths.append(output_path)
                    logger.info(f"分割片段 {i+1}/{num_segments} 完成")
                else:
                    logger.error(f"分割片段失败 {i+1}: {result.stderr}")
            
            logger.info(f"音频分割完成，共 {len(segment_paths)} 个片段")
            return segment_paths
            
        except Exception as e:
            logger.error(f"音频分割错误: {str(e)}")
            raise
    
    def convert_format(self, audio_path: str, target_format: str, 
                     output_path: Optional[str] = None) -> str:
        """
        转换音频格式
        
        Args:
            audio_path: 输入音频文件路径
            target_format: 目标格式（如 'mp3', 'wav', 'ogg'）
            output_path: 输出文件路径（可选）
        
        Returns:
            转换后的音频文件路径
        """
        if output_path is None:
            base_name = os.path.splitext(os.path.basename(audio_path))[0]
            output_path = f"{base_name}.{target_format}"
        
        try:
            cmd = ['ffmpeg', '-i', audio_path, '-y', output_path]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            
            if result.returncode != 0:
                logger.error(f"格式转换失败: {result.stderr}")
                raise RuntimeError(f"格式转换失败: {result.stderr}")
            
            logger.info(f"格式转换成功: {audio_path} -> {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"格式转换错误: {str(e)}")
            raise
    
    def batch_convert(self, audio_paths: List[str], target_format: str = 'wav', 
                     output_dir: Optional[str] = None) -> List[str]:
        """
        批量转换音频格式
        
        Args:
            audio_paths: 音频文件路径列表
            target_format: 目标格式
            output_dir: 输出目录（可选）
        
        Returns:
            转换后的音频文件路径列表
        """
        if output_dir is None:
            output_dir = os.path.dirname(audio_paths[0]) if audio_paths else './'
        
        converted_paths = []
        for audio_path in audio_paths:
            try:
                output_path = self.convert_format(audio_path, target_format, output_dir)
                converted_paths.append(output_path)
            except Exception as e:
                logger.error(f"批量转换失败 {audio_path}: {str(e)}")
        
        logger.info(f"批量转换完成，成功 {len(converted_paths)}/{len(audio_paths)} 个文件")
        return converted_paths
    
    def cleanup_temp_files(self, temp_files: List[str]):
        """
        清理临时文件
        
        Args:
            temp_files: 临时文件路径列表
        """
        for file_path in temp_files:
            try:
                if os.path.exists(file_path):
                    os.remove(file_path)
                    logger.debug(f"临时文件已删除: {file_path}")
            except Exception as e:
                logger.warning(f"删除临时文件失败 {file_path}: {str(e)}")


# 工具函数
def create_audio_processor() -> AudioProcessor:
    """创建音频处理器实例"""
    return AudioProcessor()

def get_supported_formats() -> List[str]:
    """获取支持的音频格式列表"""
    processor = AudioProcessor()
    return processor.supported_formats

def validate_audio_file(file_path: str) -> Tuple[bool, Dict]:
    """
    验证音频文件并返回信息和验证结果
    
    Args:
        file_path: 音频文件路径
    
    Returns:
        (是否有效, 音频信息)
    """
    processor = AudioProcessor()
    
    if not os.path.exists(file_path):
        return False, {}
    
    if not processor.validate_audio_format(file_path):
        return False, {}
    
    info = processor.get_audio_info(file_path)
    return True, info

# 使用示例
if __name__ == "__main__":
    # 创建音频处理器
    processor = AudioProcessor()
    
    # 示例音频文件路径
    example_audio = "test_audio.ogg"
    
    if os.path.exists(example_audio):
        try:
            # 获取音频信息
            info = processor.get_audio_info(example_audio)
            print("音频信息:", json.dumps(info, indent=2, ensure_ascii=False))
            
            # 转换为WAV格式
            wav_path = processor.convert_to_wav(example_audio)
            print(f"转换后的WAV文件: {wav_path}")
            
            # 降噪处理
            denoised_path = processor.reduce_noise(wav_path)
            print(f"降噪后的文件: {denoised_path}")
            
        except Exception as e:
            print(f"处理错误: {str(e)}")
    else:
        print(f"请提供有效的音频文件，支持格式: {get_supported_formats()}")