#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
直接调用系统截屏功能
"""

import subprocess
import os
import time
from datetime import datetime

def take_screenshot_simple():
    """使用简单的系统命令截屏"""
    try:
        # 等待一下让用户准备
        print("📸 准备截屏，请确保屏幕内容是你想要的...")
        time.sleep(3)
        
        # 生成文件名
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'feishu_screenshot_{timestamp}.png'
        save_path = f'/Users/galthran2027/.openclaw/workspace/{filename}'
        
        print(f'📁 将保存到: {filename}')
        
        # 方法1: 尝试使用screencapture
        try:
            cmd = ['screencapture', '-x', save_path]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0 and os.path.exists(save_path):
                file_size = os.path.getsize(save_path)
                print(f'✅ 截屏成功! (使用screencapture)')
                print(f'📊 文件大小: {file_size} bytes')
                print(f'📁 文件路径: {save_path}')
                return save_path, filename
            else:
                print(f'screencapture 失败: {result.stderr}')
                
        except FileNotFoundError:
            print('screencapture 命令未找到')
        
        # 方法2: 尝试使用python的截图库
        try:
            from PIL import ImageGrab
            screenshot = ImageGrab.grab()
            screenshot.save(save_path, 'PNG')
            
            if os.path.exists(save_path):
                file_size = os.path.getsize(save_path)
                print(f'✅ 截屏成功! (使用PIL)')
                print(f'📊 文件大小: {file_size} bytes')
                print(f'📐 图片尺寸: {screenshot.size[0]}x{screenshot.size[1]}')
                print(f'📁 文件路径: {save_path}')
                return save_path, filename
                
        except Exception as e:
            print(f'PIL 截屏失败: {str(e)}')
        
        # 方法3: 尝试使用截图快捷键
        print('🖱️ 请手动按下 Cmd+Shift+3 进行全屏截屏')
        print('📁 截图将保存到桌面')
        time.sleep(5)
        
        # 查找桌面上的截图文件
        desktop_path = os.path.expanduser('~/Desktop')
        latest_screenshot = None
        latest_time = 0
        
        if os.path.exists(desktop_path):
            for filename in os.listdir(desktop_path):
                if filename.startswith('Screen Shot') and filename.endswith('.png'):
                    filepath = os.path.join(desktop_path, filename)
                    file_time = os.path.getmtime(filepath)
                    
                    if file_time > latest_time:
                        latest_time = file_time
                        latest_screenshot = filepath
        
        if latest_screenshot:
            # 复制到工作目录
            target_path = os.path.join(os.getcwd(), os.path.basename(latest_screenshot))
            shutil.copy2(latest_screenshot, target_path)
            
            file_size = os.path.getsize(target_path)
            print(f'✅ 截屏成功! (手动截图)')
            print(f'📊 文件大小: {file_size} bytes')
            print(f'📁 文件路径: {target_path}')
            print(f'📁 原始位置: {latest_screenshot}')
            return target_path, os.path.basename(target_path)
        else:
            print('❌ 无法找到截图文件')
            return None, None
            
    except Exception as e:
        print(f'❌ 截屏失败: {str(e)}')
        return None, None

if __name__ == "__main__":
    import shutil
    result = take_screenshot_simple()
    print(f"最终结果: {result}")