#!/usr/bin/env python3
"""
处理最新的语音文件并执行相应操作
"""

import sys
import os
from pathlib import Path

# 智能语音执行系统
sys.path.append(str(Path(__file__).parent / "skills" / "voice-recognition-skill"))

try:
    from smart_voice_executor import process_audio_and_execute
    print("✅ 智能语音执行系统导入成功")
except ImportError as e:
    print(f"❌ 模块导入失败: {e}")
    sys.exit(1)

def get_latest_voice_file():
    """获取最新的语音文件"""
    media_dir = "/Users/galthran2027/.openclaw/media/inbound"
    
    if not os.path.exists(media_dir):
        return None
    
    # 获取所有ogg文件
    ogg_files = []
    for file in os.listdir(media_dir):
        if file.endswith('.ogg'):
            file_path = os.path.join(media_dir, file)
            file_time = os.path.getctime(file_path)
            ogg_files.append((file_path, file_time))
    
    if not ogg_files:
        return None
    
    # 按修改时间排序，获取最新的文件
    ogg_files.sort(key=lambda x: x[1], reverse=True)
    return ogg_files[0][0]

def main():
    """处理最新语音文件"""
    # 获取最新语音文件
    audio_file = get_latest_voice_file()
    
    if not audio_file:
        print("❌ 未找到语音文件")
        return None
    
    print("🎙️ 处理最新语音文件...")
    print("=" * 50)
    
    # 检查文件是否存在
    if not os.path.exists(audio_file):
        print(f"❌ 文件不存在: {audio_file}")
        return None
    
    # 获取文件信息
    file_size = os.path.getsize(audio_file)
    file_time = os.path.getctime(audio_file)
    file_name = os.path.basename(audio_file)
    
    print(f"📁 文件信息:")
    print(f"   - 路径: {audio_file}")
    print(f"   - 文件名: {file_name}")
    print(f"   - 大小: {file_size} 字节 ({file_size/1024:.1f} KB)")
    print(f"   - 上传时间: {file_time}")
    
    # 使用智能语音执行系统处理
    result = process_audio_and_execute(audio_file)
    
    print("=" * 50)
    
    if result['status'] == 'success':
        print("🎊 语音识别和执行成功！")
        print(f"📝 识别文本: {result['recognition']['text']}")
        print(f"⚡ 执行结果: {result['execution']}")
        
        # 显示详细信息
        print(f"\n📊 详细信息:")
        print(f"   - 语言: {result['recognition']['language']}")
        print(f"   - 置信度: {result['recognition']['confidence']:.3f}")
        print(f"   - 处理语言: 中文")
        print(f"   - 执行状态: 成功")
        
        # 保存本次处理记录
        save_processing_record(file_name, result)
        
        return result['execution']
    else:
        print("❌ 处理失败")
        print(f"错误信息: {result['error']}")
        return None

def save_processing_record(file_name, result):
    """保存处理记录"""
    record = {
        'file_name': file_name,
        'timestamp': os.path.getctime("/Users/galthran2027/.openclaw/media/inbound/" + file_name),
        'recognition': result['recognition'],
        'execution': result['execution'],
        'status': 'completed',
        'processing_time': result.get('recognition', {}).get('processing_time', 0)
    }
    
    # 保存到文件
    record_file = "/Users/galthran2027/.openclaw/workspace/voice_processing_history.json"
    
    # 读取历史记录
    history = []
    if os.path.exists(record_file):
        try:
            with open(record_file, 'r', encoding='utf-8') as f:
                history = json.load(f)
        except:
            history = []
    
    # 添加新记录
    history.append(record)
    
    # 保持最近10条记录
    history = history[-10:]
    
    # 保存历史记录
    with open(record_file, 'w', encoding='utf-8') as f:
        json.dump(history, f, indent=2, ensure_ascii=False)
    
    print(f"💾 处理记录已保存到: {record_file}")

if __name__ == "__main__":
    import json
    result = main()