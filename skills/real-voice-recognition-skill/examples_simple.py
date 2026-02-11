"""
Real Voice Recognition Skill Examples

使用示例和测试代码
"""

import os
import sys
from pathlib import Path

# 添加技能到路径
sys.path.append(str(Path(__file__).parent))

from __init__ import RealVoiceRecognitionSkill
from audio_processor import AudioProcessor

def example_basic_recognition():
    """基础语音识别示例"""
    print("=== 基础语音识别示例 ===")
    
    # 创建技能实例
    config = {"model_name": "tiny"}  # 使用小模型快速测试
    skill = RealVoiceRecognitionSkill(config)
    
    # 测试文件路径
    test_file = "/Users/galthran2027/.openclaw/media/inbound/96434efd-cf22-4783-aeac-e2274dbb2be7.ogg"
    
    if os.path.exists(test_file):
        print(f"测试文件: {test_file}")
        
        # 识别音频
        result = skill.recognize_audio(test_file)
        
        if result['success']:
            print(f"✅ 识别成功")
            print(f"   文本: {result['text']}")
            print(f"   语言: {result['language']}")
            print(f"   置信度: {result['confidence']:.3f}")
            print(f"   处理时间: {result['processing_time']:.2f}秒")
            print(f"   模型: {result['model']}")
        else:
            print(f"❌ 识别失败: {result['error']}")
    else:
        print(f"❌ 测试文件不存在: {test_file}")

def example_batch_recognition():
    """批量语音识别示例"""
    print("\n=== 批量语音识别示例 ===")
    
    # 创建技能实例
    config = {"model_name": "tiny"}
    skill = RealVoiceRecognitionSkill(config)
    
    # 查找所有音频文件
    media_dir = "/Users/galthran2027/.openclaw/media/inbound"
    audio_files = []
    
    if os.path.exists(media_dir):
        for file in os.listdir(media_dir):
            if file.endswith(('.ogg', '.mp3', '.wav')):
                audio_files.append(os.path.join(media_dir, file))
    
    if audio_files:
        print(f"找到 {len(audio_files)} 个音频文件")
        
        # 批量识别
        results = skill.batch_recognize(audio_files)
        
        # 显示结果
        success_count = 0
        for file_path, result in results.items():
            file_name = os.path.basename(file_path)
            if result['success']:
                success_count += 1
                print(f"✅ {file_name}: {result['text'][:50]}...")
            else:
                print(f"❌ {file_name}: {result['error']}")
        
        print(f"\n总计: {success_count}/{len(results)} 个文件识别成功")
    else:
        print("❌ 未找到音频文件")

def example_language_recognition():
    """多语言识别示例"""
    print("\n=== 多语言识别示例 ===")
    
    # 创建中文识别技能
    config_zh = {
        "model_name": "tiny",
        "language": "zh"  # 指定中文
    }
    skill_zh = RealVoiceRecognitionSkill(config_zh)
    
    # 创建英文识别技能
    config_en = {
        "model_name": "tiny", 
        "language": "en"  # 指定英文
    }
    skill_en = RealVoiceRecognitionSkill(config_en)
    
    test_file = "/Users/galthran2027/.openclaw/media/inbound/96434efd-cf22-4783-aeac-e2274dbb2be7.ogg"
    
    if os.path.exists(test_file):
        print(f"测试文件: {test_file}")
        
        # 中文识别
        result_zh = skill_zh.recognize_audio(test_file)
        print(f"🇨🇳 中文识别: {result_zh['text'] if result_zh['success'] else '失败'}")
        
        # 英文识别
        result_en = skill_en.recognize_audio(test_file)
        print(f"🇺🇸 英文识别: {result_en['text'] if result_en['success'] else '失败'}")

def run_all_examples():
    """运行所有示例"""
    print("🎙️ 实时语音识别技能示例")
    print("=" * 50)
    
    try:
        example_basic_recognition()
        example_batch_recognition()
        example_language_recognition()
        
        print("\n" + "=" * 50)
        print("✅ 所有示例运行完成")
        
    except Exception as e:
        print(f"❌ 示例运行失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_all_examples()