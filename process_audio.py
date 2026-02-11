#!/usr/bin/env python3
"""
处理用户上传的OGG音频文件
使用语音识别技能将音频转换为文字
"""

import sys
import os
from pathlib import Path

# 添加技能目录到路径
sys.path.append(str(Path(__file__).parent / "skills" / "voice-recognition-skill"))

try:
    from voice_recognition import VoiceRecognitionSkill
    from audio_processor import AudioProcessor
    print("✅ 语音识别模块导入成功")
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
    sys.exit(1)

def process_audio_file(audio_path):
    """处理音频文件"""
    print(f"🎵 正在处理音频文件: {audio_path}")
    
    # 检查文件是否存在
    if not os.path.exists(audio_path):
        print(f"❌ 文件不存在: {audio_path}")
        return None
    
    try:
        # 创建音频处理器
        processor = AudioProcessor()
        
        # 验证音频格式
        if not processor.validate_audio_format(audio_path):
            print(f"❌ 不支持的音频格式: {audio_path}")
            return None
        
        # 获取音频信息
        audio_info = processor.get_audio_info(audio_path)
        print(f"📊 音频信息: {audio_info}")
        
        # 创建语音识别技能
        skill = VoiceRecognitionSkill(language="zh-CN")
        
        # 识别音频
        result = skill.recognize_audio(audio_path)
        
        print("🎯 识别结果:")
        print(f"  - 成功: {result['success']}")
        print(f"  - 文本: {result['text']}")
        print(f"  - 置信度: {result['confidence']:.3f}")
        print(f"  - 处理时间: {result['processing_time']:.3f}s")
        print(f"  - 语言: {result['language']}")
        print(f"  - 模型: {result['model']}")
        
        return result
        
    except Exception as e:
        print(f"❌ 处理失败: {str(e)}")
        return None

def main():
    """主函数"""
    audio_file = "/Users/galthran2027/.openclaw/media/inbound/6dac70d8-918f-4ad3-8383-73bc66e4d404.ogg"
    
    print("🎙️ 开始处理语音识别...")
    print("=" * 50)
    
    # 处理音频文件
    result = process_audio_file(audio_file)
    
    print("=" * 50)
    
    if result and result['success']:
        print("🎊 音频识别成功！")
        print(f"📝 识别文本: {result['text']}")
        
        # 保存结果到文件
        output_file = "/Users/galthran2027/.openclaw/workspace/voice_recognition_result.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"音频识别结果\n")
            f.write(f"文件路径: {audio_file}\n")
            f.write(f"识别文本: {result['text']}\n")
            f.write(f"置信度: {result['confidence']:.3f}\n")
            f.write(f"处理时间: {result['processing_time']:.3f}s\n")
            f.write(f"识别时间: {os.path.getctime(audio_file)}\n")
        
        print(f"💾 结果已保存到: {output_file}")
    else:
        print("❌ 音频识别失败")

if __name__ == "__main__":
    main()