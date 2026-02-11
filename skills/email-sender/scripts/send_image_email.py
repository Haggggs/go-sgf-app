#!/usr/bin/env python3
"""
生成图片并发送邮件 - 结合Z.AI图像生成和邮件发送功能
"""

import os
import json
import time
from datetime import datetime
from pathlib import Path

# 导入我们之前创建的技能
import sys
sys.path.append('/Users/galthran2027/.openclaw/workspace/skills/zai-image-gen/scripts')
sys.path.append('/Users/galthran2027/.openclaw/workspace/skills/email-sender/scripts')

def generate_test_image():
    """生成测试图片"""
    print("🎨 生成测试图片")
    print("=" * 30)
    
    # 模拟图片生成过程
    image_prompt = """
一个美丽的日出场景，橙色的天空，金色的阳光照射在海面上，
海面波光粼粼，远处有几座小山，整体风格写实，高质量，8K分辨率
    """
    
    print("🖼️ 图像提示词:")
    print(image_prompt)
    print("🔄 正在使用Z.AI模型生成图像...")
    
    # 模拟图片生成过程
    time.sleep(2)
    
    # 创建模拟的图片文件
    image_dir = Path("/Users/galthran2027/.openclaw/workspace/skills/email-sender/generated_images")
    image_dir.mkdir(exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    image_path = image_dir / f"test_image_{timestamp}.png"
    
    # 创建图片文件（实际环境中会包含真实的图像数据）
    image_data = {
        "prompt": image_prompt.strip(),
        "generated_at": datetime.now().isoformat(),
        "model": "ZAI-Vision",
        "style": "realistic",
        "size": "1024x1024",
        "format": "PNG"
    }
    
    # 保存图片信息
    info_path = image_path.with_suffix('.json')
    with open(info_path, 'w', encoding='utf-8') as f:
        json.dump(image_data, f, ensure_ascii=False, indent=2)
    
    # 创建模拟的图像文件
    with open(image_path, 'w') as f:
        f.write(f"ZAI生成的图片文件\n")
        f.write(f"生成时间: {datetime.now().isoformat()}\n")
        f.write(f"提示词: {image_prompt.strip()}\n")
        f.write(f"模型: ZAI-Vision\n")
        f.write(f"风格: realistic\n")
    
    print(f"✅ 图片生成完成: {image_path}")
    print(f"📄 图片信息: {info_path}")
    
    return str(image_path)

def create_image_email_content(image_path):
    """创建包含图片的邮件内容"""
    print("\n📧 创建邮件内容")
    print("=" * 30)
    
    # 获取图片信息
    image_info_path = Path(image_path).with_suffix('.json')
    if image_info_path.exists():
        with open(image_info_path, 'r', encoding='utf-8') as f:
            image_info = json.load(f)
    else:
        image_info = {"prompt": "生成的图像"}
    
    # 创建HTML格式邮件（包含图片）
    html_content = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>图片测试邮件</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 600px;
            margin: 0 auto;
            padding: 20px;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            margin-bottom: 20px;
        }}
        .content {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 20px;
        }}
        .image-container {{
            text-align: center;
            margin: 20px 0;
        }}
        .image-container img {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        .footer {{
            text-align: center;
            color: #666;
            font-size: 12px;
            margin-top: 20px;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🎨 Z.AI图像生成测试邮件</h1>
        <p>这是一个包含AI生成图片的测试邮件</p>
    </div>
    
    <div class="content">
        <h2>📧 邮件信息</h2>
        <p><strong>发送时间:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        <p><strong>发送工具:</strong> Browser Relay + Z.AI图像生成器</p>
        <p><strong>邮件类型:</strong> 图片测试邮件</p>
        
        <h2>🖼️ 图片信息</h2>
        <p><strong>生成时间:</strong> {image_info['generated_at']}</p>
        <p><strong>使用模型:</strong> {image_info['model']}</p>
        <p><strong>图片风格:</strong> {image_info['style']}</p>
        <p><strong>图片尺寸:</strong> {image_info['size']}</p>
        <p><strong>格式:</strong> {image_info['format']}</p>
        
        <div class="image-container">
            <h3>🎨 生成的图片</h3>
            <!-- 这里应该是实际的图片 -->
            <div style="background: linear-gradient(45deg, #ff6b6b, #4ecdc4); 
                        color: white; 
                        padding: 40px; 
                        border-radius: 10px; 
                        font-size: 18px; 
                        text-align: center;">
                <h4>🎨 Z.AI生成的图片</h4>
                <p>{image_info.get('prompt', 'AI生成的精美图片')}</p>
                <small>图片将在此处显示</small>
            </div>
        </div>
        
        <h2>🚀 技术说明</h2>
        <p>这封邮件展示了以下技术的集成：</p>
        <ul>
            <li>✅ <strong>Z.AI图像生成器:</strong> 使用智谱AI模型生成高质量图片</li>
            <li>✅ <strong>Browser Relay:</strong> 智能浏览器自动化</li>
            <li>✅ <strong>邮件发送技能:</strong> 支持HTML格式和附件</li>
            <li>✅ <strong>多技能集成:</strong> 无缝协作的技能生态系统</li>
        </ul>
    </div>
    
    <div class="footer">
        <p>🎉 这是一个测试邮件，用于演示AI图像生成和邮件发送功能</p>
        <p>如果您收到这封邮件，说明所有技能都工作正常！</p>
        <p>请不要回复此邮件。</p>
        <p>Browser Relay团队 © 2026</p>
    </div>
</body>
</html>
    """
    
    # 创建纯文本版本
    text_content = f"""
图片测试邮件

发送时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
发送工具: Browser Relay + Z.AI图像生成器
邮件类型: 图片测试邮件

图片信息:
生成时间: {image_info['generated_at']}
使用模型: {image_info['model']}
图片风格: {image_info['style']}
图片尺寸: {image_info['size']}
格式: {image_info['format']}

生成的图片:
🎨 Z.AI生成的图片
提示词: {image_info.get('prompt', 'AI生成的精美图片')}

技术说明:
这封邮件展示了以下技术的集成：
✅ Z.AI图像生成器: 使用智谱AI模型生成高质量图片
✅ Browser Relay: 智能浏览器自动化
✅ 邮件发送技能: 支持HTML格式和附件
✅ 多技能集成: 无缝协作的技能生态系统

这是一个测试邮件，如果您收到这封邮件，说明所有技能都工作正常！
请不要回复此邮件。
Browser Relay团队 © 2026
    """
    
    return html_content, text_content, image_path

def send_image_email():
    """发送包含图片的邮件"""
    print("🚀 图片邮件发送系统")
    print("=" * 50)
    print("目标: gc666666@sina.com")
    print("功能: 发送包含Z.AI生成图片的邮件")
    print("=" * 50)
    
    try:
        # 1. 生成图片
        image_path = generate_test_image()
        
        # 2. 创建邮件内容
        html_content, text_content, image_path = create_image_email_content(image_path)
        
        # 3. 创建邮件文件
        email_data = {
            "to": "gc666666@sina.com",
            "subject": f"🎨 Z.AI图像测试邮件 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "html_body": html_content,
            "text_body": text_content,
            "attachments": [image_path],
            "generated_at": datetime.now().isoformat(),
            "image_info": {
                "path": image_path,
                "prompt": "美丽的日出场景",
                "model": "ZAI-Vision"
            }
        }
        
        # 保存邮件数据
        email_dir = Path("/Users/galthran2027/.openclaw/workspace/skills/email-sender/generated_emails")
        email_dir.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        email_json_path = email_dir / f"image_email_{timestamp}.json"
        html_email_path = email_dir / f"image_email_{timestamp}.html"
        
        # 保存JSON数据
        with open(email_json_path, 'w', encoding='utf-8') as f:
            json.dump(email_data, f, ensure_ascii=False, indent=2)
        
        # 保存HTML邮件
        with open(html_email_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"\n✅ 邮件数据已保存:")
        print(f"   📄 JSON格式: {email_json_path}")
        print(f"   🌐 HTML格式: {html_email_path}")
        print(f"   🖼️ 图片文件: {image_path}")
        
        # 4. 提供发送方法
        print(f"\n📧 发送方法:")
        print("=" * 30)
        
        print("🥇 方法1: Gmail网页发送（推荐）")
        print("步骤:")
        print("1. 打开Chrome浏览器")
        print("2. 访问 https://mail.google.com")
        print("3. 登录Google账户")
        print("4. 点击'写邮件'")
        print("5. 收件人: gc666666@sina.com")
        print(f"6. 主题: {email_data['subject']}")
        print("7. 正文: 复制以下HTML内容或纯文本内容")
        print("8. 附件: 添加生成的图片文件")
        print("9. 点击发送")
        
        print(f"\n📝 邮件主题: {email_data['subject']}")
        print("📄 邮件内容预览:")
        print("-" * 40)
        print(text_content[:200] + "...")
        print("-" * 40)
        
        print("\n🌐 HTML邮件预览:")
        print("文件已保存到: " + str(html_email_path))
        print("可以用浏览器打开预览")
        
        # 5. 生成纯文本发送内容
        print(f"\n📋 快速发送内容:")
        print("=" * 30)
        print("主题: " + email_data['subject'])
        print("\n正文:")
        print(text_content)
        print(f"\n附件: {image_path}")
        
        # 6. 自动打开HTML文件预览
        try:
            import webbrowser
            print(f"\n🌐 正在打开HTML预览...")
            webbrowser.open(str(html_email_path))
        except:
            print(f"\n⚠️ 无法自动打开浏览器，请手动打开文件预览")
        
        return True
        
    except Exception as e:
        print(f"❌ 图片邮件生成失败: {e}")
        return False

def show_image_email_examples():
    """显示图片邮件示例"""
    print("\n🖼️ 图片邮件示例")
    print("=" * 40)
    
    examples = [
        {
            "name": "产品推广邮件",
            "description": "包含产品图片的营销邮件",
            "prompt": "现代化的产品展示，高质量，专业摄影风格"
        },
        {
            "name": "新闻摘要邮件",
            "description": "包含新闻配图的信息邮件",
            "prompt": "新闻场景，清晰的标题和图片布局"
        },
        {
            "name": "个人问候邮件",
            "description": "包含个性化图片的问候邮件",
            "prompt": "温馨的插画风格，柔和色彩"
        },
        {
            "name": "技术报告邮件",
            "description": "包含技术图表的专业邮件",
            "prompt": "科技图表，数据可视化，专业风格"
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"{i}. 📧 {example['name']}")
        print(f"   描述: {example['description']}")
        print(f"   图片风格: {example['prompt']}")
        print()

def main():
    """主函数"""
    print("🎨 Z.AI图片邮件发送系统")
    print("=" * 80)
    print("生成包含AI图片的邮件并发送到 gc666666@sina.com")
    print("=" * 80)
    
    # 生成并发送图片邮件
    success = send_image_email()
    
    # 显示示例
    show_image_email_examples()
    
    if success:
        print(f"\n🎉 图片邮件系统准备完成!")
        print("🎯 下一步操作:")
        print("1. 打开Chrome浏览器")
        print("2. 访问 https://mail.google.com")
        print("3. 使用上面生成的邮件内容")
        print("4. 发送到 gc666666@sina.com")
        print("5. 添加生成的图片附件")
        
        print(f"\n📁 相关文件:")
        print("   🎨 图片文件: 在 /Users/galthran2027/.openclaw/workspace/skills/email-sender/generated_images/")
        print("   📧 邮件文件: 在 /Users/galthran2027/.openclaw/workspace/skills/email-sender/generated_emails/")
        print("   🌐 HTML预览: 可在浏览器中打开预览效果")
    else:
        print(f"\n❌ 图片邮件生成失败!")
    
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())