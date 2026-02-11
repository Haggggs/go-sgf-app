"""
ASR技能演示脚本
"""

import sys
from pathlib import Path

# 添加技能路径
sys.path.append(str(Path(__file__).parent.parent / "asr-skill"))

try:
    from __init__ import AdvancedASRSkill
    
    def demo_asr_skill():
        """演示ASR技能"""
        print("🎙️ ASR (Automatic Speech Recognition) 技能演示")
        print("=" * 60)
        
        # 创建ASR技能实例
        asr_skill = AdvancedASRSkill()
        
        # 获取技能信息
        skill_info = asr_skill.get_skill_info()
        print(f"📊 技能名称: {skill_info['name']}")
        print(f"📊 技能版本: {skill_info['version']}")
        print(f"🔧 支持引擎: {len(skill_info['available_engines'])} 种")
        print(f"🌐 支持语言: {len(skill_info['supported_languages'])} 种")
        
        print(f"\n🎮 演示功能:")
        
        # 1. 列出可用引擎
        print("\n1. 可用识别引擎:")
        engines_result = asr_skill.list_engines()
        
        if engines_result["success"]:
            for engine_name, engine_info in engines_result["engines"].items():
                status_marker = "✅" if engine_info["status"] == "available" else "❌"
                primary_marker = " [主]" if engine_name == engines_result["primary_engine"] else ""
                fallback_marker = " [备]" if engine_name == engines_result["fallback_engine"] else ""
                print(f"   {status_marker} {engine_name}{primary_marker}{fallback_marker}: {engine_info['description']}")
        
        # 2. 列出支持的语言
        print("\n2. 支持的语言:")
        for lang, desc in asr_skill.supported_languages.items():
            current_marker = " ✓" if lang == asr_skill.config["language"] else ""
            print(f"   {lang}{current_marker}: {desc}")
        
        # 3. 列出支持的音频格式
        print("\n3. 支持的音频格式:")
        formats_result = asr_skill.get_supported_formats()
        
        if formats_result["success"]:
            for fmt in formats_result["formats"]:
                print(f"   {fmt}")
        
        # 4. 模拟音频识别演示
        print("\n4. 模拟音频识别演示:")
        
        # 创建测试音频文件路径
        test_audio_files = [
            "/Users/galthran2027/.openclaw/media/inbound/9456c584-af9b-40f8-b546-a30008f860cf.ogg",
            "/Users/galthran2027/.openclaw/media/inbound/5f8b670a-1289-489d-8f05-9ec9e95de40a.ogg"
        ]
        
        processed_files = 0
        for audio_file in test_audio_files:
            if Path(audio_file).exists():
                print(f"\n🎯 处理文件: {Path(audio_file).name}")
                
                # 识别音频
                result = asr_skill.recognize_audio(
                    audio_file,
                    language="zh",
                    engine="whisper"
                )
                
                if result["success"]:
                    print(f"✅ 识别成功")
                    print(f"📝 文本内容: '{result['text']}'")
                    print(f"📊 置信度: {result['confidence']:.3f}")
                    print(f"🌐 识别语言: {result['language']}")
                    print(f"⏱️ 处理时间: {result['processing_time']:.3f}秒")
                    print(f"🔧 使用引擎: {result['engine']}")
                else:
                    print(f"❌ 识别失败: {result['error']}")
                
                processed_files += 1
            else:
                print(f"⚠️ 测试文件不存在: {audio_file}")
        
        # 5. 批量处理演示
        if processed_files > 0:
            print(f"\n5. 批量处理演示:")
            batch_result = asr_skill.batch_recognize(test_audio_files[:processed_files])
            
            if batch_result["success"]:
                print(f"✅ 批量处理完成")
                print(f"📊 处理文件: {batch_result['total_files']}")
                print(f"🎯 成功数量: {batch_result['successful_count']}")
                print(f"❌ 失败数量: {batch_result['failed_count']}")
                print(f"📈 成功率: {batch_result['success_rate']:.1%}")
                print(f"⏱️ 总耗时: {batch_result['processing_time']:.3f}秒")
            else:
                print(f"❌ 批量处理失败: {batch_result['error']}")
        
        # 6. 实时识别演示
        print(f"\n6. 实时识别演示:")
        print(f"🎯 启动实时语音识别...")
        
        # 启动实时识别
        asr_skill.start_realtime_recognition()
        
        # 模拟运行一段时间
        print(f"⏳ 监控音频目录...")
        for i in range(3):
            time.sleep(1)
            print(f"   第{i+1}秒监控中...")
            
            # 检查是否有新结果
            results = asr_skill.get_recognition_results()
            if results:
                for result in results:
                    print(f"   🎙️ 新识别结果: '{result['text']}'")
        
        # 停止实时识别
        asr_skill.stop_realtime_recognition()
        print(f"🛑 实时识别已停止")
        
        # 7. 配置演示
        print(f"\n7. 配置功能演示:")
        
        # 设置引擎
        engine_result = asr_skill.set_engine("whisper")
        print(f"设置引擎: {engine_result.get('message', engine_result.get('error'))}")
        
        # 设置语言
        lang_result = asr_skill.set_language("zh")
        print(f"设置语言: {lang_result.get('message', lang_result.get('error'))}")
        
        # 8. 统计信息
        print(f"\n8. 识别统计:")
        stats_result = asr_skill.get_recognition_stats()
        
        if stats_result["success"]:
            for key, value in stats_result.items():
                if key != "success":
                    print(f"   {key}: {value}")
        
        print(f"\n" + "=" * 60)
        print("🎊 ASR技能演示完成！")
        print("\n💡 主要功能:")
        print("   • 多引擎语音识别 (Whisper、系统等)")
        print("   • 实时语音监听和处理")
        print("   • 批量音频文件处理")
        print("   • 多语言支持 (中文、英文等)")
        print("   • 置信度评估")
        print("   • 引擎故障自动切换")
        print("   • 结果导出和统计")
        
        return asr_skill
    
    if __name__ == "__main__":
        import time
        
        try:
            asr = demo_asr_skill()
            print(f"\n✅ ASR技能演示成功完成！")
        except Exception as e:
            print(f"❌ 演示失败: {str(e)}")
            import traceback
            traceback.print_exc()

except ImportError as e:
    print(f"❌ 导入失败: {e}")
    print("💡 请确保ASR技能已正确安装")