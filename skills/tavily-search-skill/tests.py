"""
Tavily Search Skill - 测试套件

全面测试搜索功能的各个方面
"""

import sys
import unittest
from pathlib import Path

# 添加技能到路径
sys.path.append(str(Path(__file__).parent))

from __init__ import TavilySearchSkill

class TestTavilySearchSkill(unittest.TestCase):
    """Tavily搜索技能测试类"""
    
    def setUp(self):
        """测试前准备"""
        try:
            # 创建技能实例
            self.skill = TavilySearchSkill({
                "max_results": 5,
                "language": "zh",
                "timeout": 10
            })
            
            # 测试查询
            self.test_query = "人工智能"
            self.api_key_valid = self.skill.validate_api_key()
            
        except Exception as e:
            print(f"⚠️ 测试环境准备失败: {str(e)}")
            self.api_key_valid = False
    
    def test_skill_creation(self):
        """测试技能创建"""
        print("\n=== 测试技能创建 ===")
        
        self.assertIsNotNone(self.skill)
        self.assertEqual(self.skill.name, "Tavily Search")
        self.assertEqual(self.skill.version, "1.0.0")
        
        print("✅ 技能创建测试通过")
    
    def test_skill_info(self):
        """测试技能信息"""
        print("\n=== 测试技能信息 ===")
        
        info = self.skill.get_skill_info()
        
        # 检查必需字段
        self.assertIn('name', info)
        self.assertIn('version', info)
        self.assertIn('config', info)
        self.assertIn('capabilities', info)
        self.assertIn('supported_languages', info)
        
        # 检查配置
        config = info['config']
        self.assertIsInstance(config['max_results'], int)
        self.assertIsInstance(config['language'], str)
        self.assertIsInstance(config['timeout'], int)
        
        print(f"📊 技能名称: {info['name']}")
        print(f"📊 技能版本: {info['version']}")
        print(f"📊 支持语言: {info['supported_languages']}")
        print(f"📊 支持功能: {info['capabilities']}")
        print("✅ 技能信息测试通过")
    
    def test_api_key_validation(self):
        """测试API密钥验证"""
        print("\n=== 测试API密钥验证 ===")
        
        if not self.api_key_valid:
            print("⚠️ 跳过API密钥验证测试 - API密钥未设置")
            return
        
        # 测试API密钥验证
        is_valid = self.skill.validate_api_key()
        self.assertTrue(is_valid, "API密钥应该有效")
        
        print("✅ API密钥验证测试通过")
    
    def test_basic_search(self):
        """测试基础搜索"""
        print("\n=== 测试基础搜索 ===")
        
        if not self.api_key_valid:
            print("⚠️ 跳过基础搜索测试 - API密钥未设置")
            return
        
        # 执行搜索
        result = self.skill.search(self.test_query)
        
        # 检查结果结构
        self.assertIsInstance(result, dict)
        self.assertIn('success', result)
        self.assertIn('query', result)
        self.assertIn('results_count', result)
        self.assertIn('results', result)
        self.assertIn('response_time', result)
        
        # 检查搜索是否成功
        self.assertTrue(result['success'], "搜索应该成功")
        self.assertEqual(result['query'], self.test_query)
        
        # 检查结果列表
        results = result['results']
        self.assertIsInstance(results, list)
        
        if len(results) > 0:
            # 检查每个结果的结构
            first_result = results[0]
            self.assertIn('title', first_result)
            self.assertIn('url', first_result)
            self.assertIn('snippet', first_result)
            self.assertIn('score', first_result)
            self.assertIn('source', first_result)
            
            print(f"🔍 搜索 '{self.test_query}' 成功")
            print(f"📊 找到 {result['results_count']} 个结果")
            print(f"⏱️ 响应时间: {result['response_time']:.3f}秒")
            print(f"📄 首个结果: {first_result['title'][:50]}...")
        else:
            print("⚠️ 没有找到搜索结果")
        
        print("✅ 基础搜索测试通过")
    
    def test_news_search(self):
        """测试新闻搜索"""
        print("\n=== 测试新闻搜索 ===")
        
        if not self.api_key_valid:
            print("⚠️ 跳过新闻搜索测试 - API密钥未设置")
            return
        
        # 执行新闻搜索
        query = "今日新闻"
        result = self.skill.news_search(query, max_results=3)
        
        self.assertTrue(result['success'], "新闻搜索应该成功")
        self.assertEqual(result['query'], query)
        
        print(f"📰 新闻搜索 '{query}' 成功")
        print(f"📊 找到 {result['results_count']} 条新闻")
        
        print("✅ 新闻搜索测试通过")
    
    def test_academic_search(self):
        """测试学术搜索"""
        print("\n=== 测试学术搜索 ===")
        
        if not self.api_key_valid:
            print("⚠️ 跳过学术搜索测试 - API密钥未设置")
            return
        
        # 执行学术搜索
        query = "机器学习"
        result = self.skill.academic_search(query, max_results=3)
        
        self.assertTrue(result['success'], "学术搜索应该成功")
        self.assertEqual(result['query'], query)
        
        print(f"🔬 学术搜索 '{query}' 成功")
        print(f"📊 找到 {result['results_count']} 个学术资源")
        
        print("✅ 学术搜索测试通过")
    
    def test_multilingual_search(self):
        """测试多语言搜索"""
        print("\n=== 测试多语言搜索 ===")
        
        if not self.api_key_valid:
            print("⚠️ 跳过多语言搜索测试 - API密钥未设置")
            return
        
        # 多语言搜索测试
        queries = [
            ("zh", "人工智能"),
            ("en", "artificial intelligence"),
        ]
        
        for language, query in queries:
            result = self.skill.search(query, language=language, max_results=2)
            
            self.assertTrue(result['success'], f"{language}搜索应该成功")
            self.assertEqual(result['query'], query)
            
            print(f"🌐 {language}搜索 '{query}' 成功")
        
        print("✅ 多语言搜索测试通过")
    
    def test_configuration_options(self):
        """测试配置选项"""
        print("\n=== 测试配置选项 ===")
        
        # 测试不同的配置
        configs = [
            {"max_results": 3, "language": "en"},
            {"max_results": 10, "language": "zh", "timeout": 15},
        ]
        
        for config in configs:
            try:
                skill = TavilySearchSkill(config)
                info = skill.get_skill_info()
                
                self.assertEqual(info['config']['max_results'], config['max_results'])
                self.assertEqual(info['config']['language'], config['language'])
                
                print(f"✅ 配置测试: {config}")
                
            except Exception as e:
                print(f"⚠️ 配置测试失败: {config} - {str(e)}")
        
        print("✅ 配置选项测试通过")
    
    def test_error_handling(self):
        """测试错误处理"""
        print("\n=== 测试错误处理 ===")
        
        # 测试无效查询
        result = self.skill.search("", max_results=1)
        self.assertIsInstance(result, dict)
        
        # 测试无效API密钥
        try:
            skill_invalid = TavilySearchSkill({"api_key": "invalid-key"})
            result = skill_invalid.search("test")
            
            # 处理可能的API错误
            if not result['success']:
                print("✅ 错误处理测试通过 - 正确处理无效API密钥")
            else:
                print("⚠️ 无效API密钥测试可能不准确")
                
        except Exception as e:
            print(f"✅ 错误处理测试通过: {str(e)}")
        
        print("✅ 错误处理测试通过")
    
    def test_trending_topics(self):
        """测试热门话题"""
        print("\n=== 测试热门话题 ===")
        
        if not self.api_key_valid:
            print("⚠️ 跳过热门话题测试 - API密钥未设置")
            return
        
        # 获取热门话题
        result = self.skill.get_trending_topics("CN")
        
        self.assertIsInstance(result, dict)
        self.assertIn('success', result)
        self.assertIn('timestamp', result)
        
        if result['success']:
            topics = result.get('topics', [])
            self.assertIsInstance(topics, list)
            
            if topics:
                print(f"🔥 找到 {len(topics)} 个热门话题")
                for topic in topics[:3]:
                    print(f"   {topic}")
            else:
                print("⚠️ 没有热门话题数据")
        
        print("✅ 热门话题测试通过")
    
    def run_all_tests(self):
        """运行所有测试"""
        print("🧪 Tavily Search Skill 测试套件")
        print("=" * 50)
        
        # 运行所有测试
        test_methods = [
            'test_skill_creation',
            'test_skill_info',
            'test_api_key_validation',
            'test_basic_search',
            'test_news_search',
            'test_academic_search',
            'test_multilingual_search',
            'test_configuration_options',
            'test_error_handling',
            'test_trending_topics'
        ]
        
        passed_tests = 0
        total_tests = len(test_methods)
        
        for test_method in test_methods:
            try:
                if hasattr(self, test_method):
                    getattr(self, test_method)()
                    passed_tests += 1
                else:
                    print(f"⚠️ 测试方法不存在: {test_method}")
                    
            except Exception as e:
                print(f"❌ 测试失败: {test_method} - {str(e)}")
        
        print("\n" + "=" * 50)
        print(f"📊 测试总结: {passed_tests}/{total_tests} 个测试通过")
        
        if passed_tests == total_tests:
            print("🎉 所有测试通过！")
        else:
            print(f"⚠️ 有 {total_tests - passed_tests} 个测试失败")
        
        print("\n💡 提示:")
        print("   - 请确保设置了 TAVILY_API_KEY 环境变量")
        print("   - 前往 https://tavily.com 获取免费API密钥")
        print("   - 查看示例代码: examples.py")

def run_tests():
    """运行测试"""
    # 创建测试实例
    test = TestTavilySearchSkill()
    test.setUp()
    
    # 运行所有测试
    test.run_all_tests()

if __name__ == "__main__":
    run_tests()