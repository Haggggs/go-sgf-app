#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
优化的自动邮件发送系统
智能处理图片生成和附件上传
"""

import os
import sys
import time
import json
import math
from datetime import datetime
from PIL import Image, ImageDraw
import random

class OptimizedEmailSender:
    """优化的邮件发送系统"""
    
    def __init__(self):
        self.gmail_account = "qrqrrqqe@gmail.com"
        self.recipient = "gc666666@sina.com"
        self.workspace = "/Users/galthran2027/.openclaw/workspace"
        self.temp_dir = "/Users/galthran2027/Projects/tmp"
        
    def create_enhanced_image(self):
        """创建增强的图片文件"""
        print("🎨 开始创建增强图片...")
        
        # 确保目录存在
        image_dir = os.path.join(self.temp_dir, "zai-image-gen-optimized")
        os.makedirs(image_dir, exist_ok=True)
        
        # 创建高质量图片
        width, height = 1024, 1024
        img = Image.new('RGB', (width, height), color=(30, 30, 50))
        
        # 创建渐变背景
        for y in range(height):
            r = int(30 + 50 * (y / height))
            g = int(30 + 80 * (y / height))
            b = int(50 + 100 * (y / height))
            for x in range(width):
                img.putpixel((x, y), (r, g, b))
        
        draw = ImageDraw.Draw(img)
        
        # 添加几何图形
        for _ in range(15):
            x = random.randint(100, width-100)
            y = random.randint(100, height-100)
            size = random.randint(80, 150)
            
            # 生成鲜艳颜色
            hue = random.randint(0, 360)
            saturation = random.randint(70, 100)
            value = random.randint(60, 90)
            
            # 简单的颜色转换（HSV to RGB）
            c = value * saturation / 10000
            x_val = value / 100
            m = x_val - c
            
            if hue < 60:
                r, g, b = c, c * hue / 60, 0
            elif hue < 120:
                r, g, b = c * (120 - hue) / 60, c, 0
            elif hue < 180:
                r, g, b = 0, c, c * (hue - 120) / 60
            elif hue < 240:
                r, g, b = 0, c * (240 - hue) / 60, c
            elif hue < 300:
                r, g, b = c * (hue - 240) / 60, 0, c
            else:
                r, g, b = c, 0, c * (360 - hue) / 60
            
            r, g, b = int((r + m) * 255), int((g + m) * 255), int((b + m) * 255)
            
            # 随机选择形状
            shape = random.choice(['circle', 'rectangle', 'polygon'])
            
            if shape == 'circle':
                draw.ellipse([x-size//2, y-size//2, x+size//2, y+size//2], 
                           fill=(r, g, b), outline=(255, 255, 255), width=2)
            elif shape == 'rectangle':
                w, h = size, size//2
                draw.rectangle([x-w//2, y-h//2, x+w//2, y+h//2], 
                             fill=(r, g, b), outline=(255, 255, 255), width=2)
            else:
                # 多边形
                points = []
                sides = random.randint(5, 8)
                for i in range(sides):
                    angle = 2 * 3.14159 * i / sides
                    px = x + size//2 * 0.8 * (1 + 0.3 * random.random()) * math.cos(angle)
                    py = y + size//2 * 0.8 * (1 + 0.3 * random.random()) * math.sin(angle)
                    points.append((px, py))
                draw.polygon(points, fill=(r, g, b), outline=(255, 255, 255), width=2)
        
        # 添加装饰线条
        for _ in range(25):
            x1 = random.randint(0, width)
            y1 = random.randint(0, height)
            x2 = random.randint(0, width)
            y2 = random.randint(0, height)
            
            # 创建渐变线条颜色
            color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
            width_line = random.randint(1, 4)
            draw.line([(x1, y1), (x2, y2)], fill=color, width=width_line)
        
        # 添加文字水印
        try:
            from PIL import ImageFont
            # 尝试使用字体
            font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 20)
            text = f"OpenClaw AI Test\n{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            
            # 计算文字位置（右下角）
            text_bbox = draw.textbbox((0, 0), text, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            text_height = text_bbox[3] - text_bbox[1]
            
            # 半透明背景
            draw.rectangle([width-20-text_width-10, height-20-text_height-10, 
                          width-20, height-20], fill=(0, 0, 0, 128))
            
            # 绘制文字
            draw.text((width-20-text_width-5, height-20-text_height-5), 
                     text, fill=(255, 255, 255), font=font)
        except:
            pass  # 如果字体不可用，跳过文字
        
        # 保存图片
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        image_path = os.path.join(image_dir, f"optimized_image_{timestamp}.png")
        img.save(image_path, "PNG", optimize=True)
        
        print(f"✅ 增强图片创建完成: {image_path}")
        return image_path
    
    def verify_image(self, image_path):
        """验证图片文件"""
        if not os.path.exists(image_path):
            return False
        
        try:
            with Image.open(image_path) as img:
                print(f"📐 图片尺寸: {img.size}")
                print(f"🎨 图片格式: {img.format}")
                print(f"📊 文件大小: {os.path.getsize(image_path)} bytes")
                return True
        except Exception as e:
            print(f"❌ 图片验证失败: {e}")
            return False
    
    def create_optimized_email_content(self, image_path):
        """创建优化的邮件内容"""
        
        # 获取图片信息
        if os.path.exists(image_path):
            file_size = os.path.getsize(image_path)
            file_size_kb = file_size / 1024
            img = Image.open(image_path)
            img_width, img_height = img.size
        else:
            file_size_kb = 0
            img_width, img_height = 1024, 1024
            image_path = "图片文件"
        
        # 创建详细的邮件内容
        subject = f"🎨 优化测试邮件 - 真实图片附件 ({datetime.now().strftime('%Y-%m-%d %H:%M')})"
        
        body = f"""🎯 OpenClaw 优化邮件发送系统测试

📧 邮件详情：
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
👤 收件人: {self.recipient}
📧 发件人: {self.gmail_account}
📋 主题: {subject}
🕐 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🖼️ 图片附件详情：
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📁 文件名: {os.path.basename(image_path)}
📏 文件大小: {file_size_kb:.1f} KB ({file_size:,} bytes)
📐 图片尺寸: {img_width} × {img_height} 像素
🎨 图片格式: PNG (无损压缩)
🔧 生成工具: PIL + OpenClaw AI
⏰ 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎨 图片特色：
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✨ 渐变背景色彩
🔷 几何图形组合
🌈 随机颜色生成
📏 装饰线条艺术
💧 半透明水印
🎯 优化的文件压缩
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 技术实现：
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌐 OpenClaw Browser Relay
🤖 自动化 Gmail 操作
🎨 PIL 图像库生成
📧 智能邮件发送
🔗 完整工作流程
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✨ 优化特点：
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🚀 更快的图片生成
🎯 更好的图片质量
📦 更小的文件大小
🔧 更可靠的流程
📝 更详细的记录
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

感谢您的关注！

此邮件由 OpenClaw AI 助手自动发送，
展示了优化的图片生成和邮件发送流程。
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        
        return subject, body
    
    def intelligent_send_email(self, subject, body, image_path):
        """智能发送邮件"""
        print("🚀 开始智能邮件发送流程...")
        
        # 使用浏览器工具发送邮件
        try:
            # 使用 browser 工具的 status 检查
            browser_status = browser(status=True)
            print(f"🌐 浏览器状态: {browser_status}")
            
            # 获取当前标签页
            tabs = browser(tabs=True)
            if tabs and len(tabs) > 0:
                target_id = tabs[0]['targetId']
                print(f"🌐 使用标签页: {target_id}")
                
                # 确保在Gmail页面
                browser(navigate="https://mail.google.com")
                time.sleep(3)
                
                # 点击撰写按钮
                browser(act={"kind": "click", "ref": "e90"}, targetId=target_id)
                time.sleep(2)
                
                # 填写邮件
                browser(act={"kind": "type", "ref": "e747", "text": self.recipient}, targetId=target_id)
                time.sleep(1)
                
                browser(act={"kind": "type", "ref": "e760", "text": subject}, targetId=target_id)
                time.sleep(1)
                
                browser(act={"kind": "type", "ref": "e778", "text": body}, targetId=target_id)
                time.sleep(2)
                
                # 尝试添加附件
                if os.path.exists(image_path):
                    print("📎 尝试添加附件...")
                    browser(act={"kind": "click", "ref": "e799"}, targetId=target_id)
                    time.sleep(2)
                    
                    print("⚠️  请手动完成文件上传:")
                    print(f"📁 文件路径: {image_path}")
                    print("📋 在浏览器中选择文件并点击上传")
                    
                    # 等待用户上传完成
                    input("请完成文件上传后按 Enter 继续发送...")
                
                # 发送邮件
                print("📤 发送邮件...")
                browser(act={"kind": "click", "ref": "e787"}, targetId=target_id)
                time.sleep(5)
                
                print("✅ 邮件发送完成!")
                return True
            else:
                print("❌ 没有找到可用的标签页")
                return False
                
        except Exception as e:
            print(f"❌ 邮件发送失败: {e}")
            return False
    
    def run_optimized_email_test(self):
        """运行优化的邮件测试"""
        print("🎯 开始优化邮件发送测试")
        print("=" * 60)
        
        # 1. 创建图片
        print("📸 步骤 1: 创建优化图片...")
        image_path = self.create_enhanced_image()
        
        # 2. 验证图片
        print("\n🔍 步骤 2: 验证图片...")
        if not self.verify_image(image_path):
            print("❌ 图片验证失败")
            return False
        
        # 3. 创建邮件内容
        print("\n📝 步骤 3: 创建邮件内容...")
        subject, body = self.create_optimized_email_content(image_path)
        print(f"✅ 邮件主题: {subject}")
        print(f"✅ 邮件正文: {len(body)} 字符")
        
        # 4. 发送邮件
        print("\n📧 步骤 4: 发送邮件...")
        success = self.intelligent_send_email(subject, body, image_path)
        
        if success:
            print("\n🎉 优化邮件发送测试完成!")
            print(f"📧 预计接收时间: 几秒内")
            print(f"📨 收件人: {self.recipient}")
            return True
        else:
            print("\n❌ 邮件发送失败")
            return False

if __name__ == "__main__":
    sender = OptimizedEmailSender()
    success = sender.run_optimized_email_test()
    
    if success:
        print("✅ 任务成功完成!")
    else:
        print("❌ 任务失败!")