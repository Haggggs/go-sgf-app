#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
截屏技能 - 窗口截屏示例
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from screenshot_manager import ScreenshotManager

def take_window_screenshot():
    """执行窗口截屏"""
    print("🪟 开始窗口截屏")
    print("-" * 40)
    print("⚠️ 注意：窗口截屏需要你手动选择要截屏的窗口")
    print("🖱️ 请点击要截屏的窗口，或按ESC取消")
    print()
    
    # 创建截屏管理器
    screenshot = ScreenshotManager()
    
    # 生成文件名
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'window_screenshot_{timestamp}.png'
    
    # 执行截屏
    success = screenshot.window_screenshot(filename)
    
    if success and os.path.exists(filename):
        file_size = os.path.getsize(filename)
        info = screenshot.get_screenshot_info(filename)
        
        print("✅ 窗口截屏成功！")
        print(f"📁 文件路径: {filename}")
        print(f"📊 文件大小: {file_size} bytes")
        print(f"📐 图片尺寸: {info.get('width')}x{info.get('height')}")
        print(f"🎨 图片格式: {info.get('format')}")
        print(f"⏰ 创建时间: {info.get('created')}")
        
        return filename
    else:
        print("❌ 窗口截屏失败")
        print("💡 可能的原因：")
        print("   • 用户取消了窗口选择")
        print("   • 权限设置问题")
        print("   • 窗口选择超时")
        return None

if __name__ == "__main__":
    from datetime import datetime
    result = take_window_screenshot()
    
    if result:
        print(f"\n🎉 窗口截屏文件已保存: {result}")
        print("💡 这个文件包含了你选择的窗口内容")
    else:
        print("\n⚠️ 窗口截屏失败，请重试或检查权限设置")