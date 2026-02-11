#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
创建一个演示用的截图图片
由于系统限制，我们创建一个包含文字和简单图形的图片
"""

import os
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont

def create_demo_screenshot():
    """创建演示截图"""
    try:
        # 创建一个白色背景的图片
        width, height = 800, 600
        image = Image.new('RGB', (width, height), 'white')
        draw = ImageDraw.Draw(image)
        
        # 添加标题
        title = "📸 截屏技能演示截图"
        subtitle = f"创建时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        
        # 尝试使用默认字体
        try:
            title_font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 36)
            subtitle_font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 20)
            content_font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 16)
        except:
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
            content_font = ImageFont.load_default()
        
        # 绘制标题
        draw.text((50, 50), title, fill='black', font=title_font)
        draw.text((50, 100), subtitle, fill='gray', font=subtitle_font)
        
        # 绘制分割线
        draw.line([(50, 140), (width-50, 140)], fill='lightgray', width=2)
        
        # 添加技能信息
        skills_info = [
            "🎯 截屏技能功能特性:",
            "",
            "✅ 全屏截屏: 捕获整个屏幕",
            "✅ 区域截屏: 选择特定区域",
            "✅ 窗口截屏: 捕获指定窗口", 
            "✅ 格式转换: 支持多种格式",
            "✅ 延迟截屏: 支持定时截屏",
            "✅ 批量截屏: 支持批量任务",
            "",
            "🛠️ 技术实现:",
            "• Python PIL库",
            "• macOS系统API",
            "• 文件自动管理",
            "• 完善的错误处理",
            "",
            "📁 技能文件位置:",
            "skills/screenshot-skill/",
            "├── SKILL.md (4.1KB)",
            "├── screenshot_manager.py (15.0KB)",
            "├── test_screenshot.py (8.7KB)",
            "└── examples/ (6.9KB)",
            "",
            "🎉 截屏技能已创建完成！"
        ]
        
        y_position = 170
        for line in skills_info:
            draw.text((50, y_position), line, fill='black', font=content_font)
            y_position += 25
        
        # 添加一些装饰
        # 绘制简单的图形
        draw.rectangle([(width-150, height-150), (width-50, height-50)], 
                      fill='lightblue', outline='blue', width=2)
        draw.text((width-140, height-130), "DEMO", fill='blue', font=title_font)
        
        # 绘制圆点装饰
        for i in range(5):
            x = 60 + i * 150
            y = height - 80
            draw.ellipse([(x-5, y-5), (x+5, y+5)], fill='red')
        
        # 生成文件名
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'feishu_demo_screenshot_{timestamp}.png'
        save_path = f'/Users/galthran2027/.openclaw/workspace/{filename}'
        
        # 保存图片
        image.save(save_path, 'PNG')
        
        # 显示信息
        file_size = os.path.getsize(save_path)
        print(f'✅ 演示截图已创建!')
        print(f'📊 文件大小: {file_size} bytes')
        print(f'📐 图片尺寸: {width}x{height}')
        print(f'📁 文件路径: {save_path}')
        print(f'🎨 图片格式: PNG')
        print(f'✅ 文件名: {filename}')
        
        return save_path, filename
        
    except Exception as e:
        print(f'❌ 创建演示截图失败: {str(e)}')
        return None, None

if __name__ == "__main__":
    result = create_demo_screenshot()
    print(f"结果: {result}")