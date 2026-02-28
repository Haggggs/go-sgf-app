#!/usr/bin/env python3
"""
增强版新闻生成器 - 包含图像生成功能
结合embedding模型管理和OpenAI图像生成
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path

# 导入新闻生成模块
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent.parent / "embedding-news-manager"))
from scripts.daily_news_summary import TodaysNewsSummary

class EnhancedNewsWithImages:
    """增强版新闻生成器"""
    
    def __init__(self):
        self.date = datetime.now().strftime("%Y年%m月%d日")
        self.output_dir = Path(f"/Users/galthran2027/.openclaw/workspace/reports/enhanced_news_images_{datetime.now().strftime('%Y%m%d')}")
        self.output_dir.mkdir(exist_ok=True)
    
    def generate_news_summary(self):
        """生成新闻汇总"""
        print("📰 生成今日新闻汇总...")
        
        # 生成新闻
        news_summary = TodaysNewsSummary()
        news_data = news_summary.generate_summary_report()
        
        # 保存新闻数据
        news_file = self.output_dir / "news_data.json"
        with open(news_file, 'w', encoding='utf-8') as f:
            json.dump(news_data, f, ensure_ascii=False, indent=2)
        
        return news_data
    
    def generate_image_prompts(self, news_data):
        """根据新闻生成图像提示词"""
        print("🎨 生成图像提示词...")
        
        prompts = {
            "international": [
                "全球新闻场景，现代化的新闻工作室，多语言新闻报道",
                "国际会议场景，各国代表握手合作，和平外交",
                "世界地图背景，全球新闻资讯，信息流动"
            ],
            "domestic": [
                "现代化城市景观，中国城市快速发展，建筑工地",
                "春节庆祝场景，家庭团聚，传统文化与现代生活",
                "乡村振兴画面，现代化农业，美丽乡村建设"
            ],
            "politics": [
                "政府会议场景，庄严的会议厅，政策讨论",
                "文件签署场景，重要政策发布，官方仪式"
            ],
            "sports": [
                "体育竞技场景，运动员比赛，运动场馆",
                "健身运动画面，全民健身，健康生活"
            ],
            "tech": [
                "科技实验室场景，人工智能设备，高科技办公环境",
                "程序员工作场景，代码编写，技术创新"
            ],
            "finance": [
                "金融交易场景，股票市场，数据图表",
                "现代银行办公，金融科技，数字化金融服务"
            ]
        }
        
        # 为每个新闻类别生成提示词
        category_prompts = {}
        for category, news_list in news_data.items():
            if category in prompts:
                category_prompts[category] = prompts[category]
            else:
                # 生成通用提示词
                category_prompts[category] = [
                    f"{category}相关场景，专业工作环境，现代化办公",
                    "新闻资讯画面，信息展示，数据可视化"
                ]
        
        # 保存提示词
        prompts_file = self.output_dir / "image_prompts.json"
        with open(prompts_file, 'w', encoding='utf-8') as f:
            json.dump(category_prompts, f, ensure_ascii=False, indent=2)
        
        return category_prompts
    
    def display_prompts(self, prompts):
        """显示生成的提示词"""
        print("\n📝 生成的图像提示词:")
        print("=" * 60)
        
        category_names = {
            "international": "🌍 国际头条",
            "domestic": "🇨🇳 国内要闻",
            "politics": "⚖️ 时政新闻",
            "sports": "⚽ 体育新闻",
            "tech": "💻 科技新闻",
            "finance": "💰 财经新闻"
        }
        
        for category, category_prompts in prompts.items():
            print(f"\n{category_names.get(category, category)}:")
            for i, prompt in enumerate(category_prompts, 1):
                print(f"   {i}. {prompt}")
    
    def generate_usage_guide(self):
        """生成使用指南"""
        print("\n📋 OpenAI图像生成使用指南")
        print("=" * 60)
        
        guide = """
🎯 设置OpenAI API Key:
   export OPENAI_API_KEY="your_api_key_here"

🚀 生成图像命令:
   cd /Users/galthran2027/.openclaw/workspace/skills/openai-image-gen
   python3 scripts/gen.py --prompt "your_prompt_here" --count 1

📋 支持的模型:
   • dall-e-3: 高质量图像，支持自然风格
   • dall-e-2: 经典模型，速度快
   • gpt-image-1: 新一代图像模型

🎨 常用参数:
   • --size: 1024x1024, 1792x1024, 1024x1792
   • --quality: standard, hd, high
   • --style: natural, vivid (仅dall-e-3)

📁 输出格式:
   • 自动生成 index.html 画廊
   • prompts.json 记录提示词
   • 图像文件: PNG/JPEG/WebP

💡 使用示例:
   # 为国际新闻生成图像
   python3 scripts/gen.py --prompt "全球新闻场景，现代化的新闻工作室，多语言新闻报道" --count 2

   # 为科技新闻生成图像
   python3 scripts/gen.py --prompt "科技实验室场景，人工智能设备，高科技办公环境" --style vivid
        """
        
        print(guide)
        
        # 保存指南
        guide_file = self.output_dir / "usage_guide.txt"
        with open(guide_file, 'w', encoding='utf-8') as f:
            f.write(guide)
        
        return guide_file
    
    def create_complete_package(self):
        """创建完整的多媒体新闻包"""
        print("🎯 创建完整的多媒体新闻包")
        print("=" * 80)
        
        # 生成新闻
        news_data = self.generate_news_summary()
        
        # 生成图像提示词
        prompts = self.generate_image_prompts(news_data)
        
        # 显示提示词
        self.display_prompts(prompts)
        
        # 生成使用指南
        guide_file = self.generate_usage_guide()
        
        # 统计信息
        total_news = sum(len(news_list) for news_list in news_data.values())
        total_prompts = sum(len(prompts_list) for prompts_list in prompts.values())
        
        print("\n📊 生成统计:")
        print(f"   📰 新闻总数: {total_news} 条")
        print(f"   🎨 图像提示词: {total_prompts} 个")
        print(f"   📁 输出目录: {self.output_dir}")
        
        # 创建完成报告
        report = {
            "date": self.date,
            "news_summary": news_data,
            "image_prompts": prompts,
            "statistics": {
                "total_news": total_news,
                "total_prompts": total_prompts,
                "output_directory": str(self.output_dir)
            },
            "usage_guide": str(guide_file)
        }
        
        # 保存完整报告
        report_file = self.output_dir / "complete_package.json"
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        print(f"\n🎉 完整多媒体新闻包已生成!")
        print(f"📄 完整报告: {report_file}")
        print(f"📝 使用指南: {guide_file}")
        
        return self.output_dir

def main():
    """主函数"""
    print("🚀 增强版新闻生成器 - 图像集成")
    print("=" * 80)
    
    # 创建生成器
    generator = EnhancedNewsWithImages()
    
    # 生成完整包
    output_dir = generator.create_complete_package()
    
    print("\n✨ 现在我为您提供了:")
    print("   📰 完整的新闻汇总")
    print("   🎨 根据新闻生成的图像提示词")
    print("   📋 详细的使用指南")
    print("   📊 统计信息和完整报告")
    
    print(f"\n🎯 下一步:")
    print(f"   1. 设置 OpenAI API Key")
    print(f"   2. 使用提供的提示词生成图像")
    print(f"   3. 将图像与新闻结合使用")
    
    print(f"\n📁 所有文件保存在: {output_dir}")

if __name__ == "__main__":
    main()