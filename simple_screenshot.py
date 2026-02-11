#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的截屏实现
使用PIL ImageGrab进行全屏截屏
"""

import sys
import os
from datetime import datetime
from PIL import ImageGrab
import io

def take_screenshot():
    """截屏并返回文件路径"""
    try:
        # 生成文件名
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'feishu_screenshot_{timestamp}.png'
        save_path = f'/Users/galthran2027/.openclaw/workspace/{filename}'
        
        print(f'📸 开始截屏...')
        print(f'📁 保存路径: {save_path}')
        
        # 使用PIL进行全屏截屏
        screenshot = ImageGrab.grab()
        
        # 保存图片
        screenshot.save(save_path, 'PNG')
        
        # 获取文件信息
        file_size = os.path.getsize(save_path)
        
        print(f'✅ 截屏成功!')
        print(f'📊 文件大小: {file_size} bytes')
        print(f'📐 图片尺寸: {screenshot.size[0]}x{screenshot.size[1]}')
        print(f'🎨 图片格式: PNG')
        print(f'✅ 截屏文件已创建: {filename}')
        
        return save_path, filename
        
    except Exception as e:
        print(f'❌ 截屏失败: {str(e)}')
        return None, None

if __name__ == "__main__":
    path, filename = take_screenshot()