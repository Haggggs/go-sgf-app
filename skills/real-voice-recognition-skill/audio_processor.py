"""
Real Voice Recognition Skill Audio Processor

音频处理模块，负责音频格式转换和预处理
"""

import os
import tempfile
import subprocess
from pathlib import Path
from typing import Optional, Tuple
import logging

logger = logging.getLogger(__name__)

class AudioProcessor:
    """
    音频处理器
    
    负责音频文件的格式转换、预处理和质量优化
    """
    
    def __init__(self):
        """初始化音频处理器"""
        self.supported_formats = {'.ogg', '.mp3', '.wav', '.flac', '.m4a', '.aac', '.wma'}
        self.target_format = 'wav'
        self.target_sample_rate = 16000
        self.target_channels = 1
        self.temp_dir = tempfile.gettempdir()
    
    def convert_audio(self, input_path: str, output_path: Optional[str] = None) -> str:
        """
        转换音频格式
        
        Args:
            input_path: 输入音频文件路径
            output_path: 输出音频文件路径（可选）
            
        Returns:
            输出音频文件路径
        """
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"Input file not found: {input_path}")
        
        # 如果没有指定输出路径，自动生成
        if output_path is None:
            input_file = Path(input_path)
            output_path = self.temp_dir / f"{input_file.stem}_converted.{self.target_format}"
        
        logger.info(f"Converting {input_path} to {output_path}")
        
        try:
            # 使用FFmpeg进行音频转换
            (
                ffmpeg
                .input(input_path)
                .output(
                    output_path,
                    acodec='pcm_s16le',  # 16位PCM
                    ar=str(self.target_sample_rate),  # 采样率
                    ac=self.target_channels,  # 声道数
                    format='wav'
                )
                .overwrite_output()
                .run(capture_stdout=True, capture_stderr=True)
            )
            
            logger.info(f"Audio conversion completed: {output_path}")
            return str(output_path)
            
        except subprocess.CalledProcessError as e:
            error_msg = f"Audio conversion failed: {e.stderr.decode('utf-8') if e.stderr else str(e)}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        except Exception as e:
            logger.error(f"Unexpected error during audio conversion: {str(e)}")
            raise
    
    def get_audio_info(self, file_path: str) -> dict:
        """
        获取音频文件信息
        
        Args:
            file_path: 音频文件路径
            
        Returns:
            音频信息字典
        """
        try:
            probe = ffmpeg.probe(file_path)
            audio_stream = next((s for s in probe['streams'] if s['codec_type'] == 'audio'), None)
            
            if audio_stream is None:
                raise ValueError("No audio stream found in file")
            
            duration = float(audio_stream.get('duration', 0))
            bitrate = int(audio_stream.get('bit_rate', 0))
            sample_rate = int(audio_stream.get('sample_rate', 0))
            channels = int(audio_stream.get('channels', 0))
            
            return {
                'duration': duration,
                'bitrate': bitrate,
                'sample_rate': sample_rate,
                'channels': channels,
                'format': probe['format']['format_name'],
                'size': os.path.getsize(file_path)
            }
            
        except Exception as e:
            logger.error(f"Failed to get audio info for {file_path}: {str(e)}")
            raise
    
    def validate_audio(self, file_path: str) -> bool:
        """
        验证音频文件是否有效
        
        Args:
            file_path: 音频文件路径
            
        Returns:
            是否为有效音频文件
        """
        try:
            # 检查文件扩展名
            if not Path(file_path).suffix.lower() in self.supported_formats:
                return False
            
            # 尝试获取音频信息
            info = self.get_audio_info(file_path)
            return info['duration'] > 0 and info['sample_rate'] > 0
            
        except Exception:
            return False
    
    def normalize_audio(self, input_path: str, output_path: Optional[str] = None) -> str:
        """
        音频标准化
        
        Args:
            input_path: 输入音频文件路径
            output_path: 输出音频文件路径（可选）
            
        Returns:
            输出音频文件路径
        """
        if output_path is None:
            input_file = Path(input_path)
            output_path = self.temp_dir / f"{input_file.stem}_normalized.{self.target_format}"
        
        logger.info(f"Normalizing audio: {input_path} -> {output_path}")
        
        try:
            # 音频标准化（音量标准化）
            (
                ffmpeg
                .input(input_path)
                .output(
                    output_path,
                    acodec='pcm_s16le',
                    ar=str(self.target_sample_rate),
                    ac=self.target_channels,
                    filter_complex='loudnorm=I=-16:TP=-1.5:LRA=11',
                    format='wav'
                )
                .overwrite_output()
                .run(capture_stdout=True, capture_stderr=True)
            )
            
            logger.info(f"Audio normalization completed: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Audio normalization failed: {str(e)}")
            # 如果标准化失败，退回到普通转换
            return self.convert_audio(input_path, output_path)
    
    def reduce_noise(self, input_path: str, output_path: Optional[str] = None) -> str:
        """
        降噪处理
        
        Args:
            input_path: 输入音频文件路径
            output_path: 输出音频文件路径（可选）
            
        Returns:
            输出音频文件路径
        """
        if output_path is None:
            input_file = Path(input_path)
            output_path = self.temp_dir / f"{input_file.stem}_denoised.{self.target_format}"
        
        logger.info(f"Denoising audio: {input_path} -> {output_path}")
        
        try:
            # 使用FFmpeg的降噪过滤器
            (
                ffmpeg
                .input(input_path)
                .output(
                    output_path,
                    acodec='pcm_s16le',
                    ar=str(self.target_sample_rate),
                    ac=self.target_channels,
                    filter_complex='afftdn=nr=25',  # 降噪强度
                    format='wav'
                )
                .overwrite_output()
                .run(capture_stdout=True, capture_stderr=True)
            )
            
            logger.info(f"Audio denoising completed: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Audio denoising failed: {str(e)}")
            # 如果降噪失败，退回到普通转换
            return self.convert_audio(input_path, output_path)
    
    def preprocess_audio(self, input_path: str, enable_denoise: bool = True) -> str:
        """
        音频预处理
        
        Args:
            input_path: 输入音频文件路径
            enable_denoise: 是否启用降噪
            
        Returns:
            处理后的音频文件路径
        """
        logger.info(f"Starting audio preprocessing for: {input_path}")
        
        # 步骤1: 格式转换
        converted_path = self.convert_audio(input_path)
        logger.info("Step 1: Format conversion completed")
        
        # 步骤2: 降噪处理（可选）
        if enable_denoise:
            try:
                denoised_path = self.reduce_noise(converted_path)
                logger.info("Step 2: Denoising completed")
                # 删除中间文件
                os.unlink(converted_path)
                converted_path = denoised_path
            except Exception as e:
                logger.warning(f"Denoising skipped: {str(e)}")
        
        # 步骤3: 标准化
        normalized_path = self.normalize_audio(converted_path)
        logger.info("Step 3: Normalization completed")
        
        # 删除中间文件
        os.unlink(converted_path)
        
        logger.info(f"Audio preprocessing completed: {normalized_path}")
        return normalized_path
    
    def cleanup_temp_files(self):
        """清理临时文件"""
        try:
            for file_path in Path(self.temp_dir).glob("*_converted.*"):
                try:
                    file_path.unlink()
                except:
                    pass
            
            for file_path in Path(self.temp_dir).glob("*_normalized.*"):
                try:
                    file_path.unlink()
                except:
                    pass
            
            for file_path in Path(self.temp_dir).glob("*_denoised.*"):
                try:
                    file_path.unlink()
                except:
                    pass
        except Exception as e:
            logger.warning(f"Failed to cleanup temp files: {str(e)}")