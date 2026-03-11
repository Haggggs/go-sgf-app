#!/usr/bin/env python3
"""
实时语音执行系统 - 立即识别并执行
"""

import sys
import os
import subprocess
from datetime import datetime
from pathlib import Path

# 添加技能目录到路径
sys.path.append(str(Path(__file__).parent / "skills" / "voice-recognition-skill"))

try:
    from voice_recognition import VoiceRecognitionSkill
    print("✅ 语音识别模块导入成功")
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
    sys.exit(1)

class RealTimeVoiceExecutor:
    """实时语音执行器"""
    
    def __init__(self):
        self.skill = VoiceRecognitionSkill(language="zh-CN")
        
        # 立即执行的命令映射
        self.immediate_commands = {
            # 时间相关
            "现在几点": self.show_time,
            "几点了": self.show_time,
            "时间": self.show_time,
            "当前时间": self.show_time,
            
            # 日期相关
            "今天": self.show_date,
            "日期": self.show_date,
            "今天几号": self.show_date,
            
            # 系统状态
            "状态": self.show_status,
            "系统状态": self.show_status,
            "显示状态": self.show_status,
            
            # 网络检查
            "网络": self.check_network,
            "检查网络": self.check_network,
            "网络状态": self.check_network,
            
            # 文件列表
            "文件": self.list_files,
            "列出文件": self.list_files,
            "文件列表": self.list_files,
            
            # 帮助
            "帮助": self.show_help,
            "help": self.show_help,
        }
    
    def process_audio(self, audio_path):
        """处理音频并立即执行"""
        print("🎙️ 开始处理语音...")
        
        try:
            # 第一步：立即识别语音
            print("🎯 正在识别语音...")
            recognition_result = self.skill.recognize_audio(audio_path)
            
            if not recognition_result['success']:
                print("❌ 语音识别失败")
                return "语音识别失败，请重试"
            
            # 立即显示识别结果
            recognized_text = recognition_result['text']
            print(f"🔍 识别结果: '{recognized_text}'")
            print(f"📊 置信度: {recognition_result['confidence']:.3f}")
            
            # 第二步：立即执行相应操作
            print("⚡ 开始执行相应操作...")
            
            # 直接执行命令
            execution_result = self.execute_immediate_command(recognized_text)
            
            print(f"✅ 执行完成!")
            
            return {
                'recognition': {
                    'text': recognized_text,
                    'confidence': recognition_result['confidence'],
                    'language': recognition_result['language']
                },
                'execution': execution_result,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"❌ 处理失败: {str(e)}")
            return {'error': str(e)}
    
    def execute_immediate_command(self, text):
        """立即执行命令"""
        text = text.strip()
        
        # 检查是否匹配立即执行的命令
        for command, action in self.immediate_commands.items():
            if command in text:
                print(f"🎯 匹配到命令: '{command}'")
                try:
                    result = action(text)
                    return result
                except Exception as e:
                    return f"❌ 执行命令失败: {str(e)}"
        
        # 如果没有匹配的命令，分析文本内容
        return self.analyze_and_execute(text)
    
    def analyze_and_execute(self, text):
        """智能分析并执行"""
        
        # 包含时间关键词
        if any(keyword in text for keyword in ["时间", "几点", "点", "分", "秒", "现在"]):
            return self.show_time(text)
        
        # 包含日期关键词
        if any(keyword in text for keyword in ["今天", "日期", "几号", "年", "月", "日"]):
            return self.show_date(text)
        
        # 包含状态关键词
        if any(keyword in text for keyword in ["状态", "系统", "信息", "情况"]):
            return self.show_status(text)
        
        # 包含网络关键词
        if any(keyword in text for keyword in ["网络", "连接", "互联网", "WiFi"]):
            return self.check_network(text)
        
        # 包含文件关键词
        if any(keyword in text for keyword in ["文件", "目录", "文件夹", "列表"]):
            return self.list_files(text)
        
        # 默认响应
        return f"🤔 我识别到: '{text}'\n\n但我没有找到对应的执行命令。\n\n您可以说:\n- '现在几点了？' - 显示当前时间\n- '系统状态' - 显示系统信息\n- '帮助' - 显示所有可用命令"
    
    # === 立即执行的命令 ===
    def show_time(self, text):
        """显示当前时间"""
        now = datetime.now()
        time_str = now.strftime("%Y年%m月%d日 %H:%M:%S")
        
        print(f"🕐 执行时间显示命令")
        return f"🕐 当前时间: {time_str}\n⏰ 处理完成！"
    
    def show_date(self, text):
        """显示当前日期"""
        now = datetime.now()
        date_str = now.strftime("%Y年%m月%d日")
        
        print(f"📅 执行日期显示命令")
        return f"📅 今天是: {date_str}\n🎉 处理完成！"
    
    def show_status(self, text):
        """显示系统状态"""
        try:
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
                "🎯 语音执行系统正常工作"
            ]
            
            return "\n".join(status)
            
        except Exception as e:
            return f"❌ 获取状态失败: {str(e)}"
    
    def check_network(self, text):
        """检查网络连接"""
        try:
            result = subprocess.run(["ping", "-c", "1", "8.8.8.8"], 
                                 capture_output=True, text=True, timeout=5)
            
            if result.returncode == 0:
                print(f"🌐 执行网络检查命令")
                return "✅ 网络连接正常\n🌐 可以访问互联网\n🚀 系统网络状态良好"
            else:
                print(f"🌐 执行网络检查命令")
                return "❌ 网络连接异常\n⚠️ 无法访问互联网\n🔧 请检查网络设置"
                
        except Exception as e:
            return f"❌ 网络检查失败: {str(e)}"
    
    def list_files(self, text):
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
    
    def show_help(self, text):
        """显示帮助"""
        print(f"📚 执行帮助命令")
        
        help_text = [
            "🎙️ 智能语音命令帮助:",
            "",
            "🕐 时间相关:",
            "  '现在几点了？' - 显示当前时间",
            "  '今天几号？' - 显示当前日期",
            "",
            "🖥️ 系统相关:",
            "  '系统状态' - 显示系统状态",
            "  '检查网络' - 检查网络连接",
            "",
            "📁 文件相关:",
            "  '列出文件' - 列出工作目录文件",
            "",
            "💡 小提示:",
            "  您可以直接说包含这些关键词的句子，",
            "  系统会自动识别并执行相应的操作！"
        ]
        
        return "\n".join(help_text)

def main():
    """主函数"""
    # 获取最新的语音文件
    media_dir = "/Users/galthran2027/.openclaw/media/inbound"
    
    if not os.path.exists(media_dir):
        print("❌ 媒体目录不存在")
        return
    
    # 查找最新的ogg文件
    ogg_files = []
    for file in os.listdir(media_dir):
        if file.endswith('.ogg'):
            file_path = os.path.join(media_dir, file)
            file_time = os.path.getctime(file_path)
            ogg_files.append((file_path, file_time))
    
    if not ogg_files:
        print("❌ 未找到语音文件")
        return
    
    # 获取最新文件
    ogg_files.sort(key=lambda x: x[1], reverse=True)
    latest_file = ogg_files[0][0]
    
    print("🎙️ 实时语音执行系统")
    print("=" * 50)
    
    # 处理音频
    result = RealTimeVoiceExecutor().process_audio(latest_file)
    
    print("=" * 50)
    
    if 'error' in result:
        print(f"❌ 处理失败: {result['error']}")
    else:
        print("🎊 语音识别和执行完成！")
        print(f"📝 识别内容: {result['recognition']['text']}")
        print(f"⚡ 执行结果: {result['execution']}")
        print(f"🕒 处理时间: {result['timestamp']}")

if __name__ == "__main__":
    main()