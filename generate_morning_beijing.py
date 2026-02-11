#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
早安北京主题图片生成器
"""

import os
import random
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

class MorningBeijingGenerator:
    """早安北京主题图片生成器"""
    
    def __init__(self):
        self.temp_dir = "/Users/galthran2027/Projects/tmp"
        self.image_dir = os.path.join(self.temp_dir, "beijing_morning")
        os.makedirs(self.image_dir, exist_ok=True)
        
    def create_morning_beijing_image(self):
        """创建早安北京主题图片"""
        print("🌅 开始生成早安北京主题图片...")
        
        # 图片尺寸
        width, height = 1920, 1080  # 高清屏幕尺寸
        
        # 创建RGB图片
        img = Image.new('RGB', (width, height), color=(255, 250, 240))
        
        # 创建渐变背景
        for y in range(height):
            # 从晨曦的温暖色调开始
            r = int(255 - 30 * y / height)  # 从浅黄到浅蓝
            g = int(250 - 20 * y / height)
            b = int(240 + 60 * y / height)
            
            for x in range(width):
                img.putpixel((x, y), (r, g, b))
        
        draw = ImageDraw.Draw(img)
        
        # 添加朝阳效果
        sun_x, sun_y = width - 200, height - 100
        sun_radius = 80
        for i in range(sun_radius):
            alpha = 1 - (i / sun_radius) * 0.3
            color = (255, 200 + int(55 * alpha), 100 + int(155 * alpha))
            draw.ellipse([
                sun_x - sun_radius + i,
                sun_y - sun_radius + i,
                sun_x + sun_radius - i,
                sun_y + sun_radius - i
            ], fill=color)
        
        # 添加建筑物剪影（北京天坛风格）
        buildings = [
            (100, height - 200, 200, height - 100),  # 左侧建筑
            (180, height - 250, 280, height - 120),  # 中左建筑
            (260, height - 280, 360, height - 100),  # 中右建筑
            (340, height - 200, 440, height - 130),  # 右侧建筑
            (420, height - 150, 520, height - 80),   # 右前建筑
        ]
        
        for bx1, by1, bx2, by2 in buildings:
            # 主建筑
            draw.rectangle([bx1, by1, bx2, by2], fill=(100, 100, 120))
            # 窗户
            for wy in range(by1 + 20, by2, 30):
                for wx in range(bx1 + 15, bx2, 25):
                    if random.random() > 0.3:  # 70%的窗户亮灯
                        draw.rectangle([wx, wy, wx+15, wy+15], fill=(255, 255, 200))
        
        # 添加天坛轮廓
        tiantan_x, tiantan_y = width - 400, height - 180
        tiantan_radius = 60
        # 天坛圆形部分
        draw.ellipse([
            tiantan_x - tiantan_radius,
            tiantan_y - tiantan_radius,
            tiantan_x + tiantan_radius,
            tiantan_y + tiantan_radius
        ], fill=(150, 150, 170))
        
        # 添加文字
        try:
            # 尝试使用中文字体
            font_path = "/System/Library/Fonts/PingFang.ttc"
            title_font = ImageFont.truetype(font_path, 80)
            subtitle_font = ImageFont.truetype(font_path, 40)
            time_font = ImageFont.truetype(font_path, 30)
            
            # 主标题
            title_text = "早安北京"
            title_bbox = draw.textbbox((0, 0), title_text, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (width - title_width) // 2
            title_y = 150
            
            # 绘制标题背景
            draw.rectangle([title_x - 30, title_y - 10, title_x + title_width + 30, title_y + 100], 
                         fill=(255, 255, 255, 180), outline=(255, 200, 100), width=2)
            
            # 绘制标题
            draw.text((title_x, title_y), title_text, fill=(200, 50, 50), font=title_font)
            
            # 副标题
            subtitle_text = "Beijing Morning News"
            subtitle_bbox = draw.textbbox((0, 0), subtitle_text, font=subtitle_font)
            subtitle_width = subtitle_bbox[2] - subtitle_bbox[0]
            subtitle_x = (width - subtitle_width) // 2
            subtitle_y = 250
            
            draw.text((subtitle_x, subtitle_y), subtitle_text, fill=(100, 100, 150), font=subtitle_font)
            
            # 时间信息
            current_time = datetime.now().strftime("%Y年%m月%d日 %H:%M")
            time_text = f"🕐 {current_time}"
            time_bbox = draw.textbbox((0, 0), time_text, font=time_font)
            time_width = time_bbox[2] - time_bbox[0]
            time_x = (width - time_width) // 2
            time_y = 350
            
            draw.text((time_x, time_y), time_text, fill=(100, 100, 100), font=time_font)
            
            # 添加装饰元素
            self._add_decorations(draw, width, height)
            
        except Exception as e:
            print(f"⚠️ 字体加载失败: {e}")
            # 使用默认字体
            try:
                font = ImageFont.load_default()
                draw.text((50, 50), "早安北京", fill=(200, 50, 50), font=font)
            except:
                pass
        
        # 保存图片
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        image_path = os.path.join(self.image_dir, f"morning_beijing_{timestamp}.jpg")
        
        # 使用JPEG格式，适合风景图片
        img.save(image_path, "JPEG", quality=95, optimize=True)
        
        print(f"✅ 早安北京图片已生成: {image_path}")
        
        # 验证图片
        self._verify_image(image_path)
        
        return image_path
    
    def _add_decorations(self, draw, width, height):
        """添加装饰元素"""
        # 添加鸽子
        for _ in range(5):
            px = random.randint(100, width - 100)
            py = random.randint(100, height // 2)
            size = random.randint(10, 20)
            draw.ellipse([px - size, py - size//2, px + size, py + size//2], 
                       fill=(255, 255, 255))
            # 翅膀
            draw.ellipse([px - size - 5, py - 5, px - size + 5, py + 5], 
                       fill=(255, 255, 255))
            draw.ellipse([px + size - 5, py - 5, px + size + 5, py + 5], 
                       fill=(255, 255, 255))
        
        # 添加云朵
        for _ in range(4):
            cx = random.randint(100, width - 100)
            cy = random.randint(50, height // 3)
            draw.ellipse([cx - 40, cy - 20, cx + 40, cy + 20], fill=(255, 255, 255, 180))
            draw.ellipse([cx - 60, cy - 10, cx - 20, cy + 10], fill=(255, 255, 255, 180))
            draw.ellipse([cx + 20, cy - 10, cx + 60, cy + 10], fill=(255, 255, 255, 180))
        
        # 添加装饰线条
        for i in range(3):
            y = 450 + i * 80
            draw.line([(50, y), (width - 50, y)], fill=(200, 200, 220), width=2)
    
    def _verify_image(self, image_path):
        """验证图片质量"""
        try:
            with Image.open(image_path) as img:
                print(f"📐 图片尺寸: {img.size}")
                print(f"🎨 图片格式: {img.format}")
                print(f"📊 文件大小: {os.path.getsize(image_path)} bytes")
                return True
        except Exception as e:
            print(f"❌ 图片验证失败: {e}")
            return False

def main():
    """主函数"""
    generator = MorningBeijingGenerator()
    
    # 生成早安北京图片
    image_path = generator.create_morning_beijing_image()
    
    print(f"\n📄 图片文件位置: {image_path}")
    print("✅ 早安北京主题图片生成完成！")
    
    return image_path

if __name__ == "__main__":
    main()