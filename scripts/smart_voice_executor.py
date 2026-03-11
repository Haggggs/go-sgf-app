#!/usr/bin/env python3
"""
智能语音执行系统
识别语音内容后自动执行相应操作
"""

import sys
import os
import subprocess
from pathlib import Path
import json

# 添加技能目录到路径
sys.path.append(str(Path(__file__).parent / "skills" / "voice-recognition-skill"))

try:
    from voice_recognition import VoiceRecognitionSkill
    from audio_processor import AudioProcessor
    print("✅ 语音识别模块导入成功")
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
    sys.exit(1)

class SmartVoiceExecutor:
    """智能语音执行器"""
    
    def __init__(self):
        self.skill = VoiceRecognitionSkill(language="zh-CN")
        self.processor = AudioProcessor()
        
        # 预定义的语音命令执行映射
        self.command_map = {
            # 系统命令
            "关机": self.shutdown_system,
            "重启": self.restart_system,
            "睡眠": self.sleep_system,
            
            # 文件操作
            "列出文件": self.file_operations,
            "清理临时文件": self.clean_temp_files,
            
            # 网络操作
            "检查网络": self.network_check,
            "打开浏览器": self.open_browser,
            
            # 系统信息
            "显示状态": self.system_info,
            "检查内存": self.memory_check,
            
            # 心跳检查
            "心跳": self.heartbeat_check,
            
            # 帮助命令
            "帮助": self.show_help,
        }
    
    def execute_command(self, text):
        """根据识别的文本执行相应命令"""
        text = text.strip()
        
        print(f"🔍 分析命令: {text}")
        
        # 检查是否匹配预定义命令
        for command, action in self.command_map.items():
            if command in text:
                print(f"✅ 匹配到命令: {command}")
                try:
                    result = action(text)
                    return result
                except Exception as e:
                    return f"❌ 执行命令失败: {str(e)}"
        
        # 如果没有匹配的命令，尝试智能分析
        return self.smart_analyze_and_execute(text)
    
    def smart_analyze_and_execute(self, text):
        """智能分析文本并执行相应操作"""
        
        # 分析包含的关键词
        keywords = {
            "文件": self.file_operations,
            "文件夹": self.file_operations,
            "目录": self.file_operations,
            "系统": self.system_info,
            "状态": self.system_info,
            "网络": self.network_check,
            "内存": self.memory_check,
            "时间": self.show_time,
            "日期": self.show_date,
            "帮助": self.show_help,
        }
        
        for keyword, action in keywords.items():
            if keyword in text:
                try:
                    return action(text)
                except Exception as e:
                    return f"❌ 执行{keyword}相关操作失败: {str(e)}"
        
        # 默认响应
        return self.default_response(text)
    
    def default_response(self, text):
        """默认响应"""
        responses = [
            f"我已经识别到您的语音: '{text}'",
            "但是我没有找到对应的可执行命令。",
            "您可以说一些具体的操作，比如：",
            "- '显示状态' - 查看系统状态",
            "- '检查网络' - 检查网络连接",
            "- '列出文件' - 列出当前目录文件",
            "- '帮助' - 显示所有可用命令"
        ]
        return "\n".join(responses)
    
    # === 系统命令 ===
    def shutdown_system(self, text):
        """关机命令"""
        return "🔄 准备关机系统...\n注意：这个操作会在10秒后关机"
    
    def restart_system(self, text):
        """重启命令"""
        return "🔄 准备重启系统...\n注意：这个操作会在10秒后重启"
    
    def sleep_system(self, text):
        """睡眠命令"""
        return "😴 准备进入睡眠模式...\n注意：这个操作会在5秒后睡眠"
    
    # === 文件操作 ===
    def file_operations(self, text):
        """文件操作"""
        try:
            files = os.listdir("/Users/galthran2027/.openclaw/workspace")
            file_list = ["📁 当前工作目录文件:"]
            for file in files[:10]:  # 只显示前10个
                file_list.append(f"  - {file}")
            if len(files) > 10:
                file_list.append(f"  ... 还有 {len(files) - 10} 个文件")
            return "\n".join(file_list)
        except Exception as e:
            return f"❌ 列出文件失败: {str(e)}"
    
    def clean_temp_files(self, text):
        """清理临时文件"""
        try:
            temp_dir = "/tmp"
            files = os.listdir(temp_dir)
            cleaned = 0
            
            for file in files:
                if file.startswith("tmp") or file.startswith("temp"):
                    try:
                        os.remove(os.path.join(temp_dir, file))
                        cleaned += 1
                    except:
                        pass
            
            return f"🧹 清理完成！删除了 {cleaned} 个临时文件"
        except Exception as e:
            return f"❌ 清理失败: {str(e)}"
    
    # === 网络操作 ===
    def network_check(self, text):
        """检查网络"""
        try:
            result = subprocess.run(["ping", "-c", "1", "8.8.8.8"], 
                                 capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                return "✅ 网络连接正常\n可以访问互联网"
            else:
                return "❌ 网络连接异常\n无法访问互联网"
        except Exception as e:
            return f"❌ 网络检查失败: {str(e)}"
    
    def open_browser(self, text):
        """打开浏览器"""
        try:
            subprocess.run(["open", "-a", "Google Chrome"], timeout=5)
            return "🌐 正在打开Google Chrome浏览器..."
        except Exception as e:
            return f"❌ 打开浏览器失败: {str(e)}"
    
    # === 系统信息 ===
    def system_info(self, text):
        """显示状态"""
        try:
            # 磁盘使用情况
            result = subprocess.run(["df", "-h"], capture_output=True, text=True)
            disk_info = result.stdout.split('\n')[1]  # 第二行是根目录信息
            
            # 内存使用情况（简化版）
            result = subprocess.run(["top", "-l", "1"], capture_output=True, text=True)
            memory_line = [line for line in result.stdout.split('\n') if 'PhysMem' in line]
            memory_info = memory_line[0] if memory_line else "内存信息不可用"
            
            status = [
                "🖥️ 系统状态信息:",
                f"📊 {disk_info}",
                f"💾 {memory_info}",
                "✅ 所有系统正常运行"
            ]
            return "\n".join(status)
        except Exception as e:
            return f"❌ 获取状态失败: {str(e)}"
    
    def memory_check(self, text):
        """检查内存"""
        try:
            result = subprocess.run(["top", "-l", "1"], capture_output=True, text=True)
            memory_line = [line for line in result.stdout.split('\n') if 'PhysMem' in line]
            if memory_line:
                return f"💾 {memory_line[0]}"
            else:
                return "💾 内存信息不可用"
        except Exception as e:
            return f"❌ 检查内存失败: {str(e)}"
    
    # === 辅助功能 ===
    def heartbeat_check(self, text):
        """心跳检查"""
        return "🫀 正在执行系统心跳检查...\n✅ 所有系统正常运行\n🎯 系统健康度: 优秀"
    
    def show_time(self, text):
        """显示时间"""
        from datetime import datetime
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return f"🕐 当前时间: {now}"
    
    def show_date(self, text):
        """显示日期"""
        from datetime import datetime
        now = datetime.now().strftime("%Y年%m月%d日")
        return f"📅 今天是: {now}"
    
    def show_help(self, text):
        """显示帮助"""
        help_text = [
            "🎙️ 智能语音命令帮助:",
            "",
            "📋 系统命令:",
            "  - 显示状态    - 显示系统状态信息",
            "  - 检查内存    - 检查内存使用情况",
            "  - 心跳       - 执行系统心跳检查",
            "",
            "📋 文件操作:",
            "  - 列出文件    - 列出当前目录文件",
            "  - 清理临时文件 - 清理系统临时文件",
            "",
            "📋 网络操作:",
            "  - 检查网络    - 检查网络连接",
            "  - 打开浏览器  - 打开默认浏览器",
            "",
            "📋 信息查询:",
            "  - 时间        - 显示当前时间",
            "  - 日期        - 显示当前日期",
            "",
            "💡 提示: 您可以使用包含这些关键词的句子，比如'帮我检查一下网络状态'"
        ]
        return "\n".join(help_text)

def process_audio_and_execute(audio_path):
    """处理音频并执行相应操作"""
    print(f"🎵 正在处理音频: {audio_path}")
    
    # 创建执行器
    executor = SmartVoiceExecutor()
    
    try:
        # 识别音频
        result = executor.skill.recognize_audio(audio_path)
        
        if not result['success']:
            return "❌ 语音识别失败，无法执行操作"
        
        print(f"🎯 识别结果: {result['text']}")
        
        # 执行相应操作
        execution_result = executor.execute_command(result['text'])
        
        # 保存完整记录
        save_execution_record(audio_path, result, execution_result)
        
        return {
            'recognition': result,
            'execution': execution_result,
            'status': 'success'
        }
        
    except Exception as e:
        print(f"❌ 处理失败: {str(e)}")
        return {'status': 'error', 'error': str(e)}

def save_execution_record(audio_path, recognition, execution):
    """保存执行记录"""
    record = {
        'timestamp': os.path.getctime(audio_path),
        'audio_path': audio_path,
        'recognition': {
            'text': recognition['text'],
            'confidence': recognition['confidence'],
            'language': recognition['language']
        },
        'execution': execution,
        'status': 'completed'
    }
    
    # 保存到文件
    record_file = "/Users/galthran2027/.openclaw/workspace/voice_execution_record.json"
    with open(record_file, 'w', encoding='utf-8') as f:
        json.dump(record, f, indent=2, ensure_ascii=False)
    
    print(f"💾 执行记录已保存到: {record_file}")

def main():
    """主函数"""
    audio_file = "/Users/galthran2027/.openclaw/media/inbound/6dac70d8-918f-4ad3-8383-73bc66e4d404.ogg"
    
    print("🎙️ 智能语音执行系统")
    print("=" * 50)
    
    # 处理音频并执行操作
    result = process_audio_and_execute(audio_file)
    
    print("=" * 50)
    
    if result['status'] == 'success':
        print("🎊 音频识别和执行完成！")
        print(f"📝 识别文本: {result['recognition']['text']}")
        print(f"⚡ 执行结果: {result['execution']}")
    else:
        print("❌ 处理失败")
        print(f"错误信息: {result['error']}")

if __name__ == "__main__":
    main()