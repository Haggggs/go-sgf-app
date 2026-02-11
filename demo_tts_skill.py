"""
TTS技能演示脚本
"""

import sys
from pathlib import Path

# 添加技能路径
tts_skill_path = str(Path(__file__).parent.parent / "tts-skill")
sys.path.append(tts_skill_path)

try:
    from __init__ import TTSSkill
    
    def demo_tts_skill():
        """演示TTS技能"""
        print("🎙️ TTS (Text-to-Speech) 技能演示")
        print("=" * 50)
        
        # 创建TTS技能实例
        tts_skill = TTSSkill()
        
        # 获取技能信息
        skill_info = tts_skill.get_skill_info()
        print(f"📊 技能名称: {skill_info['name']}")
        print(f"📊 技能版本: {skill_info['version']}")
        print(f"🎭 声音类型: {len(skill_info['available_voices'])} 种")
        print(f"🌐 语言支持: {len(skill_info['available_languages'])} 种")
        print(f"📁 输出格式: {skill_info['supported_formats']}")
        
        print(f"\n🎮 演示功能:")
        
        # 1. 基本文本转语音
        print("\n1. 基本文本转语音...")
        result = tts_skill.text_to_speech(
            "您好！我是TTS技能，很高兴为您服务！",
            voice="default",
            language="zh",
            rate=1.0
        )
        
        if result["success"]:
            print(f"✅ 转换成功!")
            print(f"📁 输出文件: {result['filename']}")
            print(f"📏 文件大小: {result['size']} 字节")
            print(f"⏱️ 处理时间: {result['processing_time']:.3f}秒")
            print(f"🎵 播放状态: {'已播放' if result['played'] else '未播放'}")
        else:
            print(f"❌ 转换失败: {result['error']}")
        
        # 2. 不同语言测试
        print("\n2. 多语言支持测试...")
        test_texts = {
            "zh": "你好，世界！",
            "en": "Hello, world!",
            "ja": "こんにちは、世界！",
        }
        
        for lang, text in test_texts.items():
            result = tts_skill.text_to_speech(
                text,
                language=lang,
                voice="default"
            )
            
            if result["success"]:
                print(f"✅ {lang}: {text}")
                print(f"   文件: {result['filename']}")
            else:
                print(f"❌ {lang}: 转换失败 - {result['error']}")
        
        # 3. 语速调节测试
        print("\n3. 语速调节测试...")
        test_rates = [0.5, 1.0, 1.5]
        
        for rate in test_rates:
            result = tts_skill.text_to_speech(
                f"这是{rate}倍语速的测试语音。",
                rate=rate
            )
            
            if result["success"]:
                print(f"✅ {rate}x语速: {result['filename']}")
            else:
                print(f"❌ {rate}x语速: {result['error']}")
        
        # 4. 可用声音列表
        print("\n4. 可用声音列表:")
        voices_result = tts_skill.list_voices()
        
        if voices_result["success"]:
            current_voice = voices_result["current_voice"]
            print(f"当前声音: {current_voice}")
            print(f"可用声音:")
            for voice, desc in voices_result["voices"].items():
                marker = "✓" if voice == current_voice else " "
                print(f"   {marker} {voice}: {desc}")
        
        # 5. 可用语言列表
        print("\n5. 可用语言列表:")
        languages_result = tts_skill.list_languages()
        
        if languages_result["success"]:
            current_lang = languages_result["current_language"]
            print(f"当前语言: {current_lang}")
            print(f"可用语言:")
            for lang, desc in languages_result["languages"].items():
                marker = "✓" if lang == current_lang else " "
                print(f"   {marker} {lang}: {desc}")
        
        # 6. 设置测试
        print("\n6. 设置功能测试...")
        
        # 设置声音
        voice_result = tts_skill.set_voice("default")
        print(f"设置声音: {voice_result.get('message', voice_result.get('error'))}")
        
        # 设置语言
        lang_result = tts_skill.set_language("zh")
        print(f"设置语言: {lang_result.get('message', lang_result.get('error'))}")
        
        # 调节语速
        speed_result = tts_skill.adjust_speed(1.2)
        print(f"调节语速: {speed_result.get('message', speed_result.get('error'))}")
        
        # 7. 创建语音消息
        print("\n7. 创建语音消息...")
        message_result = tts_skill.create_voice_message(
            "这是一条语音消息，专门为您创建的！"
        )
        
        if message_result["success"]:
            print(f"✅ 语音消息创建成功!")
            print(f"📁 文件名: {message_result['filename']}")
            print(f"📏 文件大小: {message_result['size']} 字节")
        else:
            print(f"❌ 创建失败: {message_result['error']}")
        
        print("\n" + "=" * 50)
        print("🎊 TTS技能演示完成！")
        print("\n💡 主要功能:")
        print("   • 文本转语音 (mp3/wav/ogg)")
        print("   • 多声音支持 (男声/女声/童声等)")
        print("   • 多语言支持 (中文/英文/日文等)")
        print("   • 语速调节 (0.5x-2.0x)")
        print("   • 音量控制")
        print("   • 自动播放")
        print("   • 文件导出")
        print("   • 消息创建")
        
        print(f"\n📊 文件输出位置: {tts_skill.output_dir}")
        
        return tts_skill
    
    if __name__ == "__main__":
        try:
            tts = demo_tts_skill()
            print(f"\n✅ TTS技能演示成功完成！")
        except Exception as e:
            print(f"❌ 演示失败: {str(e)}")
            import traceback
            traceback.print_exc()

except ImportError as e:
    print(f"❌ 导入失败: {e}")
    print("💡 请确保TTS技能已正确安装")