"""
Real Voice Recognition Skill - Basic Examples

基本使用示例
"""

import os
import sys
from pathlib import Path

# 添加技能到路径
sys.path.append(str(Path(__file__).parent))

from simplified import RealVoiceRecognitionSkill

def example_basic_recognition():
    """基础语音识别示例"""
    print("=== 基础语音识别示例 ===")
    
    # 创建技能实例
    config = {"model_name": "tiny"}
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

def example_language_recognition():
    """多语言识别示例"""
    print("\n=== 多语言识别示例 ===")
    
    # 创建中文识别技能
    config_zh = {"model_name": "tiny", "language": "zh"}
    skill_zh = RealVoiceRecognitionSkill(config_zh)
    
    # 创建英文识别技能
    config_en = {"model_name": "tiny", "language": "en"}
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

def example_model_info():
    """模型信息示例"""
    print("\n=== 模型信息示例 ===")
    
    skill = RealVoiceRecognitionSkill({"model_name": "tiny"})
    info = skill.get_model_info()
    
    print("技能信息:")
    for key, value in info.items():
        print(f"   {key}: {value}")

def run_all_examples():
    """运行所有示例"""
    print("🎙️ 实时语音识别技能 - 基础示例")
    print("=" * 50)
    
    try:
        example_basic_recognition()
        example_language_recognition()
        example_model_info()
        
        print("\n" + "=" * 50)
        print("✅ 所有示例运行完成")
        
    except Exception as e:
        print(f"❌ 示例运行失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_all_examples()