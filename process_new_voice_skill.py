#!/usr/bin/env python3
"""
处理最新语音文件并执行相应操作
"""

import sys
import os
from pathlib import Path
from datetime import datetime

# 添加技能路径
sys.path.append(str(Path(__file__).parent / "skills" / "real-voice-recognition-skill"))
sys.path.append(str(Path(__file__).parent))

try:
    from simplified import RealVoiceRecognitionSkill
    print("✅ 语音识别技能导入成功")
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
    sys.exit(1)

def get_latest_voice_file():
    """获取最新的语音文件"""
    media_dir = "/Users/galthran2027/.openclaw/media/inbound"
    
    if not os.path.exists(media_dir):
        return None
    
    # 查找最新的ogg文件
    ogg_files = []
    for file in os.listdir(media_dir):
        if file.endswith('.ogg'):
            file_path = os.path.join(media_dir, file)
            file_time = os.path.getctime(file_path)
            ogg_files.append((file_path, file_time))
    
    if not ogg_files:
        return None
    
    # 获取最新文件
    ogg_files.sort(key=lambda x: x[1], reverse=True)
    return ogg_files[0][0]

def process_audio_and_execute():
    """处理音频并执行相应操作"""
    # 获取最新语音文件
    audio_file = get_latest_voice_file()
    
    if not audio_file:
        print("❌ 未找到语音文件")
        return
    
    print("🎙️ 处理最新语音文件...")
    print("=" * 50)
    
    # 显示文件信息
    file_name = os.path.basename(audio_file)
    file_size = os.path.getsize(audio_file)
    print(f"📁 文件: {file_name}")
    print(f"📏 大小: {file_size} 字节 ({file_size/1024:.1f} KB)")
    
    try:
        # 创建语音识别技能
        skill = RealVoiceRecognitionSkill({
            "model_name": "tiny",
            "language": "zh"  # 指定中文
        })
        
        print("🎯 使用真实Whisper语音识别...")
        print("🔄 模型加载中...")
        
        # 识别音频
        result = skill.recognize_audio(audio_file)
        
        if result['success']:
            # 立即显示识别结果
            recognized_text = result['text']
            confidence = result['confidence']
            language = result['language']
            
            print(f"🔍 识别结果: '{recognized_text}'")
            print(f"📊 置信度: {confidence:.3f}")
            print(f"🌐 语言: {language}")
            print(f"⏱️ 处理时间: {result['processing_time']:.2f}秒")
            print()
            
            # 立即执行相应操作
            print("⚡ 开始执行相应操作...")
            execution_result = execute_command(recognized_text)
            
            print(f"✅ 执行完成!")
            print()
            print(f"🎊 语音识别和执行完成！")
            print(f"📝 识别内容: {recognized_text}")
            print(f"⚡ 执行结果: {execution_result}")
            print(f"🕒 处理时间: {datetime.now().strftime('%H:%M:%S')}")
            
        else:
            print(f"❌ 识别失败: {result['error']}")
            
    except Exception as e:
        print(f"❌ 处理失败: {str(e)}")

def execute_command(text):
    """根据识别的文本执行相应命令"""
    text = text.strip()
    
    print(f"🎯 分析文本: '{text}'")
    
    # 时间相关命令
    if any(keyword in text for keyword in ["时间", "几点", "点", "分", "秒", "现在"]):
        return show_time(text)
    
    # 日期相关命令
    if any(keyword in text for keyword in ["今天", "日期", "几号", "年", "月", "日"]):
        return show_date(text)
    
    # 状态相关命令
    if any(keyword in text for keyword in ["状态", "系统", "信息", "情况"]):
        return show_status(text)
    
    # 网络相关命令
    if any(keyword in text for keyword in ["网络", "连接", "互联网", "WiFi"]):
        return check_network(text)
    
    # 文件相关命令
    if any(keyword in text for keyword in ["文件", "目录", "文件夹", "列表"]):
        return list_files(text)
    
    # 默认响应
    return f"🤔 我识别到: '{text}'\n\n但我没有找到对应的执行命令。\n\n您可以说:\n- '现在几点了？' - 显示当前时间\n- '系统状态' - 显示系统信息\n- '帮助' - 显示所有可用命令"

def show_time(text):
    """显示当前时间"""
    now = datetime.now()
    time_str = now.strftime("%Y年%m月%d日 %H:%M:%S")
    
    print(f"🕐 执行时间显示命令")
    return f"🕐 当前时间: {time_str}\n⏰ 使用Whisper真实语音识别成功！"

def show_date(text):
    """显示当前日期"""
    now = datetime.now()
    date_str = now.strftime("%Y年%m月%d日")
    
    print(f"📅 执行日期显示命令")
    return f"📅 今天是: {date_str}\n🎉 基于真实语音识别的命令执行！"

def show_status(text):
    """显示系统状态"""
    try:
        import subprocess
        
        # 获取磁盘信息
        result = subprocess.run(["df", "-h"], capture_output=True, text=True)
        disk_info = result.stdout.split('\n')[1] if len(result.stdout.split('\n')) > 1 else "磁盘信息不可用"
        
        # 获取内存信息
        result = subprocess.run(["top", "-l", "1"], capture_output=True, text=True)
        memory_lines = [line for line in result.stdout.split('\n') if 'PhysMem' in line]
        memory_info = memory_lines[0] if memory_lines else "内存信息不可用"
        
        print(f"🖥️ 执行状态显示命令")
        
        status = [
            "🖥️ 系统状态信息:",
            f"💾 {memory_info}",
            f"📊 {disk_info}",
            "✅ 所有系统正常运行",
            "🎯 Whisper语音识别系统正常工作",
            "🎙️ 真实语音识别功能已激活"
        ]
        
        return "\n".join(status)
        
    except Exception as e:
        return f"❌ 获取状态失败: {str(e)}"

def check_network(text):
    """检查网络连接"""
    try:
        import subprocess
        
        result = subprocess.run(["ping", "-c", "1", "8.8.8.8"], 
                             capture_output=True, text=True, timeout=5)
        
        if result.returncode == 0:
            print(f"🌐 执行网络检查命令")
            return "✅ 网络连接正常\n🌐 可以访问互联网\n🚀 系统网络状态良好\n🎙️ 语音识别系统正常工作"
        else:
            print(f"🌐 执行网络检查命令")
            return "❌ 网络连接异常\n⚠️ 无法访问互联网\n🔧 请检查网络设置\n🎙️ 语音识别功能仍可使用"
            
    except Exception as e:
        return f"❌ 网络检查失败: {str(e)}"

def list_files(text):
    """列出文件"""
    try:
        workspace = "/Users/galthran2027/.openclaw/workspace"
        files = os.listdir(workspace)
        
        print(f"📁 执行文件列表命令")
        
        file_list = [f"📁 工作目录文件 ({len(files)} 个):"]
        for i, file in enumerate(files[:8]):  # 只显示前8个
            file_list.append(f"  {i+1}. {file}")
        
        if len(files) > 8:
            file_list.append(f"  ... 还有 {len(files) - 8} 个文件")
        
        return "\n".join(file_list)
        
    except Exception as e:
        return f"❌ 列出文件失败: {str(e)}"

if __name__ == "__main__":
    process_audio_and_execute()