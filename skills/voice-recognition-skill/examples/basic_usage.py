#!/usr/bin/env python3
"""
语音识别技能使用示例
演示如何使用语音识别功能进行音频处理和语音转文字
"""

import os
import sys
import json
import logging
from pathlib import Path

# 添加技能目录到路径
sys.path.append(str(Path(__file__).parent.parent))

from voice_recognition import VoiceRecognitionSkill
from audio_processor import AudioProcessor
from speech_to_text import SpeechToTextManager
from config.voice_recognition_config import ConfigManager, create_config_manager

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def setup_environment():
    """设置运行环境"""
    logger.info("设置语音识别技能运行环境...")
    
    # 创建必要的目录
    os.makedirs("temp", exist_ok=True)
    os.makedirs("output", exist_ok=True)
    os.makedirs("config", exist_ok=True)
    
    # 初始化配置管理器
    config_manager = create_config_manager()
    config = config_manager.load_config()
    
    logger.info("环境设置完成")
    return config_manager

def create_demo_audio_files():
    """创建演示音频文件（如果不存在）"""
    logger.info("检查演示音频文件...")
    
    demo_files = []
    temp_dir = "temp"
    
    # 如果没有真实的音频文件，创建空的OGG文件用于演示
    if not os.path.exists("test_audio.ogg"):
        # 创建一个空的OGG文件用于演示
        demo_ogg = os.path.join(temp_dir, "demo_audio.ogg")
        with open(demo_ogg, 'w') as f:
            f.write("demo ogg content")
        demo_files.append(demo_ogg)
        logger.info(f"创建演示音频文件: {demo_ogg}")
    
    return demo_files

def basic_usage_example():
    """基本使用示例"""
    logger.info("=== 基本使用示例 ===")
    
    # 创建技能实例
    skill = VoiceRecognitionSkill(language="zh-CN")
    
    # 创建演示音频文件
    demo_files = create_demo_audio_files()
    
    if demo_files:
        try:
            # 识别单个音频文件
            result = skill.recognize_audio(demo_files[0])
            print(f"识别结果: {result['text']}")
            print(f"置信度: {result['confidence']:.2f}")
            print(f"处理时间: {result['processing_time']:.2f}s")
            
        except Exception as e:
            logger.error(f"基本识别失败: {str(e)}")

def batch_processing_example():
    """批量处理示例"""
    logger.info("=== 批量处理示例 ===")
    
    # 创建技能实例
    skill = VoiceRecognitionSkill()
    
    # 创建多个演示音频文件
    demo_files = []
    for i in range(3):
        demo_file = f"temp/demo_audio_{i}.ogg"
        with open(demo_file, 'w') as f:
            f.write(f"demo ogg content {i}")
        demo_files.append(demo_file)
    
    try:
        # 批量识别
        results = skill.batch_recognize(demo_files)
        
        print(f"批量识别结果 ({len(results)} 个文件):")
        for i, result in enumerate(results):
            print(f"文件 {i+1}: {result['text'][:50]}... (置信度: {result['confidence']:.2f})")
        
        # 显示性能统计
        stats = skill.get_performance_stats()
        print(f"性能统计: {json.dumps(stats, indent=2, ensure_ascii=False)}")
        
    except Exception as e:
        logger.error(f"批量处理失败: {str(e)}")

def audio_processing_example():
    """音频处理示例"""
    logger.info("=== 音频处理示例 ===")
    
    # 创建音频处理器
    processor = AudioProcessor()
    
    # 创建演示音频文件
    demo_file = "temp/demo_audio.ogg"
    with open(demo_file, 'w') as f:
        f.write("demo ogg content")
    
    try:
        # 获取音频信息
        if os.path.exists(demo_file):
            info = processor.get_audio_info(demo_file)
            print(f"音频信息: {info}")
            
            # 验证音频格式
            is_valid = processor.validate_audio_format(demo_file)
            print(f"音频格式验证: {'通过' if is_valid else '失败'}")
            
            # 转换格式（如果需要）
            if is_valid:
                wav_file = processor.convert_to_wav(demo_file)
                print(f"格式转换: {demo_file} -> {wav_file}")
        
    except Exception as e:
        logger.error(f"音频处理失败: {str(e)}")

def speech_to_text_example():
    """语音转文字示例"""
    logger.info("=== 语音转文字示例 ===")
    
    # 创建语音识别管理器
    manager = SpeechToTextManager(language="zh-CN")
    
    # 创建演示音频文件
    demo_file = "temp/demo_audio.ogg"
    with open(demo_file, 'w') as f:
        f.write("demo ogg content")
    
    try:
        # 单个文件识别
        result = manager.recognize(demo_file)
        print(f"识别结果: {result.text}")
        print(f"置信度: {result.confidence:.2f}")
        print(f"处理时间: {result.processing_time:.2f}s")
        
        # 批量识别
        demo_files = [demo_file]  # 可以添加更多文件
        batch_results = manager.batch_recognize(demo_files)
        
        print(f"批量识别结果: {len(batch_results)} 个文件")
        
        # 性能统计
        stats = manager.get_performance_stats()
        print(f"性能统计: {json.dumps(stats, indent=2, ensure_ascii=False)}")
        
    except Exception as e:
        logger.error(f"语音转文字失败: {str(e)}")

def configuration_example():
    """配置管理示例"""
    logger.info("=== 配置管理示例 ===")
    
    # 创建配置管理器
    config_manager = create_config_manager()
    
    try:
        # 加载配置
        config = config_manager.load_config()
        print("当前配置:")
        print(json.dumps(config.to_dict(), indent=2, ensure_ascii=False))
        
        # 更新配置
        config_manager.update_config(
            recognition__language="en-US",
            recognition__optimization="advanced",
            performance__max_workers=8
        )
        print("配置已更新")
        
        # 导出配置
        config_manager.export_config("examples/example_config.json")
        print("配置已导出到 examples/example_config.json")
        
    except Exception as e:
        logger.error(f"配置管理失败: {str(e)}")

def advanced_usage_example():
    """高级使用示例"""
    logger.info("=== 高级使用示例 ===")
    
    # 创建技能实例
    skill = VoiceRecognitionSkill(
        language="zh-CN",
        model_type="advanced"
    )
    
    try:
        # 创建演示音频文件
        demo_file = "temp/advanced_demo.ogg"
        with open(demo_file, 'w') as f:
            f.write("advanced demo ogg content")
        
        # 高级识别选项
        result = skill.recognize_audio(demo_file)
        
        print("高级识别结果:")
        print(f"文本: {result['text']}")
        print(f"置信度: {result['confidence']:.3f}")
        print(f"语言: {result['language']}")
        print(f"模型: {result['model']}")
        print(f"处理时间: {result['processing_time']:.3f}s")
        
        # 性能监控
        stats = skill.get_performance_stats()
        print(f"成功率: {stats['success_rate']:.2%}")
        print(f"平均处理时间: {stats['avg_processing_time']:.3f}s")
        print(f"平均置信度: {stats['avg_confidence']:.3f}")
        
    except Exception as e:
        logger.error(f"高级使用失败: {str(e)}")

def error_handling_example():
    """错误处理示例"""
    logger.info("=== 错误处理示例 ===")
    
    skill = VoiceRecognitionSkill()
    
    try:
        # 测试不存在的文件
        result = skill.recognize_audio("nonexistent.ogg")
        print(f"结果: {result}")
        
        # 测试无效格式
        invalid_file = "temp/invalid.txt"
        with open(invalid_file, 'w') as f:
            f.write("this is not audio")
        
        result = skill.recognize_audio(invalid_file)
        print(f"无效文件处理结果: {result}")
        
    except Exception as e:
        logger.error(f"错误处理测试: {str(e)}")
        print("错误已正确捕获和处理")

def performance_test():
    """性能测试示例"""
    logger.info("=== 性能测试示例 ===")
    
    skill = VoiceRecognitionSkill()
    
    try:
        # 创建多个测试文件
        test_files = []
        for i in range(5):
            test_file = f"temp/performance_test_{i}.ogg"
            with open(test_file, 'w') as f:
                f.write(f"performance test {i} ogg content")
            test_files.append(test_file)
        
        # 执行批量识别
        import time
        start_time = time.time()
        
        results = skill.batch_recognize(test_files)
        
        end_time = time.time()
        total_time = end_time - start_time
        
        print(f"性能测试结果:")
        print(f"处理文件数: {len(test_files)}")
        print(f"总耗时: {total_time:.2f}s")
        print(f"平均每文件: {total_time/len(test_files):.2f}s")
        
        # 成功率统计
        successful = sum(1 for r in results if r['success'])
        print(f"成功率: {successful}/{len(test_files)} ({successful/len(test_files):.2%})")
        
    except Exception as e:
        logger.error(f"性能测试失败: {str(e)}")

def main():
    """主函数"""
    print("🎙️ 语音识别技能演示程序")
    print("=" * 50)
    
    try:
        # 设置环境
        config_manager = setup_environment()
        
        # 运行各个示例
        print("\n" + "=" * 50)
        
        basic_usage_example()
        print("\n" + "-" * 30)
        
        batch_processing_example()
        print("\n" + "-" * 30)
        
        audio_processing_example()
        print("\n" + "-" * 30)
        
        speech_to_text_example()
        print("\n" + "-" * 30)
        
        configuration_example()
        print("\n" + "-" * 30)
        
        advanced_usage_example()
        print("\n" + "-" * 30)
        
        error_handling_example()
        print("\n" + "-" * 30)
        
        performance_test()
        
        print("\n" + "=" * 50)
        print("🎊 所有演示完成！")
        print("查看 examples/ 目录获取更多示例代码。")
        
    except Exception as e:
        logger.error(f"演示程序失败: {str(e)}")
        print(f"错误: {str(e)}")

if __name__ == "__main__":
    main()