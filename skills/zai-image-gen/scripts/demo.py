#!/usr/bin/env python3
"""
Z.AI图像生成器演示脚本
展示如何使用智谱AI模型生成图像
"""

import json
import time
from datetime import datetime
from pathlib import Path
from gen import ZAIImageGenerator

def demonstrate_basic_generation():
    """演示基本的图像生成"""
    print("🎨 基本图像生成演示")
    print("=" * 50)
    
    generator = ZAIImageGenerator()
    
    # 检查环境
    if not generator.check_environment():
        print("❌ 环境配置不完整")
        return
    
    # 基础生成示例
    prompts = [
        "一只可爱的小猫坐在窗台上",
        "美丽的日落山景",
        "现代城市的天际线"
    ]
    
    for prompt in prompts:
        print(f"\n📝 生成: '{prompt}'")
        result = generator.generate(prompt, style="realistic", count=1)
        print(f"✅ 结果: {result}")
        time.sleep(1)  # 模拟处理间隔

def demonstrate_styles():
    """演示不同风格的生成"""
    print("\n🎨 风格演示")
    print("=" * 50)
    
    generator = ZAIImageGenerator()
    
    # 相同提示词，不同风格
    base_prompt = "一杯咖啡放在桌上"
    styles = ["realistic", "artistic", "cartoon", "abstract", "vintage"]
    
    print(f"📝 基础提示词: '{base_prompt}'")
    print("🎨 使用不同风格生成:")
    
    for style in styles:
        print(f"\n🔄 风格: {style}")
        result = generator.generate(base_prompt, style=style, count=1)
        print(f"✅ 生成完成: {result}")
        time.sleep(1)

def demonstrate_quality_levels():
    """演示不同质量级别"""
    print("\n🔬 质量级别演示")
    print("=" * 50)
    
    generator = ZAIImageGenerator()
    
    prompt = "美丽的花园风景"
    qualities = ["standard", "high", "ultra"]
    
    print(f"📝 提示词: '{prompt}'")
    print("🔬 不同质量级别:")
    
    for quality in qualities:
        print(f"\n🔄 质量: {quality}")
        result = generator.generate(prompt, quality=quality, count=1)
        print(f"✅ 生成完成: {result}")
        time.sleep(1)

def demonstrate_batch_generation():
    """演示批量生成"""
    print("\n📊 批量生成演示")
    print("=" * 50)
    
    generator = ZAIImageGenerator()
    
    # 多个不同的提示词
    prompts = [
        "科幻城市",
        "森林小径",
        "海边日出",
        "太空站",
        "图书馆"
    ]
    
    print(f"📝 批量生成 {len(prompts)} 个图像...")
    
    results = generator.generate_batch(
        prompts=prompts,
        style="artistic",
        size="1024x1024"
    )
    
    print(f"\n📊 批量生成结果:")
    for i, result in enumerate(results, 1):
        print(f"   {i}. '{result['prompt']}' -> {result['image_path']}")

def demonstrate_enhanced_news():
    """演示增强新闻的图像生成"""
    print("\n📰 增强新闻图像生成演示")
    print("=" * 50)
    
    generator = ZAIImageGenerator()
    
    # 为不同新闻类别生成图像
    news_categories = {
        "international": "全球新闻场景，现代化的新闻工作室，多语言新闻报道",
        "domestic": "现代化中国城市景观，高楼大厦，现代化建设",
        "tech": "科技实验室场景，人工智能设备，高科技办公环境",
        "sports": "体育竞技场景，运动员比赛，运动场馆",
        "finance": "金融交易场景，股票市场，数据图表，现代化办公室"
    }
    
    print("📰 为新闻类别生成配图:")
    
    generated_images = {}
    for category, prompt in news_categories.items():
        print(f"\n📂 {category} 新闻:")
        print(f"   📝 提示词: '{prompt}'")
        
        # 使用适合的风格
        if category == "international":
            style = "realistic"
        elif category == "tech":
            style = "artistic"
        elif category == "sports":
            style = "realistic"
        elif category == "finance":
            style = "professional"
        else:
            style = "realistic"
        
        result = generator.generate(
            prompt=prompt,
            style=style,
            quality="high",
            count=1
        )
        
        generated_images[category] = {
            "prompt": prompt,
            "image_path": result,
            "style": style
        }
        
        print(f"   ✅ 图像已生成: {result}")
        time.sleep(1)
    
    # 创建增强新闻包
    create_enhanced_news_package(generated_images)

def create_enhanced_news_package(images):
    """创建增强的新闻图像包"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = Path.home() / "Projects" / "tmp" / f"enhanced_news_images_{timestamp}"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 创建图像包记录
    package = {
        "package_info": {
            "title": "增强新闻图像包",
            "created_at": datetime.now().isoformat(),
            "description": "为不同新闻类别生成的配图"
        },
        "images": images,
        "usage_instructions": {
            "international": "用于国际新闻报道的配图",
            "domestic": "用于国内新闻报道的配图",
            "tech": "用于科技新闻报道的配图",
            "sports": "用于体育新闻报道的配图",
            "finance": "用于财经新闻报道的配图"
        }
    }
    
    # 保存包记录
    package_file = output_dir / "image_package.json"
    with open(package_file, 'w', encoding='utf-8') as f:
        json.dump(package, f, ensure_ascii=False, indent=2)
    
    # 创建HTML画廊
    image_paths = [info["image_path"] for info in images.values()]
    gallery_path = generator.create_html_gallery(image_paths, title="新闻图像配图画廊")
    
    print(f"\n📦 增强新闻图像包已创建:")
    print(f"   📄 包记录: {package_file}")
    print(f"   🖼️ 图像画廊: {gallery_path}")
    print(f"   📁 输出目录: {output_dir}")

def demonstrate_creative_content():
    """演示创意内容生成"""
    print("\n🎨 创意内容生成演示")
    print("=" * 50)
    
    generator = ZAIImageGenerator()
    
    # 博客文章配图
    blog_posts = [
        {
            "title": "AI的未来发展",
            "prompt": "人工智能概念图，机器人与人类协作，科技感，未来主义风格"
        },
        {
            "title": "环保生活方式",
            "prompt": "绿色植物城市，太阳能板，清洁能源，可持续发展"
        },
        {
            "title": "数字化转型",
            "prompt": "数字网络连接，数据流动，科技企业办公室，现代化"
        },
        {
            "title": "健康生活",
            "prompt": "瑜伽练习，健康饮食，运动器材，宁静的生活环境"
        }
    ]
    
    print("📝 为博客文章生成配图:")
    
    blog_images = []
    for post in blog_posts:
        print(f"\n📄 文章: '{post['title']}'")
        
        result = generator.generate(
            prompt=post["prompt"],
            style="artistic",
            quality="high",
            count=1
        )
        
        blog_images.append({
            "title": post["title"],
            "prompt": post["prompt"],
            "image": result
        })
        
        print(f"   ✅ 配图已生成: {result}")
        time.sleep(1)
    
    # 创建创意内容包
    create_creative_content_package(blog_images)

def create_creative_content_package(images):
    """创建创意内容包"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = Path.home() / "Projects" / "tmp" / f"creative_content_{timestamp}"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 创建内容包记录
    package = {
        "content_type": "blog_post_images",
        "created_at": datetime.now().isoformat(),
        "total_images": len(images),
        "images": images,
        "usage_tips": [
            "这些图像可以用于博客文章配图",
            "可以根据需要调整图像风格和尺寸",
            "建议在发布前检查图像质量",
            "可以用于社交媒体分享"
        ]
    }
    
    # 保存包记录
    package_file = output_dir / "creative_package.json"
    with open(package_file, 'w', encoding='utf-8') as f:
        json.dump(package, f, ensure_ascii=False, indent=2)
    
    # 创建HTML画廊
    image_paths = [img["image"] for img in images]
    gallery_path = generator.create_html_gallery(image_paths, title="博客文章配图画廊")
    
    print(f"\n🎨 创意内容包已创建:")
    print(f"   📄 内容记录: {package_file}")
    print(f"   🖼️ 图像画廊: {gallery_path}")
    print(f"   📁 输出目录: {output_dir}")

def main():
    """主演示函数"""
    print("🚀 Z.AI 图像生成器演示")
    print("=" * 80)
    print("这个演示展示了如何使用智谱AI模型生成各种类型的图像")
    print("=" * 80)
    
    try:
        # 基本生成演示
        demonstrate_basic_generation()
        
        # 风格演示
        demonstrate_styles()
        
        # 质量级别演示
        demonstrate_quality_levels()
        
        # 批量生成演示
        demonstrate_batch_generation()
        
        # 增强新闻演示
        demonstrate_enhanced_news()
        
        # 创意内容演示
        demonstrate_creative_content()
        
        print("\n🎊 所有演示完成!")
        print("✨ Z.AI图像生成器已成功集成到您的技能中!")
        print("\n🎯 您现在可以:")
        print("   • 生成各种风格的图像")
        print("   • 为新闻内容添加配图")
        print("   • 创建创意内容的视觉素材")
        print("   • 批量生成多个图像")
        print("   • 创建HTML图像画廊")
        
    except Exception as e:
        print(f"❌ 演示过程中出现错误: {e}")
        print("请检查环境配置和依赖项")

if __name__ == "__main__":
    main()