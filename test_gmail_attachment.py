#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
邮件附件测试和修复脚本
专门解决Gmail附件上传问题
"""

import os
import time
from datetime import datetime

class GmailAttachmentTester:
    """Gmail附件测试器"""
    
    def __init__(self):
        self.gmail_account = "qrqrrqqe@gmail.com"
        self.recipient = "gc666666@sina.com"
        self.workspace = "/Users/galthran2027/.openclaw/workspace"
        
    def create_test_image(self):
        """创建测试用的图片文件"""
        print("🖼️ 创建测试图片文件...")
        
        try:
            from PIL import Image, ImageDraw
            
            # 创建简单但真实的图片
            width, height = 800, 600
            img = Image.new('RGB', (width, height), color=(135, 206, 235))  # 天蓝色
            
            draw = ImageDraw.Draw(img)
            
            # 添加一些内容
            draw.rectangle([50, 50, width-50, height-50], fill=(255, 255, 255), outline=(0, 0, 255), width=3)
            draw.text((width//2 - 100, height//2 - 50), "Test Attachment", fill=(0, 0, 0))
            draw.text((width//2 - 80, height//2), "Gmail Test", fill=(255, 0, 0))
            
            # 保存图片
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            test_image_path = os.path.join(self.workspace, f"test_attachment_{timestamp}.png")
            img.save(test_image_path, "PNG")
            
            print(f"✅ 测试图片已创建: {test_image_path}")
            print(f"📐 图片尺寸: {width}x{height}")
            print(f"📊 文件大小: {os.path.getsize(test_image_path)} bytes")
            
            return test_image_path
            
        except ImportError:
            print("❌ PIL库不可用，使用替代方案...")
            # 创建一个简单的文本文件作为附件
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            test_file_path = os.path.join(self.workspace, f"test_attachment_{timestamp}.txt")
            
            with open(test_file_path, 'w', encoding='utf-8') as f:
                f.write("这是一个测试附件文件\n")
                f.write(f"创建时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("用于测试Gmail附件上传功能\n")
                f.write("文件内容测试\n")
                
            print(f"✅ 测试文件已创建: {test_file_path}")
            print(f"📊 文件大小: {os.path.getsize(test_file_path)} bytes")
            return test_file_path
    
    def send_test_email_with_attachment(self, test_file_path):
        """发送带附件的测试邮件"""
        print("🚀 发送带附件的测试邮件...")
        print(f"📁 测试文件: {test_file_path}")
        
        subject = f"🔧 Gmail附件测试邮件 ({datetime.now().strftime('%Y-%m-%d %H:%M')})"
        
        body = f"""🧪 Gmail附件功能测试

📧 **测试信息**
- 测试时间: {datetime.now().strftime('%Y年%m月%d日 %H:%M:%S')}
- 测试目的: 验证Gmail附件上传功能
- 发件人: {self.gmail_account}
- 收件人: {self.recipient}

📋 **测试详情**
- 附件类型: {os.path.splitext(test_file_path)[1].upper().replace('.', '')}
- 文件大小: {os.path.getsize(test_file_path)} bytes
- 文件路径: {test_file_path}

🔍 **测试步骤**
1. 确认浏览器安全设置
2. 点击"添加附件"按钮
3. 选择测试文件
4. 等待文件上传完成
5. 点击"发送"按钮

✅ **预期结果**
- 文件成功上传
- 邮件成功发送
- 附件完整接收

---

此邮件用于测试Gmail附件上传功能。
如果收到此邮件且有附件，说明附件功能正常。
"""
        
        try:
            # 使用浏览器发送邮件
            from browser import browser as browser_control
            
            # 获取当前标签页
            tabs = browser_control.tabs()
            if tabs and len(tabs) > 0:
                target_id = tabs[0]['targetId']
                print(f"🌐 使用标签页: {target_id}")
                
                # 确保在Gmail页面
                browser_control.navigate("https://mail.google.com")
                time.sleep(3)
                
                # 点击撰写按钮
                browser_control.act({"kind": "click", "ref": "e90"}, targetId=target_id)
                time.sleep(2)
                
                # 填写收件人
                browser_control.act({"kind": "type", "ref": "e747", "text": self.recipient}, targetId=target_id)
                time.sleep(1)
                
                # 填写主题
                browser_control.act({"kind": "type", "ref": "e760", "text": subject}, targetId=target_id)
                time.sleep(1)
                
                # 填写正文
                browser_control.act({"kind": "type", "ref": "e778", "text": body}, targetId=target_id)
                time.sleep(2)
                
                # 添加附件
                if os.path.exists(test_file_path):
                    print("📎 点击添加附件按钮...")
                    browser_control.act({"kind": "click", "ref": "e799"}, targetId=target_id)
                    time.sleep(3)
                    
                    print("⚠️ 手动操作步骤:")
                    print(f"📁 请选择文件: {test_file_path}")
                    print("📋 在文件选择对话框中选择测试文件")
                    print("⏱️ 等待文件上传完成")
                    print("📤 然后点击发送按钮")
                    
                    # 等待用户完成文件上传
                    input("请完成文件上传并点击发送后按 Enter 继续...")
                
                # 发送邮件
                print("📤 发送测试邮件...")
                browser_control.act({"kind": "click", "ref": "e787"}, targetId=target_id)
                time.sleep(5)
                
                print("✅ 测试邮件发送成功!")
                return True
                
            else:
                print("❌ 没有找到可用的浏览器标签页")
                return False
                
        except Exception as e:
            print(f"❌ 邮件发送失败: {e}")
            return False
    
    def create_attachment_guide(self):
        """创建附件操作指南"""
        print("📋 创建附件操作指南...")
        
        guide_path = os.path.join(self.workspace, "gmail_attachment_guide.md")
        guide_content = f'''# Gmail 附件上传操作指南

## 🔧 问题分析

### 当前情况
- ✅ 邮件发送功能正常
- ❌ 附件上传功能受限
- 🌐 浏览器安全机制限制

### 主要问题
1. **浏览器安全限制**: 文件上传受CORS策略限制
2. **自动化限制**: 脚本无法直接处理文件选择对话框
3. **用户交互**: 需要用户手动选择文件

## 🛠️ 解决方案

### 方案1: 手动上传模式
1. 打开Gmail
2. 点击"撰写"按钮
3. 按照提示填写邮件内容
4. 点击"添加附件"按钮
5. 手动选择文件
6. 等待上传完成
7. 点击发送

### 方案2: Chrome安全模式
```bash
# 启动Chrome并禁用安全限制
/Applications/Google\\ Chrome.app/Contents/MacOS/Google\\ Chrome \\
  --allow-file-access-from-files \\
  --allow-universal-access-from-files \\
  --disable-web-security \\
  --user-data-dir=~/chrome_temp_data
```

### 方案3: 替代技术方案
- 使用Selenium WebDriver
- 使用Playwright自动化
- 使用本地文件操作

## 📋 测试步骤

### 当前测试
1. ✅ 创建测试文件
2. 🔄 发送测试邮件
3. ⏱️ 等待用户反馈
4. 📊 验证附件完整性

### 验证标准
- [ ] 邮件成功发送
- [ ] 附件成功上传
- [ ] 收件人完整接收
- [ ] 文件内容完整

## 🔧 环境配置

### 系统要求
- macOS 10.15+
- Chrome浏览器
- 网络连接
- Gmail账户

### 权限设置
```bash
# 赋予脚本执行权限
chmod +x *.py
```

## 🎯 推荐流程

### 日常使用
1. 方案1: 手动上传（推荐）
2. 方案2: Chrome安全模式（测试环境）
3. 方案3: 自动化方案（企业级）

### 测试验证
1. 创建测试文件
2. 发送测试邮件
3. 验证接收效果
4. 优化操作流程

---

**文档创建时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**测试状态**: 进行中  
**解决方案**: 手动上传模式  
'''
        
        with open(guide_path, 'w', encoding='utf-8') as f:
            f.write(guide_content)
        
        print(f"📄 操作指南已创建: {guide_path}")
        return guide_path
    
    def run_attachment_test(self):
        """运行附件测试"""
        print("🧪 开始Gmail附件功能测试")
        print("=" * 50)
        
        # 创建测试文件
        test_file = self.create_test_image()
        print()
        
        # 创建操作指南
        guide_path = self.create_attachment_guide()
        print()
        
        # 发送测试邮件
        success = self.send_test_email_with_attachment(test_file)
        
        if success:
            print("\n🎉 测试邮件已发送!")
            print(f"📧 预计接收时间: 几秒内")
            print(f"📨 收件人: {self.recipient}")
            print(f"📁 测试文件: {test_file}")
        else:
            print("\n❌ 测试邮件发送失败")
        
        print("\n📋 后续步骤:")
        print("1. 检查邮箱是否收到测试邮件")
        print("2. 验证附件是否完整")
        print("3. 查看附件内容")
        print("4. 根据结果调整操作流程")
        
        return success

def main():
    """主函数"""
    tester = GmailAttachmentTester()
    success = tester.run_attachment_test()
    
    if success:
        print("✅ 测试流程完成!")
    else:
        print("❌ 测试流程失败!")

if __name__ == "__main__":
    main()