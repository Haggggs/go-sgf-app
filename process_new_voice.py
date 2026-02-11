#!/usr/bin/env python3
"""
处理新上传的语音文件并执行相应操作
"""

import sys
import os
from pathlib import Path

# 智能语音执行系统
sys.path.append(str(Path(__file__).parent / "skills" / "voice-recognition-skill"))

try:
    from smart_voice_executor import process_audio_and_execute
    print("✅ 智能语音执行系统导入成功")
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
    sys.exit(1)

def main():
    """处理新语音文件"""
    audio_file = "/Users/galthran2027/.openclaw/media/inbound/3aff8f40-af8f-470e-b979-68f445a0728b.ogg"
    
    print("🎙️ 处理新语音文件...")
    print("=" * 50)
    
    # 检查文件是否存在
    if not os.path.exists(audio_file):
        print(f"❌ 文件不存在: {audio_file}")
        return
    
    # 获取文件信息
    file_size = os.path.getsize(audio_file)
    file_time = os.path.getctime(audio_file)
    
    print(f"📁 文件信息:")
    print(f"   - 路径: {audio_file}")
    print(f"   - 大小: {file_size} 字节 ({file_size/1024:.1f} KB)")
    print(f"   - 上传时间: {file_time}")
    
    # 使用智能语音执行系统处理
    result = process_audio_and_execute(audio_file)
    
    print("=" * 50)
    
    if result['status'] == 'success':
        print("🎊 语音识别和执行成功！")
        print(f"📝 识别文本: {result['recognition']['text']}")
        print(f"⚡ 执行结果: {result['execution']}")
        
        # 显示详细信息
        print(f"\n📊 详细信息:")
        print(f"   - 语言: {result['recognition']['language']}")
        print(f"   - 置信度: {result['recognition']['confidence']:.3f}")
        print(f"   - 处理语言: 中文")
        print(f"   - 执行状态: 成功")
        
        return result['execution']
    else:
        print("❌ 处理失败")
        print(f"错误信息: {result['error']}")
        return None

if __name__ == "__main__":
    result = main()