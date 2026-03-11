#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Browser Relay Gmail附件自动化脚本
"""

import os
import time
from datetime import datetime

def gmail_attachment_automation():
    """Gmail附件自动化"""
    
    print("🚀 开始Gmail附件自动化发送")
    print("=" * 50)
    
    # 文件路径
    image_path = "/Users/galthran2027/Projects/tmp/gmail_test_images/test_image_20260209_144734.png"
    text_path = "/Users/galthran2027/Projects/tmp/gmail_attachment_solution/gmail_test_attachment_20260209_132901.txt"
    email_content_path = "/Users/galthran2027/.openclaw/workspace/final_test_email_with_image.txt"
    
    # 验证文件存在
    files_to_check = [image_path, text_path, email_content_path]
    for file_path in files_to_check:
        if os.path.exists(file_path):
            print(f"✅ 文件存在: {file_path} ({os.path.getsize(file_path)} bytes)")
        else:
            print(f"❌ 文件不存在: {file_path}")
            return False
    
    # 邮件信息
    recipient = "gc666666@sina.com"
    subject = "🔧 Gmail附件修复验证邮件 (带图片附件) (2026-02-09 14:47)"
    
    print(f"📧 收件人: {recipient}")
    print(f"📝 主题: {subject}")
    print(f"🖼️ 图片附件: {image_path}")
    print(f"📄 文本附件: {text_path}")
    
    # 打开邮件内容
    with open(email_content_path, 'r', encoding='utf-8') as f:
        email_body = f.read()
    
    print(f"📄 邮件内容长度: {len(email_body)} 字符")
    
    # 现在让我使用浏览器命令
    try:
        import browser
        
        print("🌐 尝试连接Browser Relay...")
        
        # 导航到Gmail
        print("📧 打开Gmail撰写页面...")
        browser.navigate("https://mail.google.com/mail/u/0/#compose")
        
        time.sleep(5)
        
        # 填写收件人
        print("👤 填写收件人...")
        browser.act({"kind": "type", "ref": "e747", "text": recipient})
        time.sleep(2)
        
        # 填写主题
        print("📝 填写主题...")
        browser.act({"kind": "type", "ref": "e760", "text": subject})
        time.sleep(2)
        
        # 填写正文
        print("📄 填写邮件正文...")
        browser.act({"kind": "type", "ref": "e778", "text": email_body})
        time.sleep(3)
        
        # 添加附件
        print("📎 添加图片附件...")
        browser.act({"kind": "click", "ref": "e799"})
        time.sleep(3)
        
        # 这里需要手动选择文件
        print("⚠️ 需要手动选择图片文件:")
        print(f"📁 请选择: {image_path}")
        input("按Enter继续...")
        
        # 添加第二个附件
        print("📎 添加文本附件...")
        browser.act({"kind": "click", "ref": "e799"})
        time.sleep(3)
        
        print("⚠️ 需要手动选择文本文件:")
        print(f"📁 请选择: {text_path}")
        input("按Enter继续...")
        
        # 发送邮件
        print("📤 发送邮件...")
        browser.act({"kind": "click", "ref": "e787"})
        time.sleep(5)
        
        print("✅ 邮件发送成功!")
        return True
        
    except Exception as e:
        print(f"❌ 自动化失败: {e}")
        print("🔄 使用手动方法...")
        
        # 提供手动操作指南
        manual_guide(image_path, text_path, subject, email_body)
        return False

def manual_guide(image_path, text_path, subject, email_body):
    """手动操作指南"""
    
    print("\n📋 手动操作指南:")
    print("=" * 30)
    print("1. 🌐 打开: https://mail.google.com/mail/u/0/#compose")
    print("2. 👤 收件人: gc666666@sina.com")
    print("3. 📝 主题: " + subject)
    print("4. 📄 正文: 复制以下内容:")
    print("-" * 20)
    print(email_body)
    print("-" * 20)
    print("5. 🖼️ 添加第一个附件: " + image_path)
    print("6. 📄 添加第二个附件: " + text_path)
    print("7. 📤 点击发送按钮")
    print("\n✅ 预计完成时间: 3-5分钟")

def main():
    """主函数"""
    print("🎯 Gmail附件自动化发送")
    print("=" * 30)
    
    success = gmail_attachment_automation()
    
    if success:
        print("\n🎉 邮件发送成功!")
    else:
        print("\n📋 请按照手动操作指南完成邮件发送")
        print("🎯 技术支持: 所有文件已准备就绪")

if __name__ == "__main__":
    main()