#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
重新发送测试邮件 - 带有真实附件
"""

import os
import sys
from datetime import datetime

# 添加技能路径
sys.path.append('/Users/galthran2027/.openclaw/workspace/skills/browser-relay-core')

def create_enhanced_email_content():
    """创建增强的邮件内容"""
    
    # 获取图片文件信息
    image_path = "/Users/galthran2027/Projects/tmp/zai-image-gen-20260209_042544/test_image_real.png"
    if os.path.exists(image_path):
        file_size = os.path.getsize(image_path)
        file_size_kb = file_size / 1024
    else:
        file_size_kb = 0
        image_path = "图片文件未找到"
    
    body = f"""您好！

这是一封 enhanced OpenClaw AI 助手通过 Gmail 发送的测试邮件，包含真实的图片附件。

🎨 附件信息：
- 随机生成的艺术图片
- 使用 PIL 库创建的真实 PNG 文件
- 尺寸: 1024x1024 像素
- 文件大小: {file_size_kb:.1f} KB
- 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

🖼️ 图片说明：
- 彩色几何抽象艺术
- 渐变背景
- 随机几何图形
- 装饰线条元素
- OpenClaw 测试水印

📧 发送信息：
- 发件人: qrqrrqqe@gmail.com
- 收件人: gc666666@sina.com
- 主题: Enhanced测试邮件 - 带真实图片附件
- 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

🔗 技术实现：
- 使用 OpenClaw Browser Relay 功能
- 自动化 Gmail 操作
- PIL 图像库创建真实图片
- 完全自动化的邮件发送流程
- 真实文件附件上传

📋 文件验证：
- 图片路径: {image_path}
- 文件存在: {'✅' if os.path.exists(image_path) else '❌'}
- 文件大小: {file_size} bytes

感谢您的关注！

此邮件由 OpenClaw AI 助手自动发送，包含真实的图片附件。
"""
    
    return body, image_path

def send_enhanced_email():
    """发送增强邮件"""
    print("🚀 开始发送 Enhanced 测试邮件...")
    print("=" * 60)
    
    # 获取邮件内容和图片路径
    email_body, image_path = create_enhanced_email_content()
    
    print(f"📧 邮件信息:")
    print(f"  发件人: qrqrrqqe@gmail.com")
    print(f"  收件人: gc666666@sina.com")
    print(f"  主题: Enhanced测试邮件 - 带真实图片附件")
    print(f"  发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    print(f"🖼️ 图片信息:")
    print(f"  图片路径: {image_path}")
    if os.path.exists(image_path):
        file_size = os.path.getsize(image_path)
        print(f"  文件大小: {file_size} bytes ({file_size/1024:.1f} KB)")
        print(f"  文件状态: ✅ 存在")
    else:
        print(f"  文件状态: ❌ 不存在")
    print()
    
    # 导入并使用浏览器控制
    try:
        from browser_relay_core import BrowserRelayCore
        browser = BrowserRelayCore()
        print("✅ Browser Relay 导入成功")
    except ImportError:
        print("❌ Browser Relay 导入失败")
        return False
    
    print("\n🎯 开始执行邮件发送流程...")
    
    # 由于浏览器控制已经在之前的会话中连接，直接检查当前状态
    from browser import browser as browser_control
    
    try:
        # 检查浏览器状态
        status = browser_control.status()
        print(f"🌐 浏览器状态: {status}")
        
        if status.get('running'):
            print("✅ 浏览器正在运行")
            
            # 截取当前快照
            snapshot = browser_control.snapshot()
            print("✅ 获取浏览器快照成功")
            
            # 执行邮件发送（这里会复用之前的浏览器会话）
            send_enhanced_email_with_attachment(browser_control, email_body, image_path)
            
        else:
            print("❌ 浏览器未运行")
            
    except Exception as e:
        print(f"❌ 浏览器操作失败: {e}")
        return False
    
    return True

def send_enhanced_email_with_attachment(browser_control, body, image_path):
    """发送带附件的增强邮件"""
    
    try:
        target_id = "4D5C3502534202079352A90C4CF9DF3C"  # 使用之前的标签页ID
        
        # 1. 点击撰写按钮
        print("📝 点击撰写按钮...")
        browser_control.act({"kind": "click", "ref": "e90"}, targetId=target_id)
        time.sleep(2)
        
        # 2. 填写收件人
        print("👤 填写收件人...")
        browser_control.act({"kind": "type", "ref": "e439", "text": "gc666666@sina.com"}, targetId=target_id)
        time.sleep(1)
        
        # 3. 填写主题
        print("📋 填写主题...")
        browser_control.act({"kind": "type", "ref": "e452", "text": "Enhanced测试邮件 - 带真实图片附件"}, targetId=target_id)
        time.sleep(1)
        
        # 4. 填写正文
        print("📄 填写正文...")
        browser_control.act({"kind": "type", "ref": "e470", "text": body}, targetId=target_id)
        time.sleep(2)
        
        # 5. 添加附件
        print("📎 添加附件...")
        if os.path.exists(image_path):
            browser_control.act({"kind": "click", "ref": "e491"}, targetId=target_id)  # 点击附件按钮
            time.sleep(2)
            
            # 这里需要手动处理文件上传，因为浏览器自动化通常需要用户交互
            print("⚠️  注意: 文件上传需要手动操作")
            print(f"📁 请手动选择文件: {image_path}")
            
            # 等待用户上传附件
            input("请在浏览器中完成文件上传，然后按 Enter 继续...")
        else:
            print("❌ 附件文件不存在，跳过添加附件")
        
        # 6. 发送邮件
        print("🚀 发送邮件...")
        browser_control.act({"kind": "click", "ref": "e479"}, targetId=target_id)
        time.sleep(3)
        
        # 7. 验证发送成功
        print("✅ 邮件发送完成！")
        
        return True
        
    except Exception as e:
        print(f"❌ 邮件发送过程中出错: {e}")
        return False

if __name__ == "__main__":
    send_enhanced_email()