"""
处理语音输入文件
"""

import sys
import os
import time
from pathlib import Path

# 添加系统路径
sys.path.append(str(Path(__file__).parent))

try:
    from complete_voice_interaction_system import CompleteVoiceInteractionSystem
    
    print("🎙️ 正在处理您的语音输入...")
    
    # 创建语音交互系统实例
    system = CompleteVoiceInteractionSystem({
        "enable_voice_monitor": False,  # 这里我们直接处理文件，不需要监听
        "auto_execute": True,
        "show_recognition_details": True
    })
    
    # 手动设置语音识别语言为中文
    system.voice_skill.config["language"] = "zh"
    
    # 获取语音文件路径
    audio_file = "/Users/galthran2027/.openclaw/media/inbound/5f8b670a-1289-489d-8f05-9ec9e95de40a.ogg"
    
    if not os.path.exists(audio_file):
        print(f"❌ 语音文件不存在: {audio_file}")
    else:
        print(f"📁 处理语音文件: {Path(audio_file).name}")
        
        # 处理语音文件
        result = system.process_audio_file(audio_file)
        
        print(f"\n🎯 处理结果:")
        print("=" * 50)
        
        if result["success"]:
            print(f"✅ 处理成功!")
            print(f"🎙️ 识别文本: '{result['recognized_text']}'")
            print(f"📊 识别置信度: {result['confidence']:.3f}")
            print(f"🌐 识别语言: {result['language']}")
            print(f"⏱️ 识别时间: {result['recognition_time']:.3f}秒")
            print(f"⚡ 总处理时间: {result['total_time']:.3f}秒")
            print(f"🧠 执行类型: {result['execution_result']['type']}")
            
            print(f"\n💬 执行结果:")
            for line in result['execution_result']['message'].split('\n'):
                print(f"   {line}")
                
            # 更新统计信息
            stats = result['stats']
            print(f"\n📊 统计信息:")
            print(f"   - 总处理数: {stats['total_processed']}")
            print(f"   - 成功识别: {stats['successful_recognitions']}")
            print(f"   - 成功执行: {stats['successful_executions']}")
            print(f"   - 平均响应: {stats['average_response_time']:.3f}秒")
            
        else:
            print(f"❌ 处理失败: {result['error']}")
        
        print("=" * 50)
        print(f"🎊 语音交互系统处理完成！")
        
        # 停止系统
        system.stop_voice_monitoring()
        print(f"🔍 系统已停止")

except Exception as e:
    print(f"❌ 处理失败: {str(e)}")
    import traceback
    traceback.print_exc()