#!/usr/bin/env python3
"""
语音识别技能测试脚本
用于验证技能的基本功能和性能
"""

import os
import sys
import unittest
import tempfile
import shutil
from pathlib import Path

# 添加技能目录到路径
sys.path.append(str(Path(__file__).parent.parent))

from voice_recognition import VoiceRecognitionSkill
from audio_processor import AudioProcessor
from speech_to_text import SpeechToTextManager
from config.voice_recognition_config import (
    ConfigManager, VoiceRecognitionConfig, AudioConfig, RecognitionConfig
)


class TestVoiceRecognitionSkill(unittest.TestCase):
    """语音识别技能测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.temp_dir = tempfile.mkdtemp()
        self.skill = VoiceRecognitionSkill()
        self.processor = AudioProcessor()
        self.manager = SpeechToTextManager()
        
        # 创建测试音频文件
        self.test_audio = os.path.join(self.temp_dir, "test_audio.ogg")
        with open(self.test_audio, 'w') as f:
            f.write("test ogg audio content")
    
    def tearDown(self):
        """测试后清理"""
        shutil.rmtree(self.temp_dir)
    
    def test_skill_initialization(self):
        """测试技能初始化"""
        self.assertIsNotNone(self.skill)
        self.assertEqual(self.skill.language, "zh-CN")
        self.assertEqual(self.skill.model_type, "general")
    
    def test_audio_processor(self):
        """测试音频处理器"""
        # 测试格式验证
        self.assertTrue(self.processor.validate_audio_format(self.test_audio))
        self.assertFalse(self.processor.validate_audio_format("test.txt"))
        
        # 测试音频信息获取
        info = self.processor.get_audio_info(self.test_audio)
        self.assertIsInstance(info, dict)
        
        # 测试音频格式转换
        wav_path = self.processor.convert_to_wav(self.test_audio)
        self.assertTrue(os.path.exists(wav_path))
        self.assertTrue(wav_path.endswith('.wav'))
    
    def test_speech_to_text_manager(self):
        """测试语音转文字管理器"""
        # 测试引擎获取
        available_engines = self.manager.get_available_engines()
        self.assertIn("mock", available_engines)
        
        # 测试语音识别
        result = self.manager.recognize(self.test_audio)
        self.assertIsInstance(result, type(self.manager.engines["mock"].__class__.__bases__[0]()))
        
        # 测试批量识别
        results = self.manager.batch_recognize([self.test_audio])
        self.assertEqual(len(results), 1)
    
    def test_skill_recognition(self):
        """测试技能识别功能"""
        # 测试单个文件识别
        result = self.skill.recognize_audio(self.test_audio)
        self.assertIsInstance(result, dict)
        self.assertIn('success', result)
        self.assertIn('text', result)
        self.assertIn('confidence', result)
        self.assertIn('processing_time', result)
        
        # 测试批量识别
        results = self.skill.batch_recognize([self.test_audio])
        self.assertEqual(len(results), 1)
        
        # 测试性能统计
        stats = self.skill.get_performance_stats()
        self.assertIsInstance(stats, dict)
        self.assertIn('total_files', stats)
        self.assertIn('successful_files', stats)
    
    def test_skill_configuration(self):
        """测试技能配置功能"""
        # 创建配置管理器
        config_manager = ConfigManager(self.temp_dir)
        
        # 测试配置加载
        config = config_manager.load_config()
        self.assertIsInstance(config, VoiceRecognitionConfig)
        
        # 测试配置保存
        config_manager.save_config()
        self.assertTrue(os.path.exists(config_manager.config_file))
        
        # 测试配置更新
        config_manager.update_config(recognition__language="en-US")
        updated_config = config_manager.get_config()
        self.assertEqual(updated_config.recognition.language, "en-US")
    
    def test_config_validation(self):
        """测试配置验证"""
        # 创建有效配置
        valid_config = VoiceRecognitionConfig()
        errors = valid_config.validate()
        self.assertEqual(len(errors), 0)
        
        # 创建无效配置
        invalid_config = VoiceRecognitionConfig()
        invalid_config.recognition.language = "invalid-lang"
        errors = invalid_config.validate()
        self.assertGreater(len(errors), 0)
    
    def test_error_handling(self):
        """测试错误处理"""
        # 测试不存在的文件
        result = self.skill.recognize_audio("nonexistent.ogg")
        self.assertIn('success', result)
        
        # 测试无效格式
        invalid_file = os.path.join(self.temp_dir, "invalid.txt")
        with open(invalid_file, 'w') as f:
            f.write("not audio")
        result = self.skill.recognize_audio(invalid_file)
        self.assertIn('success', result)
    
    def test_performance_stats(self):
        """测试性能统计"""
        # 初始状态
        stats = self.skill.get_performance_stats()
        self.assertEqual(stats['total_files'], 0)
        
        # 执行识别
        self.skill.recognize_audio(self.test_audio)
        
        # 更新后的统计
        stats = self.skill.get_performance_stats()
        self.assertEqual(stats['total_files'], 1)
        self.assertGreater(stats['avg_processing_time'], 0)
    
    def test_batch_processing(self):
        """测试批量处理"""
        # 创建多个测试文件
        test_files = []
        for i in range(3):
            test_file = os.path.join(self.temp_dir, f"batch_test_{i}.ogg")
            with open(test_file, 'w') as f:
                f.write(f"batch test {i} content")
            test_files.append(test_file)
        
        # 批量识别
        results = self.skill.batch_recognize(test_files)
        self.assertEqual(len(results), 3)
        
        # 验证所有结果
        for result in results:
            self.assertIn('success', result)
            self.assertIn('text', result)


class TestAudioProcessor(unittest.TestCase):
    """音频处理器测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.temp_dir = tempfile.mkdtemp()
        self.processor = AudioProcessor()
        self.test_file = os.path.join(self.temp_dir, "test.ogg")
        with open(self.test_file, 'w') as f:
            f.write("test ogg content")
    
    def tearDown(self):
        """测试后清理"""
        shutil.rmtree(self.temp_dir)
    
    def test_format_validation(self):
        """测试格式验证"""
        # 测试支持的格式
        supported_formats = ['.ogg', '.mp3', '.wav', '.flac', '.m4a']
        for fmt in supported_formats:
            test_file = os.path.join(self.temp_dir, f"test{fmt}")
            with open(test_file, 'w') as f:
                f.write("test content")
            self.assertTrue(self.processor.validate_audio_format(test_file))
        
        # 测试不支持的格式
        self.assertFalse(self.processor.validate_audio_format("test.txt"))
        self.assertFalse(self.processor.validate_audio_format("test.pdf"))
    
    def test_file_operations(self):
        """测试文件操作"""
        # 测试文件存在性检查
        self.assertTrue(os.path.exists(self.test_file))
        
        # 测试音频信息获取
        info = self.processor.get_audio_info(self.test_file)
        self.assertIsInstance(info, dict)
        
        # 测试时长获取
        duration = self.processor.get_audio_duration(self.test_file)
        self.assertIsInstance(duration, float)
        
        # 测试文件大小获取
        file_size = self.processor.get_file_size(self.test_file)
        self.assertIsInstance(file_size, int)
        self.assertGreater(file_size, 0)


class TestConfiguration(unittest.TestCase):
    """配置测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """测试后清理"""
        shutil.rmtree(self.temp_dir)
    
    def test_config_creation(self):
        """测试配置创建"""
        # 测试默认配置
        config = VoiceRecognitionConfig()
        self.assertIsInstance(config, VoiceRecognitionConfig)
        self.assertEqual(config.audio.sample_rate, 16000)
        self.assertEqual(config.recognition.language, "zh-CN")
    
    def test_config_serialization(self):
        """测试配置序列化"""
        config = VoiceRecognitionConfig()
        
        # 测试转字典
        config_dict = config.to_dict()
        self.assertIsInstance(config_dict, dict)
        
        # 测试从字典创建
        restored_config = VoiceRecognitionConfig.from_dict(config_dict)
        self.assertEqual(config.audio.sample_rate, restored_config.audio.sample_rate)
        self.assertEqual(config.recognition.language, restored_config.recognition.language)
    
    def test_config_validation(self):
        """测试配置验证"""
        # 测试有效配置
        config = VoiceRecognitionConfig()
        errors = config.validate()
        self.assertEqual(len(errors), 0)
        
        # 测试无效配置
        config.recognition.language = "invalid"
        errors = config.validate()
        self.assertGreater(len(errors), 0)
    
    def test_supported_languages(self):
        """测试支持的语言"""
        languages = VoiceRecognitionConfig.get_supported_languages()
        self.assertIsInstance(languages, dict)
        self.assertIn('zh-CN', languages)
        self.assertIn('en-US', languages)
    
    def test_supported_models(self):
        """测试支持的模型"""
        models = VoiceRecognitionConfig.get_supported_models()
        self.assertIsInstance(models, dict)
        self.assertIn('general', models)
        self.assertIn('conversation', models)


class TestIntegration(unittest.TestCase):
    """集成测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """测试后清理"""
        shutil.rmtree(self.temp_dir)
    
    def test_end_to_end_workflow(self):
        """测试端到端工作流"""
        # 创建测试文件
        test_file = os.path.join(self.temp_dir, "integration_test.ogg")
        with open(test_file, 'w') as f:
            f.write("integration test content")
        
        # 创建技能实例
        skill = VoiceRecognitionSkill()
        
        # 执行完整工作流
        result = skill.recognize_audio(test_file)
        self.assertTrue(result['success'])
        
        # 获取性能统计
        stats = skill.get_performance_stats()
        self.assertGreater(stats['total_files'], 0)
        
        # 验证结果完整性
        self.assertIn('text', result)
        self.assertIn('confidence', result)
        self.assertIn('processing_time', result)
    
    def test_configuration_integration(self):
        """测试配置集成"""
        # 创建配置管理器
        config_manager = ConfigManager(self.temp_dir)
        
        # 创建技能实例并应用配置
        skill = VoiceRecognitionSkill()
        
        # 更新配置
        config_manager.update_config(recognition__language="zh-CN")
        
        # 验证配置生效
        config = config_manager.get_config()
        self.assertEqual(config.recognition.language, "zh-CN")


def run_tests():
    """运行所有测试"""
    # 创建测试套件
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # 添加测试类
    suite.addTests(loader.loadTestsFromTestCase(TestVoiceRecognitionSkill))
    suite.addTests(loader.loadTestsFromTestCase(TestAudioProcessor))
    suite.addTests(loader.loadTestsFromTestCase(TestConfiguration))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


def main():
    """主函数"""
    print("🧪 语音识别技能测试")
    print("=" * 50)
    
    try:
        # 运行测试
        success = run_tests()
        
        if success:
            print("\n✅ 所有测试通过！")
            print("🎊 语音识别技能功能正常！")
        else:
            print("\n❌ 部分测试失败！")
            print("🔧 请检查代码实现！")
        
        return success
        
    except Exception as e:
        print(f"❌ 测试执行失败: {str(e)}")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)