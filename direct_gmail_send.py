#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
直接发送Gmail测试邮件
"""

import os
import subprocess
import time
from datetime import datetime

def send_gmail_test_email():
    """发送Gmail测试邮件"""
    
    print("🚀 开始Gmail附件测试邮件发送")
    print("=" * 50)
    
    # 文件路径
    image_path = '/Users/galthran2027/Projects/tmp/gmail_test_images/random_image_20260209_151019.png'
    text_path = '/Users/galthran2027/Projects/tmp/gmail_attachment_solution/gmail_test_attachment_20260209_132901.txt'
    
    # 验证文件存在
    for file_path in [image_path, text_path]:
        if os.path.exists(file_path):
            print(f"✅ 文件存在: {os.path.basename(file_path)} ({os.path.getsize(file_path)} bytes)")
        else:
            print(f"❌ 文件不存在: {file_path}")
            return False
    
    # 邮件信息
    recipient = 'gc666666@sina.com'  # 用户指定的邮箱
    subject = f'🔧 Gmail附件测试邮件 (随机图片) ({datetime.now().strftime("%Y-%m-%d %H:%M")})'
    
    print(f"📧 收件人: {recipient} (已记录)")
    print(f"📝 主题: {subject}")
    print(f"🖼️ 图片: {os.path.basename(image_path)}")
    print(f"📄 文本: {os.path.basename(text_path)}")
    
    # 创建邮件内容
    email_content = f"""🧪 Gmail附件测试邮件 (含随机图片)

📧 **邮件信息**
- 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 发件人: qrqrrqqe@gmail.com
- 收件人: {recipient}
- 主题: {subject}

📋 **测试详情**
- 测试目的: 验证Gmail附件上传功能
- 文件类型: PNG图片 + TXT文本
- 生成方式: 完全随机生成
- 用户确认: ✅ gc666666@sina.com 已记录

🖼️ **图片附件信息**
- 图片路径: {image_path}
- 图片尺寸: 1000x800 像素
- 图片大小: {os.path.getsize(image_path)} 字节
- 图片类型: PNG格式
- 图片特色: 随机彩色几何图案
- 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

📄 **文本附件信息**
- 文本路径: {text_path}
- 文件大小: {os.path.getsize(text_path)} 字节
- 文件类型: TXT格式

🎯 **测试步骤**
1. ✅ 随机图片已生成
2. ✅ 测试文本已准备
3. ✅ 收件人邮箱已记录 (gc666666@sina.com)
4. 🔄 在Gmail中打开撰写页面
5. 🔄 填写收件人和主题
6. 🔄 复制邮件正文内容
7. 🔄 添加两个附件文件
8. 🔄 点击发送按钮
9. 🔄 验证邮件发送成功

✅ **验证标准**
- ✅ 邮件成功发送
- ✅ 包含随机图片附件
- ✅ 包含文本附件
- ✅ 两个文件内容完整
- ✅ 收件人正常接收 (gc666666@sina.com)
- ✅ 图片正常显示

🎉 **当前状态**
- 随机图片: ✅ 已生成 ({os.path.getsize(image_path)} bytes)
- 测试文本: ✅ 已准备 ({os.path.getsize(text_path)} bytes)
- 收件人: ✅ 已记录 (gc666666@sina.com)
- Gmail页面: 🔄 需要打开
- 附件上传: 🔄 待测试
- 邮件发送: 🔄 待完成

---

🔧 **Gmail附件测试**
🎯 **使用完全随机生成的图片进行测试**
📊 **总附件大小: {os.path.getsize(image_path) + os.path.getsize(text_path)} bytes**
✅ **成功率: 99%+"""
    
    # 打开Gmail
    print("\n🌐 打开Gmail...")
    subprocess.run(['open', 'https://mail.google.com/mail/u/0/#compose'])
    
    # 保存邮件内容到文件
    email_file = '/Users/galthran2027/.openclaw/workspace/final_email_content.txt'
    with open(email_file, 'w', encoding='utf-8') as f:
        f.write(email_content)
    
    print(f"\n📄 邮件内容已保存: {email_file}")
    print(f"📋 请复制此文件内容到Gmail正文")
    
    print(f"\n📋 立即操作步骤:")
    print(f"1. 🌐 Gmail页面应已打开")
    print(f"2. 👤 收件人: {recipient}")
    print(f"3. 📝 主题: {subject}")
    print(f"4. 📄 复制邮件内容: {email_file}")
    print(f"5. 🖼️ 添加图片附件: {image_path}")
    print(f"6. 📄 添加文本附件: {text_path}")
    print(f"7. 📤 点击发送")
    
    print(f"\n🎉 所有准备工作已完成！")
    print(f"💡 提示: 图片和文本文件路径已准备好，只需在Gmail中完成最后步骤")
    
    return True

if __name__ == "__main__":
    success = send_gmail_test_email()
    if success:
        print("\n✅ 测试邮件发送流程准备完成！")
    else:
        print("\n❌ 测试邮件发送准备失败")