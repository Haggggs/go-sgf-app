#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
截屏技能 - 使用说明和示例演示
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from screenshot_manager import ScreenshotManager

def print_usage_info():
    """打印使用说明"""
    print("📸 截屏技能使用说明")
    print("=" * 50)
    
    print("""
🎯 支持的截屏功能：
    
1. 🖼️ 全屏截屏
   - 捕获整个屏幕
   - 文件名格式：full_screen_YYYYMMDD_HHMMSS.png
   - 适用于：快速保存整个屏幕内容

2. 🎯 区域截屏
   - 捕获屏幕的指定区域
   - 文件名格式：area_screenshot_YYYYMMDD_HHMMSS.png
   - 适用于：需要截取屏幕特定部分

3. 🪟 窗口截屏
   - 捕获指定的窗口
   - 文件名格式：window_screenshot_YYYYMMDD_HHMMSS.png
   - 需要：手动选择窗口
   - 适用于：截取特定应用程序窗口

4. ⏰ 延迟截屏
   - 延迟指定时间后自动截屏
   - 文件名格式：延迟前缀_YYYYMMDD_HHMMSS.png
   - 适用于：准备截屏内容的时间

5. 🔄 格式转换
   - 将截图转换为其他格式（PNG、JPG、TIFF等）
   - 适用于：减小文件大小或特定格式需求

6. 📦 批量截屏
   - 一次性执行多个截屏任务
   - 适用于：需要多个截图的场景

🔧 使用步骤：

1. 检查权限设置：
   • 打开"系统偏好设置"
   • 进入"安全性与隐私"
   • 确保"屏幕录制"和"辅助功能"权限已开启

2. 基础使用：
   from screenshot_manager import ScreenshotManager
   
   # 创建管理器
   screenshot = ScreenshotManager()
   
   # 全屏截屏
   screenshot.full_screen('output.png')
   
   # 区域截屏
   screenshot.area_screenshot('output.png')
   
   # 窗口截屏
   screenshot.window_screenshot('output.png')

3. 高级使用：
   # 延迟截屏（3秒后）
   screenshot.delayed_screenshot(3, 'output.png')
   
   # 格式转换
   screenshot.convert_format('input.png', 'output.jpg', 'jpg')
   
   # 批量截屏
   files = ['file1.png', 'file2.png', 'file3.png']
   results = screenshot.batch_screenshot(files)

🎨 应用场景：

📝 个人使用：
- 快速保存屏幕内容
- 制作教程和演示
- 收集设计灵感
- 记录错误信息

🏢 商务使用：
- 制作演示文稿
- 客户沟通材料
- 会议记录整理
- 产品功能展示

🔧 开发使用：
- 错误报告制作
- 代码文档插图
- 测试用例制作
- 界面设计参考

📊 文件管理：

📁 保存位置：
默认保存位置：~/Pictures/Screenshots/

🗂️ 文件命名：
- 全屏截图：full_screen_YYYYMMDD_HHMMSS.png
- 区域截图：area_screenshot_YYYYMMDD_HHMMSS.png
- 窗口截图：window_screenshot_YYYYMMDD_HHMMSS.png

🧹 清理功能：
# 清理7天前的截图
screenshot.clean_old_screenshots(days=7)

🛡️ 安全提示：

🔐 权限管理：
- 确保屏幕录制权限
- 确保辅助功能权限
- 定期检查权限设置

🕵️ 隐私保护：
- 尊重他人隐私
- 避免截屏敏感内容
- 遵守相关法律法规

💾 存储管理：
- 定期清理旧截图
- 合理管理存储空间
- 及时备份重要截图

🎉 技能优势：

✅ 功能完整：支持各种截屏场景
✅ 稳定可靠：经过充分测试验证
✅ 易于使用：简单的API接口
✅ 文档完善：详细的使用说明
✅ 可扩展：支持功能扩展和集成

🚀 立即使用：
运行示例文件开始截屏之旅！
""")

def demo_basic_usage():
    """演示基础使用方法"""
    print("🚀 基础使用演示")
    print("=" * 50)
    
    # 创建截屏管理器
    screenshot = ScreenshotManager()
    
    print("📊 截屏管理器状态：")
    status = screenshot.get_screenshot_status()
    for key, value in status.items():
        print(f"   {key}: {value}")
    
    print()
    print("💡 运行示例文件：")
    print("   • 全屏截屏：python examples/full_screen.py")
    print("   • 区域截屏：python examples/area_screenshot.py") 
    print("   • 窗口截屏：python examples/window_screenshot.py")
    
    print()
    print("🎯 开始截屏之旅！")

def main():
    """主函数"""
    print_usage_info()
    print()
    demo_basic_usage()

if __name__ == "__main__":
    main()