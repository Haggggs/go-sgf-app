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
    skill = RealVoiceRecognitionSkill(model_name="tiny")
    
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
    skill_zh = RealVoiceRecognitionSkill(
        model_name="tiny",
        language="zh"  # 指定中文
    )
    
    # 创建英文识别技能
    skill_en = RealVoiceRecognitionSkill(
        model_name="tiny", 
        language="en"  # 指定英文
    )
    
    test_file = "/Users/galthran2027/.openclaw/media/inbound/96434efd-cf22-4783-aeac-e2274dbb2be7.ogg"
    
    if os.path.exists(test_file):
        print(f"测试文件: {test_file}")
        
        # 中文识别
        result_zh = skill_zh.recognize_audio(test_file)
        print(f"🇨🇳 中文识别: {result_zh['text'] if result_zh['success'] else '失败'}")
        
        # 英文识别
        result_en = skill_en.recognize_audio(test_file)
        print(f"🇺🇸 英文识别: {result_en['text'] if result_en['success'] else '失败'}")

def example_model_comparison():
    """不同模型对比示例"""
    print("\n=== 不同模型对比示例 ===")
    
    models = ["tiny", "base"]
    test_file = "/Users/galthran2027/.openclaw/media/inbound/96434efd-cf22-4783-aeac-e2274dbb2be7.ogg"
    
    if not os.path.exists(test_file):
        print("❌ 测试文件不存在")
        return
    
    for model_name in models:
        print(f"\n--- 测试模型: {model_name} ---")
        
        skill = RealVoiceRecognitionSkill(
            model_name=model_name,
            verbose=False
        )
        
        result = skill.recognize_audio(test_file)
        
        if result['success']:
            print(f"✅ {model_name}: {result['text']}")
            print(f"   置信度: {result['confidence']:.3f}")
            print(f"   处理时间: {result['processing_time']:.2f}秒")
        else:
            print(f"❌ {model_name}: {result['error']}")

def example_audio_processing():
    """音频处理示例"""
    print("\n=== 音频处理示例 ===")
    
    processor = AudioProcessor()
    test_file = "/Users/galthran2027/.openclaw/media/inbound/96434efd-cf22-4783-aeac-e2274dbb2be7.ogg"
    
    if os.path.exists(test_file):
        print(f"测试文件: {test_file}")
        
        try:
            # 获取音频信息
            info = processor.get_audio_info(test_file)
            print(f"原始音频信息:")
            print(f"   时长: {info['duration']:.2f}秒")
            print(f"   采样率: {info['sample_rate']}Hz")
            print(f"   声道数: {info['channels']}")
            print(f"   比特率: {info['bitrate']}bps")
            print(f"   文件大小: {info['size']}字节")
            
            # 音频预处理
            processed_file = processor.preprocess_audio(test_file)
            print(f"\n✅ 音频预处理完成: {processed_file}")
            
            # 获取处理后信息
            processed_info = processor.get_audio_info(processed_file)
            print(f"处理后音频信息:")
            print(f"   时长: {processed_info['duration']:.2f}秒")
            print(f"   采样率: {processed_info['sample_rate']}Hz")
            print(f"   声道数: {processed_info['channels']}")
            
            # 清理临时文件
            processor.cleanup_temp_files()
            
        except Exception as e:
            print(f"❌ 音频处理失败: {str(e)}")
    else:
        print("❌ 测试文件不存在")

def example_realtime_config():
    """实时识别配置示例"""
    print("\n=== 实时识别配置示例 ===")
    
    skill = RealVoiceRecognitionSkill(model_name="tiny")
    
    # 配置实时识别参数
    realtime_params = {
        "chunk_duration": 5.0,    # 每块5秒
        "overlap": 1.0,         # 重叠1秒
        "min_silence": 0.5,     # 最小静音0.5秒
        "max_duration": 30.0    # 最大30秒
    }
    
    skill.setup_realtime(realtime_params)
    print("✅ 实时识别配置完成")
    print(f"配置参数: {realtime_params}")

def example_error_handling():
    """错误处理示例"""
    print("\n=== 错误处理示例 ===")
    
    skill = RealVoiceRecognitionSkill(model_name="tiny")
    
    # 测试文件不存在的情况
    non_existent_file = "/path/to/non/existent/file.ogg"
    result = skill.recognize_audio(non_existent_file)
    
    if not result['success']:
        print(f"✅ 错误处理正常: {result['error']}")
    
    # 测试无效音频文件
    invalid_file = "/etc/hosts"  # 不是音频文件
    result = skill.recognize_audio(invalid_file)
    
    if not result['success']:
        print(f"✅ 错误处理正常: {result['error']}")

def example_model_info():
    """模型信息示例"""
    print("\n=== 模型信息示例 ===")
    
    skill = RealVoiceRecognitionSkill(model_name="tiny")
    info = skill.get_model_info()
    
    print("技能信息:")
    for key, value in info.items():
        print(f"   {key}: {value}")

def example_language_switching():
    """语言切换示例"""
    print("\n=== 语言切换示例 ===")
    
    skill = RealVoiceRecognitionSkill(model_name="tiny")
    
    # 检查初始语言
    print(f"初始语言: {skill.config['language']}")
    
    # 切换到中文
    skill.set_language("zh")
    print(f"切换到中文: {skill.config['language']}")
    
    # 切换到英文
    skill.set_language("en")
    print(f"切换到英文: {skill.config['language']}")
    
    # 切换到自动检测
    skill.set_language("auto")
    print(f"切换到自动检测: {skill.config['language']}")

def example_model_switching():
    """模型切换示例"""
    print("\n=== 模型切换示例 ===")
    
    skill = RealVoiceRecognitionSkill(model_name="tiny")
    
    # 初始模型
    print(f"初始模型: {skill.config['model_name']}")
    
    # 切换到base模型
    skill.set_model("base")
    print(f"切换到base模型: {skill.config['model_name']}")
    
    # 切换到small模型
    skill.set_model("small")
    print(f"切换到small模型: {skill.config['model_name']}")

def run_all_examples():
    """运行所有示例"""
    print("🎙️ 实时语音识别技能示例")
    print("=" * 50)
    
    try:
        example_basic_recognition()
        example_batch_recognition()
        example_language_recognition()
        example_model_comparison()
        example_audio_processing()
        example_realtime_config()
        example_error_handling()
        example_model_info()
        example_language_switching()
        example_model_switching()
        
        print("\n" + "=" * 50)
        print("✅ 所有示例运行完成")
        
    except Exception as e:
        print(f"❌ 示例运行失败: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_all_examples()