#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
截屏技能 - 全屏截屏示例
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from screenshot_manager import ScreenshotManager

def take_full_screen():
    """执行全屏截屏"""
    print("🖼️ 开始全屏截屏")
    print("-" * 40)
    
    # 创建截屏管理器
    screenshot = ScreenshotManager()
    
    # 生成文件名
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'full_screen_{timestamp}.png'
    
    # 执行截屏
    success = screenshot.full_screen(filename)
    
    if success and os.path.exists(filename):
        file_size = os.path.getsize(filename)
        info = screenshot.get_screenshot_info(filename)
        
        print("✅ 全屏截屏成功！")
        print(f"📁 文件路径: {filename}")
        print(f"📊 文件大小: {file_size} bytes")
        print(f"📐 图片尺寸: {info.get('width')}x{info.get('height')}")
        print(f"🎨 图片格式: {info.get('format')}")
        print(f"⏰ 创建时间: {info.get('created')}")
        
        return filename
    else:
        print("❌ 全屏截屏失败")
        return None

if __name__ == "__main__":
    from datetime import datetime
    result = take_full_screen()
    
    if result:
        print(f"\n🎉 截屏文件已保存: {result}")
        print("💡 你可以在截图文件夹中找到这个文件")
    else:
        print("\n⚠️ 截屏失败，请检查权限设置")