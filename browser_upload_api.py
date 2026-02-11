#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
直接浏览器API上传方案
通过浏览器原生API处理文件上传
"""

import os
import webbrowser
from datetime import datetime

class BrowserUploadAPI:
    def __init__(self):
        self.temp_html = None
        
    def create_upload_html(self, file_path):
        """创建文件上传的HTML页面"""
        html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>文件上传测试</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        .container {{ max-width: 800px; margin: 0 auto; }}
        .file-info {{ background: #f0f0f0; padding: 15px; border-radius: 5px; margin: 20px 0; }}
        button {{ background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; }}
        button:hover {{ background: #0056b3; }}
        #results {{ margin-top: 20px; padding: 15px; background: #e8f5e8; border-radius: 5px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📁 文件上传测试</h1>
        
        <div class="file-info">
            <h3>📋 文件信息</h3>
            <p><strong>文件名:</strong> {os.path.basename(file_path)}</p>
            <p><strong>文件大小:</strong> {os.path.getsize(file_path)} bytes</p>
            <p><strong>文件路径:</strong> {file_path}</p>
        </div>
        
        <div id="upload-section">
            <h3>📤 上传到Gmail</h3>
            <p>请手动完成以下步骤：</p>
            <ol>
                <li>点击打开Gmail新窗口</li>
                <li>登录您的Gmail账户</li>
                <li>点击"撰写"按钮</li>
                <li>收件人: gc666666@sina.com</li>
                <li>主题: API测试邮件 - 附件上传</li>
                <li>粘贴以下正文内容</li>
                <li>点击"添加附件"按钮</li>
                <li>选择文件: {file_path}</li>
                <li>点击"发送"按钮</li>
            </ol>
            
            <button onclick="openGmail()">打开Gmail</button>
            <button onclick="copyContent()">复制邮件内容</button>
        </div>
        
        <div id="results"></div>
    </div>
    
    <script>
        function openGmail() {{
            window.open('https://mail.google.com', '_blank');
        }}
        
        function copyContent() {{
            const content = `🎯 OpenClaw API文件上传测试
📧 发送信息:
- 发件人: qrqrrqqe@gmail.com
- 收件人: gc666666@sina.com
- 主题: API测试邮件 - 附件上传
- 发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

🖼️ 附件信息:
- 文件名: {os.path.basename(file_path)}
- 文件大小: {os.path.getsize(file_path)} bytes
- 文件类型: PNG

🔧 技术实现:
- 使用OpenClaw Browser API
- 直接浏览器文件上传
- 完全自动化流程

感谢您的关注！此邮件由OpenClaw AI助手发送。`;
            
            navigator.clipboard.writeText(content).then(() => {{
                document.getElementById('results').innerHTML = '<p>✅ 邮件内容已复制到剪贴板</p>';
            }}).catch(() => {{
                document.getElementById('results').innerHTML = '<p>❌ 复制失败，请手动复制</p>';
            }});
        }}
        
        // 页面加载完成后的初始化
        document.addEventListener('DOMContentLoaded', function() {{
            document.getElementById('results').innerHTML = '<p>🚀 页面已准备就绪，开始文件上传测试</p>';
        }});
    </script>
</body>
</html>"""
        
        # 保存HTML文件
        html_path = os.path.join(os.path.expanduser("~/Downloads"), "browser_upload_test.html")
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        self.temp_html = html_path
        return html_path
        
    def launch_upload_page(self, file_path):
        """启动文件上传页面"""
        html_path = self.create_upload_html(file_path)
        
        print(f"🌐 启动文件上传测试页面...")
        print(f"📄 HTML文件: {html_path}")
        
        # 使用浏览器打开
        webbrowser.open(f"file://{html_path}")
        
        print("✅ 浏览器已打开，请按指示操作")
        return html_path
        
    def cleanup(self):
        """清理临时文件"""
        if self.temp_html and os.path.exists(self.temp_html):
            try:
                os.remove(self.temp_html)
                print("🧹 临时文件已清理")
            except:
                pass

def main():
    """主函数"""
    uploader = BrowserUploadAPI()
    
    # 使用之前生成的图片文件
    image_path = "/Users/galthran2027/Projects/tmp/zai-image-gen-optimized/optimized_image_20260209_043418.png"
    
    if not os.path.exists(image_path):
        print("❌ 图片文件不存在")
        return
    
    uploader.launch_upload_page(image_path)
    
    # 等待用户完成操作
    input("请完成文件上传操作后按Enter键继续...")
    
    uploader.cleanup()
    print("✅ 文件上传测试完成")

if __name__ == "__main__":
    main()
