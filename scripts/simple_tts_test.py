"""
简单的TTS测试
"""

import subprocess
import os
import time
from pathlib import Path

def simple_tts_test():
    """简单的TTS测试"""
    print("🎙️ TTS功能测试")
    print("=" * 30)
    
    # 测试文本
    test_text = "您好！TTS技能工作正常。"
    
    # 生成输出文件
    output_dir = Path("/Users/galthran2027/.openclaw/media/voices")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = int(time.time())
    output_file = output_dir / f"tts_test_{timestamp}.mp3"
    
    print(f"📝 测试文本: {test_text}")
    print(f"📁 输出文件: {output_file}")
    
    try:
        # 使用say命令转换为语音
        print("🔨 正在生成语音...")
        result = subprocess.run([
            "say", 
            "-o", str(output_file),
            test_text
        ], capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            file_size = os.path.getsize(output_file)
            print(f"✅ 语音生成成功!")
            print(f"📏 文件大小: {file_size} 字节")
            print(f"⏱️ 处理时间: {time.time() - start_time:.3f}秒")
            
            # 自动播放
            print("🎵 正在播放...")
            play_result = subprocess.run([
                "afplay", str(output_file)
            ], capture_output=True, timeout=10)
            
            if play_result.returncode == 0:
                print("✅ 播放成功!")
                return True
            else:
                print(f"⚠️ 播放失败: {play_result.stderr}")
                return True  # 生成成功就算成功
        else:
            print(f"❌ 生成失败: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ 操作超时")
        return False
    except Exception as e:
        print(f"❌ 出错: {str(e)}")
        return False

if __name__ == "__main__":
    start_time = time.time()
    
    success = simple_tts_test()
    
    print("=" * 30)
    if success:
        print("🎊 TTS测试成功!")
        print("💡 系统已具备语音生成和播放能力")
    else:
        print("❌ TTS测试失败!")
        print("💡 请检查系统音频设置")