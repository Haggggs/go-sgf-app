#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
确保图片生成的脚本 - 创建真实的PNG图片文件
"""

import os
from PIL import Image, ImageDraw
import random
from datetime import datetime

def create_test_image():
    """创建真实的测试图片"""
    
    # 确保输出目录存在
    output_dir = "/Users/galthran2027/Projects/tmp/zai-image-gen-20260209_042544"
    os.makedirs(output_dir, exist_ok=True)
    
    # 创建一个随机彩色艺术图片
    width, height = 1024, 1024
    img = Image.new('RGB', (width, height), color=(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
    
    # 添加各种艺术元素
    draw = ImageDraw.Draw(img)
    
    # 1. 基础背景渐变
    for i in range(height):
        color_r = int(255 * (i / height))
        color_g = int(128 + 127 * (i / height))
        color_b = int(255 * (1 - i / height))
        draw.line([(0, i), (width, i)], fill=(color_r, color_g, color_b))
    
    # 2. 几何图案
    for _ in range(20):
        x = random.randint(0, width)
        y = random.randint(0, height)
        size = random.randint(50, 200)
        
        # 随机颜色
        color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        
        # 随机形状
        shape_type = random.choice(['circle', 'rectangle', 'triangle'])
        
        if shape_type == 'circle':
            draw.ellipse([x-size//2, y-size//2, x+size//2, y+size//2], fill=color)
        elif shape_type == 'rectangle':
            w, h = size, size//2
            draw.rectangle([x-w//2, y-h//2, x+w//2, y+h//2], fill=color)
        elif shape_type == 'triangle':
            points = [
                (x, y-size//2),
                (x-size//2, y+size//2),
                (x+size//2, y+size//2)
            ]
            draw.polygon(points, fill=color)
    
    # 3. 装饰线条
    for _ in range(30):
        x1 = random.randint(0, width)
        y1 = random.randint(0, height)
        x2 = random.randint(0, width)
        y2 = random.randint(0, height)
        color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        draw.line([(x1, y1), (x2, y2)], fill=color, width=random.randint(1, 5))
    
    # 4. 文字水印
    try:
        from PIL import ImageFont
        # 尝试使用默认字体
        font = ImageFont.load_default()
        text = f"OpenClaw Test Image {datetime.now().strftime('%Y%m%d_%H%M%S')}"
        draw.text((10, 10), text, fill=(255, 255, 255), font=font)
    except:
        # 如果没有字体，跳过文字
        pass
    
    # 保存图片
    image_path = os.path.join(output_dir, "test_image_real.png")
    img.save(image_path, "PNG")
    
    # 验证文件
    if os.path.exists(image_path):
        file_size = os.path.getsize(image_path)
        print(f"✅ 成功创建图片: {image_path}")
        print(f"📏 文件大小: {file_size} bytes")
        print(f"📐 尺寸: {width}x{height}")
        return image_path
    else:
        print(f"❌ 图片创建失败")
        return None

def verify_image(image_path):
    """验证图片文件"""
    if not os.path.exists(image_path):
        print(f"❌ 图片文件不存在: {image_path}")
        return False
    
    try:
        with Image.open(image_path) as img:
            print(f"✅ 图片格式: {img.format}")
            print(f"📐 图片尺寸: {img.size}")
            print(f"🎨 颜色模式: {img.mode}")
            return True
    except Exception as e:
        print(f"❌ 图片验证失败: {e}")
        return False

if __name__ == "__main__":
    print("🎨 开始创建真实测试图片...")
    image_path = create_test_image()
    
    if image_path:
        print(f"\n📋 图片验证结果:")
        verify(image_path)
        print(f"\n🎉 图片创建任务完成!")
    else:
        print("\n❌ 图片创建失败!")