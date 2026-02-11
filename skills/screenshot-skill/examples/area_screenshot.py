#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
截屏技能 - 区域截屏示例
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from screenshot_manager import ScreenshotManager

def take_area_screenshot():
    """执行区域截屏"""
    print("🎯 开始区域截屏")
    print("-" * 40)
    
    # 创建截屏管理器
    screenshot = ScreenshotManager()
    
    # 生成文件名
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'area_screenshot_{timestamp}.png'
    
    # 执行截屏
    success = screenshot.area_screenshot(filename)
    
    if success and os.path.exists(filename):
        file_size = os.path.getsize(filename)
        info = screenshot.get_screenshot_info(filename)
        
        print("✅ 区域截屏成功！")
        print(f"📁 文件路径: {filename}")
        print(f"📊 文件大小: {file_size} bytes")
        print(f"📐 图片尺寸: {info.get('width')}x{info.get('height')}")
        print(f"🎨 图片格式: {info.get('format')}")
        print(f"⏰ 创建时间: {info.get('created')}")
        
        return filename
    else:
        print("❌ 区域截屏失败")
        return None

if __name__ == "__main__":
    from datetime import datetime
    result = take_area_screenshot()
    
    if result:
        print(f"\n🎉 区域截屏文件已保存: {result}")
        print("💡 这个文件包含了当前屏幕的全部区域")
    else:
        print("\n⚠️ 区域截屏失败，请检查权限设置")