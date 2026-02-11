"""
Real Voice Recognition Skill Tests

单元测试和功能测试
"""

import os
import sys
import tempfile
import unittest
from pathlib import Path

# 添加技能到路径
sys.path.append(str(Path(__file__).parent.parent))

from real_voice_recognition import RealVoiceRecognitionSkill
from audio_processor import AudioProcessor

class TestRealVoiceRecognitionSkill(unittest.TestCase):
    """测试实时语音识别技能"""
    
    def setUp(self):
        """测试前设置"""
        self.skill = RealVoiceRecognitionSkill(model_name="tiny")
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """测试后清理"""
        # 清理临时文件
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_skill_initialization(self):
        """测试技能初始化"""
        self.assertIsNotNone(self.skill)
        self.assertEqual(self.skill.config["model_name"], "tiny")
        self.assertEqual(self.skill.config["language"], "auto")
        self.assertEqual(self.skill.config["device"], "cpu")
        self.assertFalse(self.skill.is_loaded)
    
    def test_skill_info(self):
        """测试技能信息"""
        info = self.skill.get_model_info()
        self.assertIsInstance(info, dict)
        self.assertIn("name", info)
        self.assertIn("version", info)
        self.assertIn("model_name", info)
        self.assertEqual(info["model_name"], "tiny")
    
    def test_language_switching(self):
        """测试语言切换"""
        # 切换到中文
        self.skill.set_language("zh")
        self.assertEqual(self.skill.config["language"], "zh")
        
        # 切换到英文
        self.skill.set_language("en")
        self.assertEqual(self.skill.config["language"], "en")
        
        # 切换到自动检测
        self.skill.set_language("auto")
        self.assertEqual(self.skill.config["language"], "auto")
    
    def test_model_switching(self):
        """测试模型切换"""
        # 切换到base模型
        self.skill.set_model("base")
        self.assertEqual(self.skill.config["model_name"], "base")
        
        # 切换到small模型
        self.skill.set_model("small")
        self.assertEqual(self.skill.config["model_name"], "small")
    
    def test_invalid_language(self):
        """测试无效语言"""
        with self.assertRaises(ValueError):
            self.skill.set_language("invalid_lang")
    
    def test_invalid_model(self):
        """测试无效模型"""
        with self.assertRaises(ValueError):
            self.skill.set_model("invalid_model")
    
    def test_config_validation(self):
        """测试配置验证"""
        # 有效配置
        valid_config = {
            "model_name": "tiny",
            "language": "auto",
            "device": "cpu",
            "fp16": False,
            "verbose": False,
            "temperature": 0.0
        }
        skill = RealVoiceRecognitionSkill(valid_config)
        self.assertEqual(skill.config["model_name"], "tiny")
        
        # 无效配置
        with self.assertRaises(ValueError):
            invalid_config = {"model_name": "invalid_model"}
            RealVoiceRecognitionSkill(invalid_config)

class TestAudioProcessor(unittest.TestCase):
    """测试音频处理器"""
    
    def setUp(self):
        """测试前设置"""
        self.processor = AudioProcessor()
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """测试后清理"""
        # 清理临时文件
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_processor_initialization(self):
        """测试处理器初始化"""
        self.assertIsNotNone(self.processor)
        self.assertEqual(self.processor.target_format, "wav")
        self.assertEqual(self.processor.target_sample_rate, 16000)
        self.assertEqual(self.processor.target_channels, 1)
        self.assertIn(".ogg", self.processor.supported_formats)
    
    def test_audio_validation(self):
        """测试音频验证"""
        # 测试文件不存在的情况
        self.assertFalse(self.processor.validate_audio("/path/to/nonexistent.ogg"))
        
        # 这里可以添加更多音频文件测试

def run_unit_tests():
    """运行单元测试"""
    print("🧪 运行单元测试")
    print("=" * 30)
    
    # 创建测试套件
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # 添加测试类
    suite.addTests(loader.loadTestsFromTestCase(TestRealVoiceRecognitionSkill))
    suite.addTests(loader.loadTestsFromTestCase(TestAudioProcessor))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    if result.wasSuccessful():
        print("✅ 所有单元测试通过")
    else:
        print(f"❌ 测试失败: {len(result.failures)} 个失败, {len(result.errors)} 个错误")
        
        for test, traceback in result.failures:
            print(f"失败: {test}")
            print(traceback)
        
        for test, traceback in result.errors:
            print(f"错误: {test}")
            print(traceback)

def run_integration_tests():
    """运行集成测试"""
    print("🧪 运行集成测试")
    print("=" * 30)
    
    try:
        # 查找现有的音频文件进行测试
        media_dir = "/Users/galthran2027/.openclaw/media/inbound"
        test_file = None
        
        if os.path.exists(media_dir):
            for file in os.listdir(media_dir):
                if file.endswith(('.ogg', '.mp3', '.wav')):
                    test_file = os.path.join(media_dir, file)
                    break
        
        if test_file:
            print(f"✅ 使用现有测试音频文件: {test_file}")
            
            # 测试语音识别
            skill = RealVoiceRecognitionSkill(model_name="tiny")
            result = skill.recognize_audio(test_file)
            
            print(f"识别结果:")
            print(f"   成功: {result['success']}")
            if result['success']:
                print(f"   文本: {result['text']}")
                print(f"   语言: {result['language']}")
                print(f"   置信度: {result['confidence']:.3f}")
                print(f"   处理时间: {result.get('processing_time', 0):.2f}秒")
            else:
                print(f"   错误: {result['error']}")
        else:
            print("❌ 未找到可用的测试音频文件")
        
        print("✅ 集成测试完成")
        
    except Exception as e:
        print(f"❌ 集成测试失败: {str(e)}")
        import traceback
        traceback.print_exc()

def run_performance_tests():
    """运行性能测试"""
    print("⚡ 运行性能测试")
    print("=" * 30)
    
    try:
        # 查找现有的音频文件进行测试
        media_dir = "/Users/galthran2027/.openclaw/media/inbound"
        test_file = None
        
        if os.path.exists(media_dir):
            for file in os.listdir(media_dir):
                if file.endswith(('.ogg', '.mp3', '.wav')):
                    test_file = os.path.join(media_dir, file)
                    break
        
        if test_file:
            print(f"✅ 使用现有测试音频文件: {test_file}")
            
            # 测试不同模型的性能
            models = ["tiny", "base"]
            
            for model_name in models:
                print(f"\n--- 测试模型: {model_name} ---")
                
                skill = RealVoiceRecognitionSkill(model_name=model_name)
                
                import time
                start_time = time.time()
                
                # 执行识别
                result = skill.recognize_audio(test_file)
                
                end_time = time.time()
                processing_time = end_time - start_time
                
                print(f"处理时间: {processing_time:.2f}秒")
                print(f"识别结果: {result['success']}")
                if result['success']:
                    print(f"识别文本: {result['text']}")
                
                # 清理模型（释放内存）
                skill.model = None
                skill.is_loaded = False
            
        print("✅ 性能测试完成")
        
    except Exception as e:
        print(f"❌ 性能测试失败: {str(e)}")
        import traceback
        traceback.print_exc()

def run_all_tests():
    """运行所有测试"""
    print("🧪 实时语音识别技能 - 完整测试套件")
    print("=" * 60)
    
    # 运行单元测试
    run_unit_tests()
    
    print()
    
    # 运行集成测试
    run_integration_tests()
    
    print()
    
    # 运行性能测试
    run_performance_tests()
    
    print("\n" + "=" * 60)
    print("🎯 所有测试完成")

if __name__ == "__main__":
    run_all_tests()